"""Reference height of the drag balance from geometry (ideas/rough_reference_height.md, argument and lines pushed first, b6abdf4e).
Geometry and k_s only: no friction or Delta U+ value is read.  The four surfaces' statistics are data/rough_wall_transitional/surfaces.dat."""
import math
from pathlib import Path

import numpy as np
from scipy.stats import gamma, norm

K, BS = 0.401, 8.5
SURF = Path(__file__).resolve().parents[1] / "data/rough_wall_transitional/surfaces.dat"


def height(y, a, lam):
    """(z/k_s, U+(z)) with y in k_s from the zero plane, a(y) dy frontal area per plan area, lam its total."""
    U = np.where(y > 0, np.log1p(math.exp(K * BS) * np.maximum(y, 0.0)) / K, 0.0)
    Uz = math.sqrt(np.trapezoid(U**2 * a, y) / lam)
    return math.expm1(K * Uz) / math.exp(K * BS), Uz


def cubes(density, ks_k):
    y = np.linspace(-density, 1 - density, 200001)            # in cube heights, from the mean plane
    return height(y / ks_k, np.full_like(y, density) * ks_k, density), density


def spheres(ks_k):
    cell = math.sqrt(3) / 2                                   # plan area per close-packed sphere of diameter 1
    mean = math.pi / 4 / cell * (0.5 + 1 / 3)                 # upper envelope, gaps down to the plate
    s = np.linspace(0, math.pi, 200001)
    b = 0.5 * (1 - np.cos(s))
    a = 2 * np.sqrt(np.maximum(b * (1 - b), 0)) / cell
    lam = math.pi / 4 / cell
    return height((b - mean) / ks_k, a * ks_k, lam), lam


def irregular(rms, sk, es):
    s = np.linspace(-8, 12, 400001)
    p = norm.pdf(s) if abs(sk) < 1e-6 else gamma.pdf(math.copysign(1, sk) * s * 2 / abs(sk) + 4 / sk**2, 4 / sk**2) * 2 / abs(sk)
    return height(s * rms, p * es / 2 / rms, es / 2), es / 2


def show(name, result):
    (c, U), lam = result
    print(f"{name:26s} c {c:7.4f}  lambda {lam:.3f}  C_D {2 / (lam * U * U) if U else math.inf:7.3f}  "
          f"z+ = 30 to 60 at k_s+ {30 / c:6.0f} to {60 / c:6.0f}  z+ at k_s+ 90: {90 * c:5.1f}")
    return c


cs = show("sand (packed spheres)", spheres(1.0))
c4 = show("cubes, plan density 1/4", cubes(0.25, 1.6))
c9 = show("cubes, plan density 1/9", cubes(1 / 9, 1.6))
for line in SURF.read_text().splitlines():
    f = line.split()
    if f and f[0] in ("grit", "graphite", "barros_p05", "barros_p15"):
        rms, sk, es = map(float, f[1:4])
        show(f[0], irregular(rms, sk, es))
        for g in (1.45, 1 / 1.45):
            show(f"  k_s x {g:.2f}", irregular(rms / g, sk, es))
print(f"line 2, cubes above sand: {c4 > cs and c9 > cs};  line 3, 90 c for sand at least 30: {90 * cs >= 30}")
