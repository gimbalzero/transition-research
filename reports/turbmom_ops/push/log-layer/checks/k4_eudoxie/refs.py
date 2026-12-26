"""Reference numbers on Honorine's two nets for B = 100, committed before they are compared: round_program of ../k4.py at the waves the nets hold, ky = 7.9, 15.9, 16.9"""
import sys, numpy as np
sys.path.insert(0, __file__.rsplit("/", 2)[0]); sys.path.insert(0, __file__.rsplit("/reports/", 1)[0] + "/src")
import k4
from turbmom.loglayer import Heights
for name, d, step in (("coarse", 0.14, 0.7), ("fine", 0.1, 0.5)):
    h = Heights(0.01, 40, d, step)
    print(f"{name}: heights {h.N}, lowest row {h.yr[0]:.3e}")
    for ky in (7.94, 15.9, 16.9):
        k = h.yr[np.argmin(abs(h.yr - ky))]
        for r in (0.0, 0.5, 1.0):
            a = k4.round_program(k, r * k, 6.0, 54, 20)
            print(f"  ky {k:8.4f} vertical/k {r}: gain {a[0]:.6e}  loss {a[1]:.6e}  h {a[2]:.6e}", flush=True)
