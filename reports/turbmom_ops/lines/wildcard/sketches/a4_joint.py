"""Audition 4 (screen-grade): minimise S_round/S_plane over JOINT shapes N(xi, f) (log N bilinear on a 4 x 4 grid,
xi in [0, 1.2], f in [1/2, 1]), m = 1 or 2.  Usage: python a4_joint.py m seed"""
import sys
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import minimize
from a4_round_plane import ratio

m, seed = float(sys.argv[1]), int(sys.argv[2])
X, Fn = np.linspace(0, 1.2, 4), np.linspace(0.5, 1.0, 4)


def make(c):
    g = RegularGridInterpolator((X, Fn), np.clip(c, -12, 12).reshape(4, 4), bounds_error=False, fill_value=None)
    return lambda x, f: float(np.exp(g([[min(x, 1.2), min(max(f, 0.5), 1.0)]])[0]))


best = [np.inf, None]
def obj(c):
    try:
        v = ratio(make(c), m, 1e-8)
    except Exception:
        v = 10.0
    if v < best[0]:
        best[:] = [v, c.copy()]
    return v


rng = np.random.default_rng(seed)
minimize(obj, rng.normal(size=16) * 2, method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-3, fatol=1e-6))
c = best[1]
print(f"joint N(xi, f), m {m}, seed {seed}: S_round/S_plane {ratio(make(c), m, 1e-10):.5f} "
      f"(rtol 1e-7: {ratio(make(c), m, 1e-7):.5f}); log N grid {np.round(np.clip(c, -12, 12), 1).tolist()}", flush=True)
