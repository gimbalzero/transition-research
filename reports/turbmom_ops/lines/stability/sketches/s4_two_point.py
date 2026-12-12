"""Sketch S4 (screen-grade): Richardson-type two-point eddy viscosity on the wave (declared in STATE.md).
nu_wave(k) = nu_T (k0/k)^(4/3), k0 = c / y_1/2. For a temporal 2-D (or helical, n=1) wave of wavenumber alpha this is
a uniform viscosity nu_T (k0/alpha)^(4/3) for that wave, so Re_eff(alpha) = Re (alpha/k0)^(4/3).
"""
import sys
import numpy as np
from scipy.special import erf
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import os_solver as S

LN2 = np.log(2.0)
cl = lambda y: np.clip(y, -300, 300)
sech2 = (lambda y: 1 / np.cosh(cl(y)) ** 2, lambda y: -2 * np.sinh(cl(y)) / np.cosh(cl(y)) ** 3)
schl = (lambda r: (1 + r * r) ** -2, lambda r: -4 * r * (1 + r * r) ** -3)
gauss = (lambda y: -np.exp(-LN2 * y * y), lambda y: 2 * LN2 * y * np.exp(-LN2 * y * y))
erfp = (lambda y: erf(y), lambda y: 2 / np.sqrt(np.pi) * np.exp(-y * y))
h_r = np.sqrt(np.sqrt(2) - 1)
# name: (growth(alpha, Re), half-width h in profile units, k in R_profile = k/S, band, alpha range)
F = {"plane jet": (lambda a, R: S.growth_plane(*sech2, a, R, N=80), 0.8814, 3.5255, (0.100, 0.110), (0.03, 1.5)),
     "round jet": (lambda a, R: S.growth_round(*schl, a, R, n=1, N=80), h_r, 8 * h_r, (0.086, 0.102), (0.05, 1.2)),
     "plane wake": (lambda a, R: S.growth_plane(*gauss, a, R, N=80), 1.0, 2 * LN2, (0.060, 0.105), (0.03, 1.5)),
     "mixing layer": (lambda a, R: S.growth_plane(*erfp, a, R, sym="full", N=140, H=min(40 / a, 2000.0), yi=3.0),
                      0.4769, 1.8124, (0.060, 0.110), (0.01, 1.5))}   # erf: y_1/2 (U=0.5 dU/2) at 0.4769 l


def Rec(name, c):
    g, h, k, band, (alo, ahi) = F[name]
    k0 = c / h
    grow = lambda a, R: g(a, R * (a / k0) ** (4 / 3))
    a_s = np.geomspace(alo, ahi, 14)
    def best(R):
        return max(grow(a, R) for a in a_s)
    lo, hi = 0.05, 2000.0
    if best(hi) <= 0:
        return np.inf
    if best(lo) > 0:
        return 0.0
    for _ in range(18):
        mid = np.sqrt(lo * hi)
        lo, hi = (lo, mid) if best(mid) > 0 else (mid, hi)
    return np.sqrt(lo * hi)


for c in (0.1, 0.2, 0.5, 1.0, 2.0):
    out = []
    for name, (g, h, k, (blo, bhi), _) in F.items():
        r = Rec(name, c)
        out.append((name, r, k / bhi / r if r > 0 else np.inf, k / blo / r if r > 0 else np.inf))
    lo = max(o[2] for o in out)
    hi = min(o[3] for o in out)
    spread = max(o[2] for o in out) / min(o[3] for o in out)
    print(f"c = {c:4.2f}: " + "; ".join(f"{n} Re_c {r:7.2f} m {a:5.2f}-{b:5.2f}" for n, r, a, b in out)
          + f"  | worst-case margin spread {spread:.2f} ({'ALIVE' if spread <= 1.5 else 'dead'})", flush=True)
