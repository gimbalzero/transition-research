"""CPU time of one evaluation (memory with its fading and cap, gain and loss) on nets of the size of B = 100, 200, 400.  State and h are made up (T3's averages); only times are printed.
Each part is timed on a few ages or steps and counted up.  usage: timing.py B y1 nt dp [d step far]"""
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

import k7  # noqa: E402
from turbmom.loglayer import Ages, Cap, Exchange, Heights, Memory, Pairs  # noqa: E402

B, y1, nt, dp = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
d, step, far = (float(a) for a in sys.argv[5:8]) if len(sys.argv) > 5 else (0.14, 0.7, 0.09)
clock = time.process_time
y0, cut, STEPS = 0.01, 0.03, 2
h = Heights(y0, y1, d, step)
P = Pairs(h, nt, dp=dp, far=far, fine=0.8, plow=h.yr[0])
P.gspace = P.pressure_partner()
full, ticks = Ages(y0, 0.3, 12.0), Ages(0.05, 0.3, 12.0 / y0)
na, nc = len(full.s), len(ticks.s)
X = Exchange(P, full, ticks, cut, 3)
R = k7.state(h, P.tin, 0.3)
print(f"B {B:.0f}: heights {h.N}, directions {nt}, partner sizes {len(P.lp)}, ratios {P.nl}, ages {na}, clock {nc}, steps between ages {STEPS}", flush=True)


def cost(f, n=1):
    t = clock()
    for _ in range(n):
        out = f()
    return (clock() - t) / n, out


one = np.broadcast_to(np.eye(h.n) + 0j, R.shape)
t_read, (C, K) = cost(lambda: (P.velocity(one @ R) * X.qp, P.answer(one)))
t_trio, (F, S) = cost(lambda: P.trios(C / P.p[:, None] ** 2, K * (P.p**2 * P.top)[:, None]))
t_right, _ = cost(lambda: (P.right(F, "flux"), P.right(S * X.qk, "velocity")))
del C, K, F, S
t_slope, D = cost(lambda: P.slopes(R))
t_fade, H = cost(lambda: P.fading(D / P.p[:, None]))
t_rs, _ = cost(lambda: P.right(H, "slopes"))
del D, H
# the interpolation in age of the tables and the sum over the first height
big = np.zeros((6, nt, 27, len(P.lp), P.nl), np.complex64)
A = np.random.default_rng(0).random((len(P.lp), 6))
t_mix, _ = cost(lambda: np.einsum("pa,atcpl->tcpl", A, big, optimize=True))
del big
Z = np.zeros((nc, 1, 6, h.nr, h.n), np.complex64)
t_col, _ = cost(lambda: X.collect(Z))
del Z
mem = Memory(X, 1 / B, True, 1e-6, STEPS)
hh = np.array([h.visc * 0.2 + 0j] * nt)
t_step, E = cost(lambda: mem._step(mem.L - hh, mem.L - hh, 0.3))
cap = Cap(R, 1e-6)
t_cap, _ = cost(lambda: cap(E, R))
steps = STEPS * (na - 1)
pair = na * t_read + nc * (t_trio + t_right + 1.0 * t_mix) + 2 * nt * t_col
fade = na * t_slope + nc * (t_fade + t_rs + 36 / 27 * t_mix) + nt * t_col
march = steps * t_step
print(f"core minutes: gain and loss {pair/60:.1f}; h once {fade/60:.1f}, with its survivors {(fade + 2*march)/60:.1f}; G {march/60:.1f}; cap {steps*t_cap/60:.1f} ({t_cap/nt:.2f} s a problem)")
for n in (2, 4, 12):
    print(f"  evaluation with {n} repetitions of h: {(pair + n*(fade + 2*march) + march + steps*t_cap)/60:.0f} core minutes")
