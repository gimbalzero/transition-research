"""Diagnostic (not a test, not part of criterion B): effective sample size of the frozen c1 particle method during
the straight-shear spin-up, one seed of 100 000 particles. Line C sandbox, screen-grade."""
import sys, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c1_particles import isotropic, step, ratios
rng = np.random.default_rng(5); n = 100_000
k, u = isotropic(n, rng)
for i in range(1, 1601):
    step(k, u, 0.025, 0.0, rng)
    if i % 400 == 0:
        e = np.sum(u*u, 1); s = np.sort(e)[::-1]
        print(f"St {i*0.025:5.1f}: effective sample size {e.sum()**2/np.sum(e*e):9.1f} of {n}; top 0.1% hold {s[:n//1000].sum()/e.sum():.1%}; ratios", " ".join(f"{v:.3f}" for v in ratios(u)), flush=True)
