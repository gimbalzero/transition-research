"""fp55 (about 2.5 minutes): the response equation of the frozen rival (a) (DERIV_LRA_T 8.9) at the frozen coarse
numerics (n = 24, N_tau = 8, q quadrature 32 x 16, grid-tied rho cuts), from the initial tables of lra_t.driver.
max |G(tau)| at the table lags, for theta = 0 (streamwise) and pi/2 (spanwise), and three forms of the shear term in
the displacement X entering C = <X^* u>:
  lag  - frozen: X_1 = int (u_1 + U'(y)(t - r) u_2) dr, label frame;
  eul  - X_1 = int u_1 dr - U'(y) int (r - s) u_2 dr, the particle now at y;
  none - plain YIK: no shear term in X.
Assumption tested: A1, second order in X, at S tau ~ 1. No kappa is computed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.driver import Config, initial_tables, rho_cuts
from lra_t.grid import HalfLine
from lra_t.ops import Ops
from lra_t.field import Field
from lra_t.assemble import ModeCache
from lra_t.solve import s1_quadrature, response
np.seterr(all="ignore")
cfg = Config()
g = HalfLine(cfg.n); tg = HalfLine(cfg.ntau)
r, gop = initial_tables(cfg, g, tg)
F = Field(g, tg, r, gop); lo, hi = rho_cuts(cfg, g)
tf = [0.0]
for a, b in zip(tg.xi[:-1], tg.xi[1:]):
    tf += list(np.linspace(a, b, cfg.sub + 1)[1:])
tf = np.array(tf); idx = np.arange(0, len(tf), cfg.sub)
cf = ModeCache(F, tf); qq = s1_quadrature(cfg.qrho, cfg.qpsi, lo, hi)
print("fp55: response growth, frozen coarse numerics; table lags", np.round(tg.xi, 2))
for th in (0.0, np.pi / 2):
    ops = Ops(g, th)
    for wgt in ("lag", "eul", "none"):
        Ge = response(ops, cf, tf, qq, idx, weight=wgt)
        print(f"  theta {th:.2f} {wgt:4s}: max|G| " + " ".join(f"{np.abs(x).max():.1e}" for x in Ge))
