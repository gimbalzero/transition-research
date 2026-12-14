"""fp60 (about 10 minutes): energy-norm Hermitian part of the A6 damping operator (fp59 set-up, n = 12, 16).
d/dt tr(W R) from damping = tr((W Gam + Gam^+ W) R); it is <= 0 for every R >= 0 iff the W-Hermitian part
H = S^+ (W Gh + Gh^+ W) S (Gh = S Sl Gam, restricted to the solenoidal range of S) is negative semidefinite.
Reported: extreme generalised eigenvalues of (H, S^+ W S), and xi_1 * max.  A positive value means the frozen eddy
damping can feed energy into some covariance (backscatter): a frozen-coefficient (Picard) solve need not exist."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.linalg import eigh
from fp59_lra_t_a6_spectrum import A6Cache, Config, initial_tables, HalfLine, Ops, Field, ModeCache, \
    alpha_quadrature, transfer_ops_theta, sol_basis, sol_basis_smooth

if __name__ == "__main__":
    print("fp60: energy-norm Hermitian part of the A6 damping (Gibbs field, theta = 0, cap 0.3/xi_1)")
    for n in (12, 16):
        cfg = Config(n=n, Nt=4, ntau=6, wall="limit"); g = HalfLine(n); tg = HalfLine(cfg.ntau)
        r, gop = initial_tables(cfg, g, tg, kernel="gibbs")
        for j in range(cfg.Nt):
            o = Ops(g, np.pi * j / cfg.Nt, wall="limit"); gop[j] = np.array([o.P * np.exp(-t) for t in tg.xi])
        F = Field(g, tg, r, gop); ops = Ops(g, 0.0, wall="limit")
        N, Gam, K = transfer_ops_theta(A6Cache(ModeCache(F, tg.xi, wall="limit")), 0.0,
                                       alpha_quadrature(0.0, 8, 16, 1 / g.xi[-1], 0.3 / g.xi[1]), [1.0])
        W = np.diag(np.tile(g.w, 3))
        for M in (None, n // 2):
            S, Sl = sol_basis(ops) if M is None else sol_basis_smooth(ops, M)
            Gh = S @ Sl @ Gam[0]
            H = S.conj().T @ (W @ Gh + Gh.conj().T @ W) @ S; B = S.conj().T @ W @ S
            lam = eigh(0.5 * (H + H.conj().T), 0.5 * (B + B.conj().T), eigvals_only=True)
            lab = "collocation" if M is None else f"smooth M={M:2d}"
            print(f"  n = {n:2d} {lab:12s}: max {lam.max():+.3e} min {lam.min():+.3e}; xi_1*max {g.xi[1] * lam.max():+.3f}",
                  flush=True)
