"""Screen-grade: random members of class C with N(xi, f) NON-INCREASING in xi (eddy viscosity falling outward at
fixed defect), m = 1 and 2: does S_round/S_plane stay > 1 (the conjectured extension of D48)?"""
import numpy as np
from a4_round_plane import ratio
rng = np.random.default_rng(5)
out = []
for i in range(80):
    m = [1.0, 2.0][i % 2]
    k = rng.integers(0, 3)
    if k == 0:      # steps down in xi, sharp, with f-dependence multiplying
        x0, w, r = rng.uniform(0.05, 1.0), rng.uniform(0.003, 0.1), 10 ** rng.uniform(-3, 0)
        g = rng.normal(size=2)
        N = lambda x, f, x0=x0, w=w, r=r, g=g: (r + (1 - r) / (1 + np.exp((x - x0) / w))) * np.exp(g[0] * f + g[1] * f * f)
    elif k == 1:    # power falloff
        p, e = rng.uniform(0, 4), rng.uniform(0.01, 1)
        g = rng.normal(size=2) * 2
        N = lambda x, f, p=p, e=e, g=g: (1 + x / e) ** (-p) * np.exp(g[0] * f + g[1] * np.sin(5 * f))
    else:           # two steps down (plateaus)
        a, b = np.sort(rng.uniform(0.05, 1.2, 2)); r1, r2 = 10 ** rng.uniform(-2, 0, 2)
        N = lambda x, f, a=a, b=b, r1=r1, r2=r2: 1 - (1 - r1) / (1 + np.exp(-(x - a) / 0.01)) * 1 - (r1 - r1 * r2) / (1 + np.exp(-(x - b) / 0.01))
    try:
        out.append((ratio(N, m), k, m))
    except Exception:
        pass
r = np.array([o[0] for o in out])
print(f"monotone-in-xi members solved {len(r)} of 80: S_round/S_plane min {r.min():.5f} max {r.max():.5f}; <= 1: {int((r <= 1).sum())}")
for k in range(3):
    b = np.array([o[0] for o in out if o[1] == k]); print(f"  family {k}: n {len(b)} min {b.min():.5f}")
