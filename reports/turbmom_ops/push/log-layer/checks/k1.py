"""K1: the toy closure of ../made_up.md, T1: J(e) and the loop I = J(1/50 + c sqrt(I)); and K6 for the wall (u = 0 below the net must miss)"""
import sys

from scipy.optimize import brentq

sys.path.insert(0, __file__.rsplit("/reports/", 1)[0] + "/src")
from turbmom.loglayer import Heights, toy  # noqa: E402

nets = {"coarse": (dict(d=0.14, step=0.7, y0=0.02, y1=16), 10), "fine": (dict(d=0.1, step=0.5, y0=0.01, y1=20), 14), "wall u = 0": (dict(d=0.14, step=0.7, y0=0.02, y1=16, bottom="stick"), 10)}
for name, (kw, n) in nets.items():
    h = Heights(**kw)
    J = [toy(h, e, n) for e in (0.05, 0.1, 0.2, 0.4)]
    loop = [brentq(lambda I: toy(h, 0.02 + c * I**0.5, n) - I, 1e-3, 3, xtol=1e-7) for c in (0.5, 1.0)]
    print(f"{name:10s} heights {h.N:3d} directions {n}:  J(0.05, 0.1, 0.2, 0.4) = " + " ".join(f"{a:.6f}" for a in J) + f"   I(c = 0.5) = {loop[0]:.6f}  I(c = 1) = {loop[1]:.6f}", flush=True)
