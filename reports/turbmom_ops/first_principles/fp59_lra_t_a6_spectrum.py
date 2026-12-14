"""fp59 (about 20 minutes): the Markovianised (A6, DERIV_LRA_T section 9) one-time operators on a correlated test
field (driver.gibbs_kernel, c = 0.5; G = P e^{-tau}; wall limits; theta = 0; alpha 8 x 16; cap 0.3/xi_1).
Under A6 the damping is Gam R + R Gam^+ with one operator Gam (Q = R, G = P, unit lag weight), so its spectrum is
eig(Gam) + conj eig(Gam).  Reported per (n, basis):
  max and min Re eig(Gam) in the solenoidal subspace; the node where the top eigenvector peaks;
  min eigenvalue of the A6 noise N + N^+ (realisability of F requires >= 0 up to round-off);
  xi_1 * max Re: the growth measured in the local eddy rate 1/xi_1 at the first node.
Assumption tested: the discrete eddy damping is dissipative mode by mode (it is not: both signs, at the local rate)."""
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


class A6Cache:
    """Equal-time A6 modes: G = P, Q = R (single lag, no advection phase)."""
    def __init__(s, c): s.c = c; s.F = c.F
    def mode(s, m):
        K = dict(s.c.mode(m)); K["G"] = K["P"][None]; K["Q"] = K["Q"][:1]; return K


if __name__ == "__main__":
    print("fp59: A6 one-time operators on the Gibbs test field (theta = 0, cap 0.3/xi_1)")
    for n in (12, 16, 24):
        cfg = Config(n=n, Nt=4, ntau=6, wall="limit")
        g = HalfLine(n); tg = HalfLine(cfg.ntau)
        r, gop = initial_tables(cfg, g, tg, kernel="gibbs")
        for j in range(cfg.Nt):
            o = Ops(g, np.pi * j / cfg.Nt, wall="limit"); gop[j] = np.array([o.P * np.exp(-t) for t in tg.xi])
        F = Field(g, tg, r, gop)
        ops = Ops(g, 0.0, wall="limit")
        N, Gam, K = transfer_ops_theta(A6Cache(ModeCache(F, tg.xi, wall="limit")), 0.0,
                                       alpha_quadrature(0.0, 8, 16, 1 / g.xi[-1], 0.3 / g.xi[1]), [1.0])
        for M in (None, n // 2):
            S, Sl = sol_basis(ops) if M is None else sol_basis_smooth(ops, M)
            ev, V = np.linalg.eig(Sl @ Gam[0] @ S); i = np.argmax(ev.real)
            a = np.abs((S @ V[:, i]).reshape(3, n)).max(0)
            Nh = Sl @ (N + N.conj().T) @ Sl.conj().T
            nmin = np.linalg.eigvalsh(0.5 * (Nh + Nh.conj().T)).min()
            lab = "collocation" if M is None else f"smooth M={M:2d}"
            print(f"  n = {n:2d} {lab:12s}: Re eig(Gam) max {ev.real.max():+.3e} min {ev.real.min():+.3e}; "
                  f"peak node {a.argmax()}; xi_1*max {g.xi[1] * ev.real.max():+.3f}; noise min eig {nmin:+.2e}", flush=True)
