"""Cost of one steady solve of form 1c, core hours, low / middle / high (middle = geometric mean unless given). Times per step are measured (speed.log, full_size.log, Thorvald's map times);
ages, stored pairs and cuts are Thorvald's (ideas/round_4/test/thorvald/cost.py.txt); evaluations and extra sums from count_rounds.log and inner.log (round field). No full solve was timed."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from speed import sizes, best, vector_sum, g
def pair_time(n, r, dt, M=32):
    ps = sizes(n, r, dt); z = lambda k: (g.normal(size=(k, n, M, n)) + 1j * g.normal(size=(k, n, M, n))).astype(np.result_type(dt, np.complex64)); C, G = z(9), z(18); return best(lambda: vector_sum(ps, C, G, 8), 5) / M
gm = lambda a, b: (a * b)**.5; H = 3600.
a, b = pair_time(14, 28, np.float32), pair_time(22, 56, np.float64); print(f"bare sum per pair and age: 14/28 single {a * 1e3:.2f} ms, 22/56 double {b * 1e3:.2f} ms")
full = 1.84 / 2048                                                            # s per pair and age with everything around it, 14/28 (full_size.log)
size = {180: dict(n=14, pairs=(2048, 2048), t=full, ages=30, maps=(.033, .4)), 1000: dict(n=22, pairs=(3000, 6000), t=full * b / a, ages=36, maps=(.046, .55))}
ev, extra = (5, 10, 22), (2, 6, 12)                                           # evaluations; extra partner sums in each renewal (guide: loss only .. both nets)
for R, q in size.items():
    s = [p * q["t"] * q["ages"] / H for p in q["pairs"]]; s = (s[0], gm(*s), s[1]); f = [x * 4.38 / 1.84 for x in s]; m = [q["n"]**2 * q["ages"] * 2 * t / 3 / H for t in q["maps"]]; m = (m[0], gm(*m), m[1]); mem = .013 * (q["n"] / 24)**2 * (1 if R == 180 else 2.7 * 1.2)
    row = lambda e, x, cap=1: " / ".join(f"{e[i] * (s[i] + f[i] + mem + cap * m[i]) + e[i] * x[i] * s[i]:.1f}" for i in range(3)); th = (10, 18, 30)
    print(f"Re_tau {R}: one evaluation, core hours: sum {s[0]:.3f}-{s[2]:.3f}, fading {f[0]:.3f}-{f[2]:.3f}, memory {mem:.4f}, cap {m[0]:.3f}-{m[2]:.3f}\n   solve, rounds as counted here ({ev}, extra sums {extra}): {row(ev, extra)};  without cap {row(ev, extra, 0)};  with the rounds assumed before {th}: {row(th, (0, 0, 0))}")
