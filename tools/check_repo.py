"""Mechanical checks of the repository's hard rules (AGENTS.md). Run in CI on every push.

  python tools/check_repo.py          # exit 1 on any violation

Checks (each prints its own failures):
  logs       every validation/turbmom_*.py that is a script (not a helper module) has a committed .log
  sources    nothing is tracked under data/sources/ (copyrighted PDFs), and no PDF is tracked outside
             reports/figures/ (our own figures)
  citations  every directory under data/ has a README (the citation and the conversions)
  model-ids  no model identifier appears in tracked text files
  emails     no personal e-mail address appears in tracked text files
  conflicts  no conflict marks of an unfinished merge are left in tracked text files (with the two above, printed as "text")
  ledger     every log named in reports/turbmom_ops/verification.md exists
  inputs     a validation log is committed with, or after, every other validation log or json its script reads
             (a log that reads another as "published" is stale once that input changes: scorecard_unified after the
             2026-12-12 regeneration of unify_length.log, reports/turbmom_ops/nightly_drift.md P8); a consumer
             regenerated after an input change with a byte-identical log is listed in validation/inputs_checked.txt
  screens    a screen script's wall-flow solves go through the row guard, and a pipe's call says whether the law has a pipe
             term (tools/check_screens.py; older scripts: tools/row_guard_old_scripts.txt.  A pass is no proof: it can't see an
             integrator inside the script, or one unguarded solve beside guarded ones)
  derived    generated files are current: README progress block, blame.md, planner.md, scoreboard.md, process map, Codex agent TOMLs
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_screens  # noqa: E402
import tried  # noqa: E402

# validation files that are helpers imported by scripts, or produce figures rather than a log
HELPERS = re.compile(r"_common\.py$|_jobs\.py$|^turbmom_figures\.py$|^turbmom_baselines\.py$|"
                     r"^turbmom_reliability_map\.py$")
MODEL_ID = re.compile(r"\bclaude-(?:opus|sonnet|haiku|fable)-\d|\b(?:Opus|Sonnet|Haiku|Fable) \d(?:\.\d)?\b|"
                      r"\bgpt-\d|\bo\d-(?:mini|preview)\b")
CONFLICT = re.compile(r"^(?:<{7}|>{7}) ", re.M)   # left by an unfinished git merge
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@(?:gmail|googlemail|yahoo|outlook|hotmail|live|icloud|proton|protonmail)"
                   r"\.(?:com|me|net)\b", re.I)
TEXT_SUFFIX = {".md", ".py", ".txt", ".json", ".toml", ".yml", ".yaml", ".log", ".mmd", ".csv", ".cfg", ".ini", ""}
# files allowed to name a model: this checker itself
MODEL_ID_OK = {"tools/check_repo.py", "tests/test_check_repo.py"}


def tracked():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [p for p in out.decode().split("\0") if p]


def check_logs(files):
    bad = []
    for f in files:
        p = Path(f)
        if p.parent.as_posix() == "validation" and p.name.startswith("turbmom") and p.suffix == ".py":
            if not HELPERS.search(p.name) and p.with_suffix(".log").as_posix() not in files:
                bad.append(f"{f}: no committed .log")
    return bad


def check_sources(files):
    bad = [f"{f}: tracked under data/sources/ (gitignored, copyrighted)" for f in files if f.startswith("data/sources/")]
    bad += [f"{f}: PDF outside reports/figures/" for f in files
            if f.lower().endswith(".pdf") and not f.startswith(("reports/figures/", "data/sources/"))]
    return bad


def check_citations(files):
    dirs = {f.split("/")[1] for f in files if f.startswith("data/") and f.count("/") >= 2}
    have = {f.split("/")[1] for f in files if f.startswith("data/") and f.count("/") >= 2
            and Path(f).name.lower().startswith("readme")}
    return [f"data/{d}/: no README (citation and conversions)" for d in sorted(dirs - have) if d != "sources"]


def _text_files(files):
    for f in files:
        p = ROOT / f
        if p.suffix.lower() in TEXT_SUFFIX and p.is_file() and not p.is_symlink() and p.stat().st_size < 5_000_000:
            try:
                yield f, p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue


def check_text(files):
    bad = []
    for f, text in _text_files(files):
        if f not in MODEL_ID_OK:
            m = MODEL_ID.search(text)
            if m:
                bad.append(f"{f}: model identifier '{m.group(0)}'")
        m = EMAIL.search(text)
        if m and f not in MODEL_ID_OK:
            bad.append(f"{f}: personal e-mail address")
        if CONFLICT.search(text):
            bad.append(f"{f}: conflict marks of an unfinished merge")
    return bad


def ledger_names(text):
    """For each PASS row of verification.md, the log names in its second column as lists of candidate paths.
    Short forms take the row's prefix: 'turbmom_r89_step1, zsf' -> turbmom_r89_zsf (or turbmom_zsf)."""
    rows = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 4 or not cells[1] or cells[1].startswith("-") or "PASS" not in cells[3]:
            continue
        prefix = "turbmom_"
        for tok in re.split(r",\s*|;\s*|\s+\+\s+", cells[2]):
            tok = tok.strip().strip("`")
            if not re.fullmatch(r"[a-z][a-z0-9_]{1,}", tok) or tok.startswith("test_") or tok in ("pytest", "infra"):
                continue
            m = re.match(r"(turbmom_r\d+_)", tok if tok.startswith("turbmom") else "turbmom_" + tok)
            if m:
                prefix = m.group(1)
            full = tok if tok.startswith("turbmom") else "turbmom_" + tok
            rows.append((full, [full] + ([] if tok.startswith("turbmom") else [prefix + tok])))
    return rows


def check_ledger(files):
    """Every log a PASS row of verification.md names must be tracked."""
    v = ROOT / "reports/turbmom_ops/verification.md"
    if not v.exists():
        return []
    logs = {Path(f).stem for f in files if f.startswith("validation/") and f.endswith(".log")}

    def found(c):           # exact, or an abbreviation of a longer name (d28 -> turbmom_d28_v2_share_vs_ylambda)
        return c in logs or any(n.startswith(c + "_") for n in logs)

    return [f"verification.md PASS row names {name}, but no matching validation/*.log is tracked"
            for name, cands in ledger_names(v.read_text()) if not any(found(c) for c in cands)]


def check_derived():
    bad = []
    for cmd, what in ((["tools/progress.py", "--check"], "README progress block"),
                      (["tools/blame.py", "--check"], "blame.md"),
                      (["tools/planner.py", "--check"], "planner.md"),
                      (["tools/lines.py", "--check"], "scoreboard.md"),
                      (["tools/novelty.py", "--check"], "novelty.md"),
                      (["tools/constants.py", "--check"], "constants.md"),
        (["tools/error_size.py", "--check"], "error_size.md"),
                      (["tools/process_map.py", "--check"], "process map"),
                      (["tools/check_agent_setup.py"], "agent setup")):
        if (ROOT / cmd[0]).exists():
            r = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True, text=True)
            if r.returncode:
                bad.append(f"{what} is stale or broken: {(r.stdout + r.stderr).strip().splitlines()[-1:]}")
    return bad


INPUT_NAME = re.compile(r"(turbmom_[A-Za-z0-9_]+\.(?:log|json))")


def script_inputs(py, fs):
    """Tracked validation logs and json named in the script's code, other than its own log and json: string literals
    without whitespace (a path or file name, as passed to Path or open), so docstrings, comments and printed notes
    that only mention a file are not inputs."""
    tree = ast.parse((ROOT / py).read_text())
    docs = {id(n.body[0].value) for n in ast.walk(tree)
            if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.body
            and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)}
    own = {Path(py).with_suffix(".log").name, Path(py).with_suffix(".json").name}
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs and not re.search(r"\s", n.value):
            for m in INPUT_NAME.findall(n.value):
                f = f"validation/{m}"
                if m not in own and f in fs:
                    out.add(f)
    return sorted(out)


def acknowledged():
    """validation/inputs_checked.txt: '<consumer log> <input> <input blob>' lines (blob: `git hash-object <input>`).
    The consumer was regenerated with that content of the input and its log came out byte-identical, so there was
    nothing to commit (an unchanged log leaves no newer commit)."""
    f = ROOT / "validation" / "inputs_checked.txt"
    out = set()
    if f.exists():
        for ln in f.read_text().splitlines():
            parts = ln.split("#")[0].split()
            if len(parts) == 3 and len(parts[2]) >= 7:
                out.add(tuple(parts))
    return out


def stale_inputs(pairs, last_commit, is_ancestor, dirty, acked=frozenset(), blob=lambda f: ""):
    """(consumer log, input) pairs whose input changed after the log: in the working tree (input edited, log not)
    or in history (the input's last commit is not an ancestor of, or equal to, the log's), unless the pair is
    acknowledged for the input's current content (regenerated, unchanged). A file with no commit in a shallow history
    is not judged."""
    bad = []
    for log, inp in pairs:
        if log in dirty:
            continue
        if any(a == log and i == inp and blob(inp).startswith(c) for a, i, c in acked):
            continue
        if inp in dirty:
            bad.append((log, inp, "edited in the working tree"))
            continue
        ci, cl = last_commit(inp), last_commit(log)
        if ci and cl and ci != cl and not is_ancestor(ci, cl):
            bad.append((log, inp, f"changed in {ci[:7]}, after the log's {cl[:7]}"))
    return bad


def check_inputs(fs):
    pairs = []
    for f in sorted(fs):
        p = Path(f)
        if p.parent.as_posix() == "validation" and p.name.startswith("turbmom") and p.suffix == ".py":
            log = p.with_suffix(".log").as_posix()
            if log in fs:
                pairs += [(log, i) for i in script_inputs(f, fs)]
    if not pairs:
        return []
    cache = {}

    def last_commit(f):
        if f not in cache:
            cache[f] = subprocess.run(["git", "log", "-1", "--format=%H", "--", f], cwd=ROOT, capture_output=True,
                                      text=True).stdout.strip()
        return cache[f]

    def is_ancestor(a, b):
        return subprocess.run(["git", "merge-base", "--is-ancestor", a, b], cwd=ROOT).returncode == 0

    def blob(f):
        return subprocess.run(["git", "hash-object", f], cwd=ROOT, capture_output=True, text=True).stdout.strip()

    st = subprocess.run(["git", "status", "--porcelain", "--", "validation"], cwd=ROOT, capture_output=True,
                        text=True).stdout.splitlines()
    dirty = {l[3:].strip() for l in st if l[:2].strip()}
    return [f"{log} reads {inp}, {why}: regenerate the log" for log, inp, why in
            stale_inputs(pairs, last_commit, is_ancestor, dirty, acknowledged(), blob)]


def check_tried(files):
    """Every lab book entry, derivation and result has its line in the ledger of everything we tried."""
    return tried.problems()


CHECKS = {"logs": check_logs, "sources": check_sources, "citations": check_citations, "text": check_text,
          "ledger": check_ledger, "inputs": check_inputs, "screens": lambda files: check_screens.check(files), "tried": check_tried}


def main(argv):
    files = tracked()
    fs = set(files)
    failures = 0
    for name, fn in CHECKS.items():
        bad = fn(fs if name in ("logs", "ledger", "inputs") else files)
        print(f"[{'FAIL' if bad else 'ok'}] {name}" + (f" ({len(bad)})" if bad else ""))
        for b in bad:
            print("   ", b)
        failures += len(bad)
    if "--no-derived" not in argv:
        bad = check_derived()
        print(f"[{'FAIL' if bad else 'ok'}] derived")
        for b in bad:
            print("   ", b)
        failures += len(bad)
    if "--no-derived" not in argv:             # for whoever merges; never a failure
        r = subprocess.run([sys.executable, "tools/affected_scripts.py"], cwd=ROOT, capture_output=True, text=True)
        print("[note] affected scripts: " + (r.stdout.strip().replace("\n", "\n       ") if r.returncode == 0 else "not listed (no origin/main here)"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
