"""Form 1c in real time on the bench's stirred first user (Re_tau 20): section 2 of reports/turbmom_ops/push/bench/real_time.md.  Start energy 60 without a past, to t = 0.4.
Is the demand G R(birth) G^H <= R(t) held at every age after every step; how the energy budget and the lowest average go with the step, at two borders."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import turbmom_v2_bench_form1c as form  # noqa: E402
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import v2_bench_cap  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402
from turbmom_v2_bench_checks import line, stirring  # noqa: E402

v2_bench_cap.one = Go.cap_tight


def run(job):
    dt, border = job
    ch, n = form.channel(), int(round(0.4 / dt))
    r = Go.RealTime(ch, *Go.start(ch, 60.0), dt, 0.4, border=border, Q=stirring(ch, 2.5), watch=True)
    for _ in range(n):
        r.step()
    q = np.array(r.track)
    return q[-1, 1], q[-1, 2], r.leak(0, n), r.leak(n // 2, n), q[:, 4].min(), q[:, 5].min(), r.over, r.bad


if __name__ == "__main__":
    guard = RowGuard("bench, real time", log=lambda *a: None)
    jobs = [(dt, b) for dt in (0.01, 0.02, 0.04) for b in (1e-6, 1e-8)]
    with ProcessPoolExecutor(4) as ex:
        got = list(ex.map(run, jobs))
    for (dt, b), (ub, e, whole, late, low, own, over, bad) in zip(jobs, got):
        with guard.solve("plane", Re_tau=20) as s:
            s.result(Re_tau=20, Re_b=20 * ub)
        print("step %g border %.0e: energy at the end %.4f; budget missed by %.2f%% of the work, second half %.2f%%; lowest average %.1e, of its own wave %.1e; maps without certificate %d" % (dt, b, e, 100 * whole, 100 * late, low, own, bad))
    line("A", "largest eigenvalue of S = G R(birth) G^H against R(t), above 1", [g[6] - 1 for g in got], 1e-6, True)
    guard.close()
