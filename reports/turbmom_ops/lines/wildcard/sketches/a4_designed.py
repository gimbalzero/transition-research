"""Audition 4 (screen-grade): a DESIGNED member aimed at S_round < S_plane (two-drop, f-threshold collapse).
N(xi, f) = Nslow for f >= f0; tiny for fs < f < f0 (collapse); for f <= fs: huge except in a window
[x1, x2] where N = Nwin (second drop to 1/2 at xi = 1). Eddy viscosity (m = 1). Smooth tanh steps."""
import itertools
import numpy as np
from a4_round_plane import ratio

def member(f0, fs, Nslow, x1, x2, Nwin, w=0.004, tiny=1e-4, huge=1e4):
    s = lambda z: 0.5 * (1 + np.tanh(z / w))
    def N(x, f):
        hi = s(f - f0)                      # 1 above f0
        mid = s(f - fs) * (1 - hi)          # between fs and f0
        lo = 1 - s(f - fs)                  # below fs
        win = s(x - x1) * s(x2 - x)
        Nlo = np.exp(np.log(huge) * (1 - win) + np.log(Nwin) * win)
        return hi * Nslow + mid * tiny + lo * Nlo
    return N

best = (9, None)
for f0, fs, Nslow, x1, Nwin in itertools.product((0.97, 0.9), (0.6, 0.53), (0.3, 1.0, 3.0), (0.5, 0.7, 0.85), (0.03, 0.3)):
    try:
        r = ratio(member(f0, fs, Nslow, x1, 1.2, Nwin), 1.0, 1e-8)
    except Exception:
        continue
    if r < best[0]:
        best = (r, (f0, fs, Nslow, x1, Nwin))
        print(f"f0 {f0} fs {fs} Nslow {Nslow} x1 {x1} Nwin {Nwin}: S_round/S_plane {r:.5f}", flush=True)
r, p = best
print("best", r, p, "check rtol 1e-10:", ratio(member(*p[:4], 1.2, p[4]), 1.0, 1e-10))
