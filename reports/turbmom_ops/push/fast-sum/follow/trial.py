"""Trial of v2_follow.py on the bench's first user (stirred, Re_tau 20, mean flow free; form 1c): arrival without the cap, then with it; then the stirring taken down by prescribing the swirls' energy.
Every solve goes through the row guard. Printed: rounds, residuals, energy over its first value, stirring over the first. usage: trial.py <checkout with v2_bench.py and v2_follow.py> <start energy> [follow]"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
import numpy as np
sys.path[:0] = [os.path.join(sys.argv[1], p) for p in ("src", "tools", "validation")]
from b1d_row_guard import RowGuard
from turbmom import v2_bench as B, v2_bench_run as Go, v2_bench_cap as K
from turbmom.pair_sum_bench import cap_one
from turbmom.v2_follow import Follow
from turbmom_v2_bench_checks import stirring
K.one = cap_one; T0 = time.time(); ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), 12, 1 / 20, threads=1); s = B.ages(5e-3, 1.2, 1.6); U, R = Go.start(ch, float(sys.argv[2])); q = 1.0; Q1 = stirring(ch, 2.5)
closed = open(os.devnull, "w"); guard = RowGuard("follow trial", log=lambda *a: print(*a, file=closed)); f = lambda v: [float("%.2g" % a) for a in v]
def solved(cap, U, R, q, energy=None, line=1e-3):
    F = Follow(ch, B.Form1c(cap=cap), s, B.weights(s), Q1); seen = []
    with guard.solve("plane", Re_tau=20) as g:
        out = F.settle(U, R, q, energy, line, 25, seen.append); bulk = float(ch.w @ (ch.phi @ out[0]) / 2)
        if out[4]: g.result(Re_tau=20, Re_b=bulk * 20)
        else: g.failed("didn't settle")
    return out, seen, F.sums
(U, R, q, m, ok), h, n = solved(False, U, R, q); print(f"no cap, start energy {sys.argv[2]}: settled {ok} in {len(h)} evaluations, {n} sums; rate {f(a['rate'] for a in h)}; mean flow {f(a['mean'] for a in h)}; lowest {m['lowest']:.1e}", flush=True)
(U, R, q, m, ok), h, n = solved(True, U, R, q, line=1e-6); e0 = m["energy"]; print(f"cap on: settled {ok} in {len(h)}, {n} sums; rate {f(a['rate'] for a in h)}; energy {e0:.5f}; maps {m['maps']}, most cuts {m['cuts']}, lowest {m['lowest']:.1e}, uncertified {m['uncertified']}, {time.time() - T0:.0f} s", flush=True)
if "follow" in sys.argv and ok:
    last = None
    for share in (.8, .6, .4, .25, .15, .08, .04, .02, .01):
        old = (U, R, q); g = share * e0 / ch.total(R); U1, R1 = U, R * g; (U1, R1, q1, m, ok), h, n = solved(True, U1, R1, q * g, share * e0); print(f"energy {share:4.2f} of the first: settled {ok} in {len(h)}, stirring {q1:.4f}, its share of the supply {m['stirred']:.3f}, rate {m['rate']:.0e}, mean {m['mean']:.0e}, lowest {m['lowest']:.1e}, maps {m['maps']}, {time.time() - T0:.0f} s", flush=True)
        if not ok: break
        U, R, q = U1, R1, q1
guard.close()
