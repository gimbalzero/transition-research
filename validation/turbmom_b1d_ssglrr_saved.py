"""Saved progress (tools/b1d_rsm_saved.py): a killed and resumed run equals an uninterrupted one, bit for bit. Off the rows.

Run:  python validation/turbmom_b1d_ssglrr_saved.py
Stand-in cases of the runners (none has the inputs of a frozen row), the row procedure up to 400 cells, both starts.
For each: (A) without the wrapper; (B) with it, the process killed with SIGKILL as the given solve begins; (C) started
again on the same directory. Also one kill by the clock, which starts as that solve begins, so that it lands inside a solve
or between two. Its wait is a tenth of what the uninterrupted wrapped run needed from there to its end: a machine whose
load changes between the two runs would have to become ten times faster to finish first (a wait of half the whole run,
used before, was missed on a busy CI runner). Compared: the pickled results of A and C, byte for byte.
"""
import os
import pickle
import signal
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_saved as W  # noqa: E402

NMAX = 400
CASES = ("rotating_pipe", "channel", "compressible_channel")


def child(flow, save, out, kill_at, kill_after):
    if save != "-":
        W.install(ROOT, save)
    import b1d_rsm_layers as Y
    import b1d_rsm_rows as T
    import b1d_run_rows as R
    layers = flow.startswith("compressible")
    rows = Y.trial_rows() if layers else T.trial_rows()
    assert not [i for i, r in rows.items() if R.is_frozen(i, r)]
    case, group = [(c, g) for c, g in T.cases(rows) if c["flow"] == flow][0]
    rows_map = R.load(ROOT, "b1d_rows_map")
    mine = R.load(ROOT, "b1d_ssglrr_layer_rows" if layers else "b1d_ssglrr_rows")
    seen = [0]

    def count():
        seen[0] += 1
        if seen[0] == int(kill_at):
            if float(kill_after) > 0:
                threading.Timer(float(kill_after), os.kill, (os.getpid(), signal.SIGKILL)).start()
            else:
                os.kill(os.getpid(), signal.SIGKILL)

    W.on_solve = count
    results = []
    for factor in (1, 10):
        head = (case,) if layers else (flow, case)
        results.append(mine.start_run(*head, factor, rows_map.limits(group), nmax=NMAX, fine=NMAX))
    Path(out).write_bytes(pickle.dumps(results, protocol=4))
    print(W.count["found"], W.count["solved"], flush=True)     # os._exit drops what is still buffered
    os._exit(0)


def run(*args):
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    done = subprocess.run([sys.executable, __file__, "child", *map(str, args)], capture_output=True, text=True, env=env)
    said = done.stdout.split()
    asked_to_die = float(args[3]) > 0
    if done.returncode != (-signal.SIGKILL if asked_to_die else 0) and not (asked_to_die and done.returncode == 0) \
            or (done.returncode == 0 and len(said) != 2):
        print("child %s ended with return code %s, printed %r; its stderr:\n%s" % (
            " ".join(map(str, args)), done.returncode, done.stdout, done.stderr[-3000:]), file=sys.stderr, flush=True)
    return done.returncode, said


def main():
    np.seterr(all="ignore")
    passed = 0
    total = 0
    for flow in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            code, _ = run(flow, "-", tmp / "a", 0, 0)
            assert code == 0, (flow, "uninterrupted", code)
            a = (tmp / "a").read_bytes()
            run(flow, tmp / "full", tmp / "f", 0, 0)
            ends = sorted(p.stat().st_mtime for p in (tmp / "full").glob("*.pkl"))
            solves = len(ends)
            half = solves // 2
            wait = 0.1 * (ends[-1] - ends[half - 2])  # solve `half` begins as the one before it is saved
            for name, label, kill_after in (("solve", "killed as solve %d of %d began" % (half, solves), 0),
                                            ("clock", "killed by the clock after solve %d began" % half, wait)):
                save, out = tmp / f"s_{name}", tmp / f"c_{name}"
                code, _ = run(flow, save, out, half, kill_after)
                kept = len(list(save.glob("*.pkl")))
                again, said = run(flow, save, out, 0, 0)
                said = said if len(said) == 2 else ["?", "?"]           # reported above with the child's stderr
                same = again == 0 and out.exists() and out.read_bytes() == a
                total += 1
                passed += same and code == -signal.SIGKILL
                # what a timed kill leaves on disk depends on the machine's speed: its counts are not printed
                counts = "" if kill_after else " %3d solves kept; resumed: %s from disk, %s solved;" % (kept, said[0],
                                                                                                  said[1])
                print("%-21s %-48s exit %4d;%s %s" % (flow, label, code, counts,
                                                      "EQUAL to the uninterrupted run" if same else "DIFFERS"),
                      flush=True)
    print("passed %d of %d" % (passed, total))


if __name__ == "__main__":
    if sys.argv[1:2] == ["child"]:
        np.seterr(all="ignore")
        child(*sys.argv[2:])
    else:
        main()
