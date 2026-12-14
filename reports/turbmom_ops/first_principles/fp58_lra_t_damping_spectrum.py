"""fp58 (about 15 minutes): spectrum of the one-time damping operator of the YIK-type wall-grid LRA,
  R -> sum_t (Gam_t R G_t^+ + G_t R Gam_t^+),
on test tables (driver.initial_tables with G = P e^{-tau}, wall limits), in the solenoidal subspace. Diagnostic of
the assumption that the discrete closure is dissipative (realisable). Reported: max and min real part of the
eigenvalues.
 (1) full collocation basis, n = 8, 12, 16, alpha 8 x 16, cap 0.3/xi_1: the positive part grows with n (grid-scale);
 (2) dealiased smooth basis (sol_basis_smooth, M = n/2), n = 12, 16;
 (3) n = 12, M = 6, theta = 0: the alpha-quadrature refined (8 x 16, 16 x 32, 32 x 48)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.driver import Config, initial_tables
from lra_t.grid import HalfLine
from lra_t.ops import Ops
from lra_t.field import Field
from lra_t.assemble import ModeCache
from lra_t.quad import alpha_quadrature
from lra_t.solve import transfer_ops_theta, sol_basis, sol_basis_smooth

def tables(n):
    cfg = Config(n=n, Nt=4, ntau=6, wall="limit")
    g = HalfLine(n); tg = HalfLine(cfg.ntau)
    r, gop = initial_tables(cfg, g, tg)
    for j in range(cfg.Nt):
        o = Ops(g, np.pi * j / cfg.Nt, wall="limit"); gop[j] = np.array([o.P * np.exp(-t) for t in tg.xi])
    return g, tg, Field(g, tg, r, gop)

def spec(g, tg, F, th, basis, ap, ar):
    ops = Ops(g, th, wall="limit"); S, Sl = basis(ops)
    N, Gam, K = transfer_ops_theta(ModeCache(F, tg.xi, wall="limit"), th, alpha_quadrature(th, ap, ar, 1 / g.xi[-1], 0.3 / g.xi[1]), tg.w)
    hat = lambda A: Sl @ A @ S
    MG = sum(np.kron(hat(K["G"][t]).conj(), hat(Gam[t])) + np.kron(hat(Gam[t]).conj(), hat(K["G"][t])) for t in range(len(Gam)))
    ev = np.linalg.eigvals(MG)
    return ev.real.max(), ev.real.min()

print("fp58: damping-operator spectrum (max Re, min Re)")
for n in (8, 12, 16):
    g, tg, F = tables(n)
    for th in (0.0, np.pi / 2):
        a, b = spec(g, tg, F, th, sol_basis, 8, 16)
        print(f"  (1) collocation n = {n:2d}, theta = {th:.2f}: {a:+.2e} {b:+.2e}", flush=True)
for n in (12, 16):
    g, tg, F = tables(n)
    for th in (0.0, np.pi / 2):
        a, b = spec(g, tg, F, th, lambda o: sol_basis_smooth(o, n // 2), 8, 16)
        print(f"  (2) smooth M = {n // 2}, n = {n:2d}, theta = {th:.2f}: {a:+.2e} {b:+.2e}", flush=True)
g, tg, F = tables(12)
for ap, ar in ((8, 16), (16, 32), (32, 48)):
    a, b = spec(g, tg, F, 0.0, lambda o: sol_basis_smooth(o, 6), ap, ar)
    print(f"  (3) smooth M = 6, n = 12, alpha {ap} x {ar}: {a:+.2e} {b:+.2e}", flush=True)
