"""Where do the bench's small negative averages come from?  The question, cases and lines are in reports/turbmom_ops/push/bench/births.md, written before the runs.
Form 1c in real time with a birth entering the exchange as the projector on motions above the border (the frozen way) and whole (as 1).
    python tools/v2_bench_births.py FOLDER      # FOLDER keeps the states, saved every 5 steps; the same command goes on from them.  They hold the mean flow: never pushed or opened"""
import os
import pickle
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_cap  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402

v2_bench_cap.one = Go.cap_tight
CASES = {"N": (20.0, 60.0), "D": (60.0, 1.0)}                                             # Re_tau, energy at the start; not stirred, no past


def run(job):
    """one solve behind the row guard; nothing is handed back unless the guard is clear, and never the bulk velocity"""
    name, dt, whole = job
    Re, energy = CASES[name]
    guard = RowGuard("bench, births", log=lambda *a: None)
    try:
        with guard.solve("plane", Re_tau=Re) as s:
            ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), 12, 1 / Re, threads=1)
            path = Path(sys.argv[1]) / f"{name}_{dt}_{'whole' if whole else 'projector'}.state"
            st = pickle.loads(path.read_bytes()) if path.exists() else None
            r = Go.RealTime(ch, *Go.start(ch, energy), dt, 1.5, st=st, whole=whole)
            last = int(round(2 / dt))
            while len(r.track) - 1 < last:
                r.step()
                n = len(r.track) - 1
                if n % 5 == 0 or n == last:
                    path.with_suffix(".new").write_bytes(pickle.dumps(r.state()))
                    os.replace(path.with_suffix(".new"), path)
            q = np.array(r.track)
            s.result(Re_tau=Re, Re_b=Re * q[-1, 1])
        guard.close()
    except Exception as x:
        if type(x).__module__.endswith("b1d_row_guard"):
            return None
        raise
    return q[:, [0, 2, 3, 4, 5]], r.bad, r.leak(0, len(q) - 1)


if __name__ == "__main__":
    Path(sys.argv[1]).mkdir(parents=True, exist_ok=True)
    jobs = [(n, dt, w) for dt in (0.01, 0.02) for n in CASES for w in (False, True)]
    with ProcessPoolExecutor(4) as ex:
        got = dict(zip(jobs, ex.map(run, jobs)))
    clear = all(got.values())
    print("row guard:", "clear" if clear else "refused or stopped; nothing is printed")
    if clear:
        for n in CASES:
            for dt in (0.02, 0.01):
                a, b = got[n, dt, False], got[n, dt, True]
                for x, what in ((a, "as projector"), (b, "whole")):
                    q = x[0]
                    late = q[:, 0] > 0.05
                    print("%s step %g births %-12s: lowest average over the largest %.1e at t = %.2f (after t = 0.05: %.1e), of its own wave %.1e; steps below -1e-12: %d of %d; maps without certificate %d; budget miss %.2f%%" % (
                        n, dt, what, q[:, 3].min(), q[q[:, 3].argmin(), 0], q[late, 3].min(), q[:, 4].min(), (q[1:, 3] < -1e-12).sum(), len(q) - 1, x[1], 100 * x[2]))
                d = np.abs(b[0][:, 1:3] / a[0][:, 1:3] - 1).max(0)
                print("%s step %g: whole against projector, largest change over all steps: energy %.3f%%, largest <uv> %.3f%%" % (n, dt, *(100 * d)))
        print("line: births whole, no step below -1e-12 in any run:", "holds" if all((got[j][0][1:, 3] >= -1e-12).all() for j in jobs if j[2]) else "MISSES")
