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


def figures(_):
    """P and Q by a second way: the whole exchange less the one with memory cut at a; and the figures change nothing"""
    ch = form.channel()
    r = Go.RealTime(ch, *Go.start(ch, 60.0), 0.04, 0.4, Q=stirring(ch, 2.5))
    for _ in range(12):
        r.step()
    m, before = r.m, r.m.R.copy()
    f = r.figures((0.12, 0.2))
    whole, miss = m.exchange(m.R, m.G, m.old), []
    cut = lambda n: whole - m.exchange(m.R, m.G[:n], m.old[:n])
    size = np.abs(whole).max()
    miss.append(np.abs(f["X"]["whole"] - whole).max() / size)
    miss += [np.abs(f["X"]["over %g" % a] - cut(int(round(a / 0.04)))).max() / size for a in (0.12, 0.2)]
    miss.append(np.abs(sum(f["X"]["quarter %d" % q] for q in (1, 2, 3, 4)) - whole).max() / size)
    miss.append(np.abs(f["X"]["quarter 3"] + f["X"]["quarter 4"] - cut(5)).max() / size)
    C = m.G[-1] @ m.old[-1] @ np.conj(np.swapaxes(m.G[-1], -1, -2))
    miss.append(abs(f["held"][0.4][0].sum() / ch.total(C) - 1))
    return miss, np.array_equal(before, m.R)


if __name__ == "__main__":
    guard = RowGuard("bench, real time", log=lambda *a: None)
    jobs = [(dt, b) for dt in (0.01, 0.02, 0.04) for b in (1e-6, 1e-8)]
    with ProcessPoolExecutor(4) as ex:
        fig = ex.submit(figures, 0)
        got = list(ex.map(run, jobs))
    for (dt, b), (ub, e, whole, late, low, own, over, bad) in zip(jobs, got):
        with guard.solve("plane", Re_tau=20) as s:
            s.result(Re_tau=20, Re_b=20 * ub)
        print("step %g border %.0e: energy at the end %.4f; budget missed by %.2f%% of the work, second half %.2f%%; lowest average %.1e, of its own wave %.1e; maps without certificate %d" % (dt, b, e, 100 * whole, 100 * late, low, own, bad))
    line("A", "largest eigenvalue of S = G R(birth) G^H against R(t), above 1", [g[6] - 1 for g in got], 1e-6, True)
    line("P, Q, K", "figures of the memory window against the exchange with a shorter memory, and against the survivors themselves", fig.result()[0], 1e-12)
    print("P, Q, K  taking the figures leaves the state as it was:", fig.result()[1])
    guard.close()
