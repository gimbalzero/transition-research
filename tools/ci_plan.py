"""Decide what a CI run must do (first job of .github/workflows/ci.yml).

  python tools/ci_plan.py --event push --ref main --sha SHA [--before SHA] [--last-green SHA]
  python tools/ci_plan.py --event pull_request --base-ref main --sha SHA

Prints key=value lines (append them to $GITHUB_OUTPUT):
  skip        true when a non-main push carries a commit that is already on main (the parent pushes every merge to
              main and to its own branch; the main run covers it)
  base        the commit to diff against: origin/<base> for branches and pull requests; on main the last commit
              whose CI passed (so a cancelled or failed run's changes are still checked), else the push's 'before'
  turbmom     true when the turbmom tests must run
  hyptran     true when the (slow, paused-project) hyptran tests must run
  logs        true when a validation script or log changed (verify_logs --changed base)
  hyptran_tests  space-separated test files that import hyptran
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZERO = "0" * 40

# paths that can only affect the turbmom side (or nothing executable)
TURBMOM_ONLY = re.compile(r"^(reports/|validation/|src/turbmom/|tools/|\.claude/|\.agents/|\.codex/)|\.md$")
# paths that change no test outcome; the integrity job still checks them (derived files, citations, rules)
DOCS = re.compile(r"^reports/(?!turbmom_ops/(progress_benchmark|blame)\.json$)|\.(md|png|svg|mmd|pdf)$")
RUN_ALL = re.compile(r"^(requirements[^/]*\.txt|pyproject\.toml|\.github/|tests/conftest\.py)")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def hyptran_tests():
    out = []
    for p in sorted((ROOT / "tests").glob("test_*.py")):
        if re.search(r"^\s*(from|import)\s+hyptran\b", p.read_text(errors="replace"), re.M):
            out.append(p.relative_to(ROOT).as_posix())
    return out


def classify(files, hyp_tests):
    """Which test groups a set of changed paths needs. Pure function (tested)."""
    files = [f for f in files if f]
    if not files:
        return dict(turbmom=False, hyptran=False, logs=False)
    if any(RUN_ALL.search(f) for f in files):
        return dict(turbmom=True, hyptran=True, logs=any(f.startswith("validation/") for f in files))
    docs_only = all(DOCS.search(f) for f in files)
    hyp = any(not TURBMOM_ONLY.search(f) and not (f.startswith("tests/") and f not in hyp_tests) for f in files)
    hyp = hyp or any(f in hyp_tests for f in files)
    logs = any(re.match(r"validation/turbmom.*\.(py|log)$", f) for f in files)
    return dict(turbmom=not docs_only, hyptran=hyp and not docs_only, logs=logs)


def is_ancestor(a, b):
    return git("merge-base", "--is-ancestor", a, b).returncode == 0


def known(sha):
    return bool(sha) and sha != ZERO and git("cat-file", "-e", f"{sha}^{{commit}}").returncode == 0


def plan(event, ref, sha, before=None, last_green=None, base_ref="main"):
    if event == "pull_request":
        base = f"origin/{base_ref}"
    elif ref == "main":
        if known(last_green) and is_ancestor(last_green, sha) and last_green != sha:
            base = last_green
        elif known(before):
            base = before
        else:
            base = f"{sha}~1"
    else:
        if known("origin/main") and is_ancestor(sha, "origin/main"):
            return dict(skip=True, base="", turbmom=False, hyptran=False, logs=False)
        base = "origin/main"
    diff = git("diff", "--name-only", f"{base}...{sha}")
    files = diff.stdout.split() if diff.returncode == 0 else None
    hyp = hyptran_tests()
    if files is None:            # unknown base: run everything
        groups = dict(turbmom=True, hyptran=True, logs=True)
    else:
        groups = classify(files, hyp)
    return dict(skip=False, base=base, **groups, hyptran_tests=" ".join(hyp), changed=len(files or []))


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--event", required=True)
    ap.add_argument("--ref", default="")
    ap.add_argument("--sha", required=True)
    ap.add_argument("--before")
    ap.add_argument("--last-green")
    ap.add_argument("--base-ref", default="main")
    a = ap.parse_args(argv)
    p = plan(a.event, a.ref, a.sha, a.before, a.last_green, a.base_ref)
    p.setdefault("hyptran_tests", " ".join(hyptran_tests()))
    for k, v in p.items():
        print(f"{k}={str(v).lower() if isinstance(v, bool) else v}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
