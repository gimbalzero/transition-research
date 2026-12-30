"""Re-run validation scripts and check that they reproduce their committed .log files.

Usage (from the repository root):
    python tools/verify_logs.py validation/turbmom_wake.py [more scripts]
    python tools/verify_logs.py --changed origin/main     # every validation script whose .py or .log changed
    python tools/verify_logs.py --jobs 3 a.py b.py c.py   # in parallel, each worker in its own temporary worktree

A script's output is its stdout, or the .log file itself if the script rewrites it. Lines that only report
run time are ignored, caches are bypassed (UNIFY_FRESH=1) and BLAS runs single-threaded; numbers are compared with a tolerance (relative 1e-2 or absolute 0.1), so iterative
solvers that stop at a cap are not reported as failures for last-digit changes. Files the scripts rewrite
are restored afterwards. Exit status 1 if any script fails or differs beyond the tolerance.

Solver-path numbers are not results and are not compared: an iteration count or a final stop-test residual depends
on the processor and the BLAS build (the same converged answer is reached in 383 or 442 iterations). A number is
treated as such only when it is labelled so in the log: it follows the word `iters`, `dvel` or `dturb` directly, or
it sits right-aligned under one of those words in the nearest table header above it. The line's layout must still
match, and every other number on the line is compared as usual.

The provenance line `source hash <16 hex digits>` of the R117 scripts hashes every file of src/turbmom, so it changes when any
module is added. It says which code made the log and is not a result: a different hash is printed as NOTE and does not
fail the replay. Everything else on that line, and every number of the log, is compared as usual.

Machine-class references. Some logs depend on the machine class itself, not only on the last digit: a solve that is
ill-conditioned, stops at an iteration cap or ends on a threshold gives a different printed value on an AVX2 machine
(numpy X86_V3 kernels, OpenBLAS Haswell, like GitHub's AMD runners) than on an AVX-512 one (reports/turbmom_ops/
nightly_drift.md). If `validation/<stem>.<class>.log` exists for the class of the replaying machine (`machine_class()`,
e.g. `x86v3-haswell`), the replay is compared with it instead of `<stem>.log`, with the same tolerance; the result line
names the reference. Such a file is committed only with the coordinator's approval and an entry in nightly_drift.md;
it never replaces `<stem>.log`, which stays the reference everywhere else.

`--save-diffs DIR` (off by default) writes the full fresh output of every script that differs to
`DIR/<stem>.<class>.log`, so that the output of a machine that cannot be had here (a CI runner) can be read in full. It
changes no comparison and no exit status.
"""
import argparse
import os
import re
import signal
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUM = re.compile(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?")
SKIP = re.compile(r"run time|elapsed|wall time|\(\d+(\.\d+)? ?s\)|seconds|_sec", re.I)
RTOL, ATOL = 1e-2, 0.1 + 1e-9
SAVE_DIFFS = None                       # --save-diffs: a directory, or None


def norm(text):
    return [l.rstrip() for l in text.splitlines() if l.strip() and not SKIP.search(l)]


PATH_WORD = re.compile(r"\b(iters|dvel|dturb)\b")
PATH_LABEL = re.compile(r"\b(?:iters|dvel|dturb)\s+$")


SOURCE_HASH = re.compile(r"^source hash [0-9a-f]{16}(?=;|$)")


def source_hash_note(a, b):
    """(a, b, note): the lines with a source-hash prefix made equal where both have one at the same place."""
    b, note = list(b), None
    for i, (x, y) in enumerate(zip(a, b)):
        hx, hy = SOURCE_HASH.match(x), SOURCE_HASH.match(y)
        if hx and hy and hx.group() != hy.group():
            note = f"log made with {hx.group()}, replayed with {hy.group()[12:]}"
            b[i] = hx.group() + y[hy.end():]
    return a, b, note


def path_ends(header):
    """End columns of the solver-path words in a table header line (numbers are right-aligned under them)."""
    return {m.end() for m in PATH_WORD.finditer(header)}


def _around(line, numbers, path):
    """The text between the numbers. The blanks before a solver-path number are left out: right-aligned in its column, 787 takes one more than 1034."""
    parts, at = [], 0
    for i, m in enumerate(numbers):
        text = line[at:m.start()]
        parts.append(text.rstrip() if i in path else text)
        at = m.end()
    return parts + [line[at:]]


def same_line(a, b, ends=frozenset()):
    """True when the two lines agree. `ends`: end columns of solver-path header words above line `a` (the reference)."""
    na, nb = list(NUM.finditer(a)), list(NUM.finditer(b))
    if len(na) != len(nb):
        return False
    path = {i for i, m in enumerate(na) if m.end() in ends or PATH_LABEL.search(a[:m.start()])}
    if _around(a, na, path) != _around(b, nb, path):
        return False
    for i, (ma, mb) in enumerate(zip(na, nb)):
        if i in path:
            continue                     # iteration count or stop-test residual: not a result
        fx, fy = float(ma.group()), float(mb.group())
        if abs(fx - fy) > max(ATOL, RTOL * max(abs(fx), abs(fy))):
            return False
    return True


def differing(a, b):
    """Pairs of lines that differ, tracking the nearest table header with solver-path columns in the reference."""
    bad, ends = [], frozenset()
    for x, y in zip(a, b):
        if PATH_WORD.search(x) and not any(NUM.fullmatch(t) for t in x.split()):
            ends = frozenset(path_ends(x))      # a header line: column names, no free-standing number
        if not same_line(x, y, ends):
            bad.append((x, y))
    return bad


def changed_scripts(base):
    out = subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout.split()
    s = set()
    for f in out:
        p = Path(f)
        if p.parent.name == "validation" and p.suffix in (".py", ".log") and p.stem.startswith("turbmom"):
            py = ROOT / "validation" / (p.stem.split(".")[0] + ".py")    # <stem>.<class>.log belongs to <stem>.py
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


def _run(command, timeout, env):
    """subprocess.run, but at the time limit the script's own worker processes are stopped with it (they went on for hours, 2026-12-23)"""
    with subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env, start_new_session=True) as p:
        try:
            out, err = p.communicate(timeout=timeout)
        except BaseException:                  # the time limit, or the user's Ctrl-C, which no longer reaches the new session by itself
            os.killpg(p.pid, signal.SIGKILL)
            raise
    return subprocess.CompletedProcess(command, p.returncode, out, err)


def verify(script, timeout):
    py = ROOT / script
    log = py.with_suffix(".log")
    if not log.exists():
        print(f"SKIP {script}: no .log")
        return True
    ref_path = class_reference(py) or log
    ref = ref_path.read_text()
    tag = "" if ref_path == log else f" [reference {ref_path.name}]"
    t0 = log.stat().st_mtime_ns
    dirty0 = _dirty()
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", UNIFY_FRESH="1")
    try:
        r = _run([sys.executable, str(py)], timeout, env)
    except subprocess.TimeoutExpired:
        print(f"FAIL {script}: timed out after {timeout} s")
        _restore(dirty0)
        return False
    new = log.read_text() if log.stat().st_mtime_ns != t0 else r.stdout
    _restore(dirty0)
    if r.returncode != 0:
        print(f"FAIL {script}: exit {r.returncode}\n{r.stderr[-2000:]}")
        return False
    a, b, note = source_hash_note(norm(ref), norm(new))
    if note:
        print(f"NOTE {script}: {note}")
    bad = differing(a, b)
    if len(a) != len(b) or bad:
        print(f"DIFF {script}: {len(a)} vs {len(b)} lines, {len(bad)} differ beyond tolerance{tag}")
        for x, y in bad[:10]:
            print(f"  - {x}\n  + {y}")
        if SAVE_DIFFS:
            out = Path(SAVE_DIFFS)
            out.mkdir(parents=True, exist_ok=True)
            (out / f"{py.stem}.{machine_class() or 'unknown'}.log").write_text(new)
        return False
    print(f"OK   {script}{tag}")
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
    return ", ".join(v + machine()) + f", commit {c}"


def machine_class():
    """'x86v4-skylakex', 'x86v3-haswell', ...: numpy's highest active x86 SIMD level and the OpenBLAS kernel, the two
    things that set the rounding path of our solvers; None when either is unknown."""
    try:
        from numpy._core._multiarray_umath import __cpu_features__ as f
    except Exception:
        return None
    level = next((lv for lv, key in (("x86v4", "X86_V4"), ("x86v3", "X86_V3"), ("x86v2", "X86_V2")) if f.get(key)), None)
    core = next((x.split(" ", 1)[1] for x in machine() if x.startswith("openblas ")), None)
    return f"{level}-{core.lower()}" if level and core else None


def class_reference(py):
    """validation/<stem>.<class>.log for this machine's class, if one is committed (see the module docstring)."""
    c = machine_class()
    p = py.with_name(f"{py.stem}.{c}.log") if c else None
    return p if p is not None and p.exists() else None


def machine():
    """The rounding path: CPU model, numpy's SIMD dispatch targets and the OpenBLAS kernel. Logs of ill-conditioned or
    cap-limited solves differ between an AVX-512 and an AVX2 machine (reports/turbmom_ops/nightly_drift.md); GitHub
    runners vary night to night, so every replay record names the one it ran on."""
    out = []
    try:
        with open("/proc/cpuinfo") as f:
            name = next((l.split(":", 1)[1].strip() for l in f if l.startswith("model name")), "")
        if name:
            out.append(f"cpu {' '.join(name.split())}")
    except OSError:
        pass
    try:
        from numpy._core._multiarray_umath import __cpu_dispatch__, __cpu_features__
        out.append("numpy simd " + ("/".join(t for t in __cpu_dispatch__ if __cpu_features__.get(t)) or "baseline"))
    except Exception:
        pass
    try:
        import ctypes
        import glob
        import numpy
        for lib in glob.glob(os.path.join(os.path.dirname(numpy.__file__), os.pardir, "numpy.libs", "*openblas*")):
            for sym in ("scipy_openblas_get_corename64_", "scipy_openblas_get_corename", "openblas_get_corename64_",
                        "openblas_get_corename"):
                fn = getattr(ctypes.CDLL(lib), sym, None)
                if fn is not None:
                    fn.restype = ctypes.c_char_p
                    out.append(f"openblas {fn().decode()}")
                    return out
    except Exception:
        pass
    return out


def pin_mismatches():
    """Installed packages that differ from requirements-turbmom.txt. A verification on other versions is not the
    pinned environment: say so in the record."""
    out = []
    req = ROOT / "requirements-turbmom.txt"
    if not req.exists():
        return out
    for ln in req.read_text().splitlines():
        m = re.match(r"\s*([A-Za-z0-9_.-]+)==([^\s#]+)", ln)
        if not m:
            continue
        try:
            from importlib.metadata import version
            have = version(m.group(1))
        except Exception:
            have = "missing"
        if have != m.group(2):
            out.append(f"{m.group(1)} {have} installed, {m.group(2)} pinned (requirements-turbmom.txt)")
    return out


def _worktrees(n):
    """n isolated copies of the current state (HEAD + tracked edits + untracked files), one per worker, so parallel
    scripts cannot overwrite each other's logs, json or figures and the restore step of one cannot touch another."""
    import shutil
    import tempfile
    base = Path(tempfile.mkdtemp(prefix="verify_logs_"))
    sha = subprocess.run(["git", "stash", "create"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or "HEAD"
    extra = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT,
                           capture_output=True, text=True).stdout.split("\n")
    trees = []
    for i in range(n):
        w = base / f"w{i}"
        subprocess.run(["git", "worktree", "add", "--detach", "-q", str(w), sha], cwd=ROOT, check=True)
        for f in filter(None, extra):
            (w / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / f, w / f)
        trees.append(w)
    return base, trees


def run_parallel(scripts, timeout, jobs):
    """Run each script through this tool inside a private worktree; print each result as it finishes."""
    import queue
    import shutil
    from concurrent.futures import ThreadPoolExecutor
    base, trees = _worktrees(min(jobs, len(scripts)))
    free = queue.Queue()
    for w in trees:
        free.put(w)

    def one(s):
        w = free.get()
        try:
            save = ["--save-diffs", SAVE_DIFFS] if SAVE_DIFFS else []
            r = subprocess.run([sys.executable, str(w / "tools" / "verify_logs.py"), "--timeout", str(timeout), *save, s],
                               cwd=w, capture_output=True, text=True)
            out = "\n".join(l for l in r.stdout.splitlines() if not l.startswith("ENV  "))
            print(out or f"FAIL {s}: no output\n{r.stderr[-2000:]}", flush=True)
            return r.returncode == 0
        finally:
            free.put(w)

    try:
        with ThreadPoolExecutor(len(trees)) as ex:
            ok = list(ex.map(one, scripts))
    finally:
        for w in trees:
            subprocess.run(["git", "worktree", "remove", "--force", str(w)], cwd=ROOT, capture_output=True)
        shutil.rmtree(base, ignore_errors=True)
    return ok


def records():
    """Scripts listed in validation/records.txt: append-only development records that take arguments and append to
    their .log (owner decision 2026-12-19, nightly_drift.md P1). Never run here, named or not; check_repo still
    requires their .log."""
    f = ROOT / "validation" / "records.txt"
    if not f.exists():
        return set()
    return {l.split("#")[0].strip() for l in f.read_text().splitlines() if l.split("#")[0].strip()}


def long_jobs():
    """Scripts listed in validation/long_jobs.txt: not replayed in full unless named (owner decision 2026-12-18)."""
    f = ROOT / "validation" / "long_jobs.txt"
    if not f.exists():
        return set()
    return {l.split("#")[0].strip() for l in f.read_text().splitlines() if l.split("#")[0].strip()}


def all_scripts():
    """Every validation/turbmom_*.py that has a committed .log, sorted (helper modules have none)."""
    return sorted(str(p.relative_to(ROOT)) for p in (ROOT / "validation").glob("turbmom*.py")
                  if p.with_suffix(".log").exists())


def shard(scripts, spec):
    """'i/n': the scripts whose position in the sorted list is i mod n (0 <= i < n)."""
    i, n = (int(x) for x in spec.split("/"))
    if not 0 <= i < n:
        raise SystemExit(f"bad shard {spec}")
    return [s for k, s in enumerate(sorted(scripts)) if k % n == i]


# One four-process audit per runner. Partition *after* selecting the
# changed set or rotating shard so no script migrates to a different day.
AUDITS = ("R0", "R1", "R2x", "R2xy", "R2y", "R5", "Rn", "Rw")
POOLS = 8   # ordinary-script lanes; 4 lanes timed out at 340 min on a 122-script backlog (2026-12-20)
LANES = (*(f"pool{i}" for i in range(POOLS)), *AUDITS)


def replay_lanes(scripts):
    lanes = {key: [] for key in LANES}
    dedicated = {f"turbmom_r106_{key}.py": key for key in AUDITS}
    ordinary = 0
    for script in sorted(scripts):
        key = dedicated.get(Path(script).name)
        if key is None:
            key = f"pool{ordinary % POOLS}"
            ordinary += 1
        lanes[key].append(script)
    return lanes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scripts", nargs="*")
    ap.add_argument("--changed", metavar="BASE")
    ap.add_argument("--all", action="store_true", help="every validation script with a committed log")
    ap.add_argument("--shard", metavar="I/N", help="keep only shard I of N of the selected scripts (nightly rotation)")
    ap.add_argument("--lane", choices=LANES, help="CI runner within the selected set")
    ap.add_argument("--timeout", type=int, default=3600)
    ap.add_argument("--jobs", type=int, default=1,
                    help="run this many scripts at once, each in its own temporary git worktree (default 1). "
                         "Use 3 on a 4-CPU container; keep 1 for scripts that already use every CPU (scorecards).")
    ap.add_argument("--save-diffs", metavar="DIR", help="write the fresh output of every script that differs here")
    a = ap.parse_args()
    global SAVE_DIFFS
    SAVE_DIFFS = str(Path(a.save_diffs).resolve()) if a.save_diffs else None     # absolute: workers run elsewhere
    selected = (changed_scripts(a.changed) if a.changed else []) + (all_scripts() if a.all else [])
    long, rec = long_jobs(), records()
    for s in sorted((set(selected) | set(a.scripts)) & rec):
        print(f"RECORD {s}: append-only development record, not a replay target (validation/records.txt)")
    for s in sorted(set(selected) & long - set(a.scripts)):
        print(f"LONG {s}: not replayed in full here; sampled replay recorded in verification.md (validation/long_jobs.txt)")
    scripts = sorted((set(a.scripts) | (set(selected) - long)) - rec)
    if a.shard:
        scripts = shard(scripts, a.shard)
        print(f"shard {a.shard}: {len(scripts)} scripts")
    if a.lane:
        scripts = replay_lanes(scripts)[a.lane]
        print(f"lane {a.lane}: {len(scripts)} scripts")
    if not scripts:
        print("nothing to verify")
        return 0
    print("ENV  " + env_line())
    for w in pin_mismatches():
        print("WARN " + w)
    if a.jobs > 1 and len(scripts) > 1:
        ok = run_parallel(scripts, a.timeout, a.jobs)
    else:
        ok = [verify(s, a.timeout) for s in scripts]
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
