"""Write a machine-class reference log for a validation script (reports/turbmom_ops/nightly_drift.md, P0).

    python tools/class_reference.py validation/turbmom_x.py [more scripts]

Runs each script in a temporary worktree of the current state (as tools/verify_logs.py does: HEAD plus tracked edits
plus untracked files) on the AVX2 machine class emulated here (numpy without its AVX-512 kernels, OpenBLAS Haswell
kernels: what the GitHub runners use), captures the output the way verify_logs reads it (the rewritten .log, else
stdout), and writes validation/<stem>.x86v3-haswell.log. It writes nothing when that output already agrees with
<stem>.log under verify_logs' tolerance (no class reference is needed) or when the script fails.

Commit a class reference only with the coordinator's approval and a row in nightly_drift.md: it records that the
printed numbers it differs in depend on the machine.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_logs as V  # noqa: E402

CLASS = "x86v3-haswell"
EMULATE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}


def emulated_env():
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", UNIFY_FRESH="1",
               **EMULATE)
    probe = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, 'tools'); import verify_logs as V; "
                            "print(V.machine_class())"], cwd=V.ROOT, env=env, capture_output=True, text=True)
    got = probe.stdout.strip()
    if got != CLASS:
        raise SystemExit(f"cannot emulate {CLASS} on this machine (got {got!r})")
    return env


def one(script, w, env, timeout):
    py = w / script
    log = py.with_suffix(".log")
    t0 = log.stat().st_mtime_ns
    r = subprocess.run([sys.executable, str(py)], cwd=w, env=env, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        print(f"FAIL {script}: exit {r.returncode}\n{r.stderr[-2000:]}")
        return
    new = log.read_text() if log.stat().st_mtime_ns != t0 else r.stdout
    subprocess.run(["git", "checkout", "--", "validation/"], cwd=w, capture_output=True)
    ref = (V.ROOT / script).with_suffix(".log").read_text()
    a, b = V.norm(ref), V.norm(new)
    if len(a) == len(b) and not V.differing(a, b):
        print(f"SAME {script}: the {CLASS} output agrees with the .log; no class reference written")
        return
    out = (V.ROOT / script).with_name(f"{Path(script).stem}.{CLASS}.log")
    out.write_text(new)
    print(f"WROTE {out.relative_to(V.ROOT)}: {len(V.differing(a, b))} of {len(a)} lines differ from the .log"
          + ("" if len(a) == len(b) else f" ({len(a)} vs {len(b)} lines)"))


def main(argv):
    scripts = [s for s in argv if not s.startswith("--")]
    timeout = 19800
    env = emulated_env()
    base, (w,) = V._worktrees(1)
    try:
        for s in scripts:
            one(s, w, env, timeout)
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", str(w)], cwd=V.ROOT, capture_output=True)
        shutil.rmtree(base, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
