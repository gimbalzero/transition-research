"""Re-run validation scripts and check that they reproduce their committed .log files.

Usage (from the repository root):
    python tools/verify_logs.py validation/turbmom_wake.py [more scripts]
    python tools/verify_logs.py --changed origin/main     # every validation script whose .py or .log changed

A script's output is its stdout, or the .log file itself if the script rewrites it. Lines that only report
run time are ignored, caches are bypassed (UNIFY_FRESH=1) and BLAS runs single-threaded; numbers are compared with a tolerance (relative 1e-2 or absolute 0.1), so iterative
solvers that stop at a cap are not reported as failures for last-digit changes. Files the scripts rewrite
are restored afterwards. Exit status 1 if any script fails or differs beyond the tolerance.
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUM = re.compile(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?")
SKIP = re.compile(r"run time|elapsed|wall time|\(\d+(\.\d+)? ?s\)|seconds|_sec", re.I)
RTOL, ATOL = 1e-2, 0.1 + 1e-9


def norm(text):
    return [l.rstrip() for l in text.splitlines() if l.strip() and not SKIP.search(l)]


def same_line(a, b):
    if NUM.sub("#", a) != NUM.sub("#", b):
        return False
    for x, y in zip(NUM.findall(a), NUM.findall(b)):
        fx, fy = float(x), float(y)
        if abs(fx - fy) > max(ATOL, RTOL * max(abs(fx), abs(fy))):
            return False
    return True


def changed_scripts(base):
    out = subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout.split()
    s = set()
    for f in out:
        p = Path(f)
        if p.parent.name == "validation" and p.suffix in (".py", ".log") and p.stem.startswith("turbmom"):
            py = ROOT / "validation" / (p.stem + ".py")
            if py.exists() and (ROOT / "validation" / (p.stem + ".log")).exists():
                s.add(str(py.relative_to(ROOT)))
    return sorted(s)


def _dirty():
    """Tracked files under validation/ that already differ from HEAD before the run (the user's own edits)."""
    out = subprocess.run(["git", "diff", "--name-only", "--", "validation/"], cwd=ROOT, capture_output=True, text=True)
    return set(out.stdout.split())


def _restore(dirty_before):
    """Restore only the tracked files the script rewrote during the run; leave pre-existing edits alone.
    (A file that was already edited AND is rewritten by the script keeps the script's version: commit first.)"""
    changed = _dirty() - dirty_before
    if changed:
        subprocess.run(["git", "checkout", "--", *sorted(changed)], cwd=ROOT)


def verify(script, timeout):
    py = ROOT / script
    log = py.with_suffix(".log")
    if not log.exists():
        print(f"SKIP {script}: no .log")
        return True
    ref = log.read_text()
    t0 = log.stat().st_mtime_ns
    dirty0 = _dirty()
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", UNIFY_FRESH="1")
    try:
        r = subprocess.run([sys.executable, str(py)], cwd=ROOT, capture_output=True, text=True, timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        print(f"FAIL {script}: timed out after {timeout} s")
        _restore(dirty0)
        return False
    new = log.read_text() if log.stat().st_mtime_ns != t0 else r.stdout
    _restore(dirty0)
    if r.returncode != 0:
        print(f"FAIL {script}: exit {r.returncode}\n{r.stderr[-2000:]}")
        return False
    a, b = norm(ref), norm(new)
    bad = [(x, y) for x, y in zip(a, b) if not same_line(x, y)]
    if len(a) != len(b) or bad:
        print(f"DIFF {script}: {len(a)} vs {len(b)} lines, {len(bad)} differ beyond tolerance")
        for x, y in bad[:10]:
            print(f"  - {x}\n  + {y}")
        return False
    print(f"OK   {script}")
    return True


def env_line():
    """Interpreter and package versions plus the commit, printed so a verification record is reproducible."""
    v = [f"python {sys.version.split()[0]}"]
    for m in ("numpy", "scipy", "sympy"):
        try:
            v.append(f"{m} {__import__(m).__version__}")
        except ImportError:
            v.append(f"{m} missing")
    c = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return ", ".join(v) + f", commit {c}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scripts", nargs="*")
    ap.add_argument("--changed", metavar="BASE")
    ap.add_argument("--timeout", type=int, default=3600)
    a = ap.parse_args()
    scripts = list(a.scripts) + (changed_scripts(a.changed) if a.changed else [])
    if not scripts:
        print("nothing to verify")
        return 0
    print("ENV  " + env_line())
    ok = [verify(s, a.timeout) for s in scripts]
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
