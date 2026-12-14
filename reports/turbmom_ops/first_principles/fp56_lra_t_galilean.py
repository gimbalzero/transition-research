"""fp56 (about a minute): Galilean invariance of the response equation with S1 (C3 of the judge re-review).
Adding a constant U0 to U = ln y everywhere (in L, in the mode cache advection phases, and in the phase of C) must
give G_eul -> e^{-i c U0 tau} G_eul exactly: the extra uniform advection only. A wrong sign of the C phase, or of the
cache phases, breaks this. Checked for the three shear-term options of response()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.driver import Config, initial_tables
from lra_t.grid import HalfLine
from lra_t.ops import Ops
from lra_t.field import Field
from lra_t.assemble import ModeCache
from lra_t.solve import s1_quadrature, response
cfg = Config(n=16, Nt=4, ntau=6)
g = HalfLine(cfg.n); tg = HalfLine(cfg.ntau)
r, gop = initial_tables(cfg, g, tg)
F = Field(g, tg, r, gop)
tf = np.linspace(0, 1.0, 9)
qq = s1_quadrature(8, 8, 0.05, 20.0)
th, U0 = 0.6, 0.7
def shifted_ops(u0):
    o = Ops(g, th)
    if u0:
        o.lnxi = o.lnxi + u0                                 # the wall node too: a uniform shift
        o.Aadv = o.Aadv - 1j * o.c * u0 * np.eye(3 * g.n)
        o.L = o.P @ o.Aadv
    return o
print("fp56: Galilean invariance of the S1 response")
for wgt in ("lag", "eul", "none"):
    out = []
    for u0 in (0.0, U0):
        c = ModeCache(F, tf); c.U = c.U + u0
        out.append(response(shifted_ops(u0), c, tf, qq, np.arange(len(tf)), weight=wgt))
    ph = np.exp(-1j * np.cos(th) * U0 * tf)[:, None, None]
    e = np.abs(out[1] - ph * out[0]).max() / np.abs(out[0]).max()
    print(f"  weight {wgt:4s}: max |G(U0) - e^(-i c U0 tau) G(0)| / max|G| = {e:.1e}")
    assert e < 1e-10
