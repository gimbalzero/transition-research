"""A look after part (a) of factor_search_plan.md: does the step decide whether strongly stirred real time has a state?  Declared on that page before it was made.  Re_tau 100, strength 2.5, 3 x 3 waves, 18 modes, births whole, to t = 1.
    python tools/v2_bench_step_look.py [STEP ...]"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import numpy as np  # noqa: E402
import v2_bench_factor_search as V  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402
from turbmom_v2_bench_checks import stirring  # noqa: E402


def run(dt):
    import tempfile
    ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), 18, 1 / 100, threads=1)
    r = Go.RealTime(ch, *Go.start(ch, 6.0), dt, 4.0, border=1e-6, Q=stirring(ch, 2.5), whole=True)

    def solve():
        for _ in range(int(round(1 / dt))):
            r.step()
        return r.m.U, (r.track[-1][2], r.leak(0, len(r.track) - 1), r.bad)
    try:
        how, got = V.guarded(ch, f"look_{dt}", Path(tempfile.mkdtemp()), solve)
    except (ValueError, np.linalg.LinAlgError) as x:
        return dt, f"ended by {type(x).__name__}: {x}, at t = {r.m.t:.3f}"
    return dt, how if got is None else "reached t = 1, row guard clear; energy %.4f, energy budget missed by %.1f%% of the work, maps without certificate %d" % (got[0], 100 * got[1], got[2])


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        for dt, text in ex.map(run, [float(x) for x in sys.argv[1:]] or (0.04, 0.02, 0.01, 0.005)):
            print("step %g: %s" % (dt, text), flush=True)
