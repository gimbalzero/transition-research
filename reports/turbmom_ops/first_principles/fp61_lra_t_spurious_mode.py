"""fp61 (about 10 minutes): the spurious divergence-free mode of the collocation projector, and the fix.
(1) On the Chebyshev-Lobatto grid with the top node dropped, v = 1 - T_N vanishes at the wall and at the top and has
    D v = 0 at every interior node (T_N' = 0 at the interior Lobatto nodes): the collocation Leray projector cannot
    remove it.  Shown: |D v| interior, and the odd/even ratio of the projected vv of a large-scale Gibbs mode.
(2) A6 damping operator (fp59 set-up, exact closed-form Gibbs field, alpha 8 x 24) with every mode's covariance and
    response projected onto the dealiased solenoidal space (assemble.smooth_projector, M = n/2) instead of the
    collocation projector: max Re eig, HalfLine and LogLine.
(3) The YIK cross form (fp58 operator, lags, G = P e^{-tau}) with ModeCache(smooth = M), with and without L.
Assumption tested: the anti-damping of fp58-fp60 is a property of the closure (it is not: it is the spurious mode)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import HalfLine, LogLine
from lra_t.ops import Ops
from lra_t.field import Field
from lra_t.driver import Config, initial_tables, gibbs_kernel
from lra_t.transfer import triad_ops, dmats
from lra_t.assemble import projector, smooth_projector, ModeCache
from lra_t.quad import alpha_quadrature
from lra_t.solve import transfer_ops_theta, sol_basis_smooth


def grids(n):
    return (("HalfLine", HalfLine(n), None), ("LogLine", LogLine(n, 1e-2, 30.0), 1e-2))


def a6_max(g, n, xcap, smooth):
    M = n // 2
    def mode(m):
        a = np.hypot(*m); P = projector(g, m) if smooth is None else smooth_projector(g, m, M)
        R = 0.1 / a**2 * P @ np.kron(np.eye(3), gibbs_kernel(a * g.xi)) @ P.conj().T
        return dict(P=P, G=P[None], Q=(0.5 * (R + R.conj().T))[None], D=dmats(g.D, m))
    k = (1.0, 0.0); K = mode(k); S, Sl = sol_basis_smooth(Ops(g, 0.0), M)
    Pq, Wq = alpha_quadrature(0.0, 8, 24, 1 / g.xi[-1], 0.3 / xcap)
    Gt = 0
    for p, w in zip(Pq, Wq):
        q = (k[0] - p[0], k[1] - p[1])
        for x in ((p[0], p[1]), q):
            y = (k[0] - x[0], k[1] - x[1]); A, B = mode(x), mode(y)
            Gt = Gt + w * triad_ops(n, K["D"], K["P"], K["G"], A["D"], A["Q"], B["D"], B["P"], B["G"], B["Q"], [1.0])[1][0]
    return np.linalg.eigvals(Sl @ Gt @ S).real.max()


if __name__ == "__main__":
    print("fp61: spurious mode of the collocation projector, and the dealiased fix")
    for name, g, _ in grids(16):
        n = g.n; T = np.cos(n * np.arccos(np.clip(g.x, -1, 1))); v = 1 - T
        p = (0.0443 * np.cos(2.85), 0.0443 * np.sin(2.85)); P = projector(g, p)
        R = P @ np.kron(np.eye(3), gibbs_kernel(np.hypot(*p) * g.xi)) @ P.conj().T
        vv = np.real(np.diag(R))[n:2 * n]
        print(f"  (1) {name}: v = 1 - T_N: v(wall) {v[0]:.1e}, max |D v| interior {np.abs(g.D @ v)[1:].max():.1e} "
              f"(vs |D T_1| ~ {np.abs(g.D @ g.x)[1:].max():.1e}); projected vv odd/even mean "
              f"{vv[1::2].mean() / max(vv[2::2].mean(), 1e-300):.1e}")
    for name, g, xm in grids(16):
        xcap = xm if xm is not None else g.xi[1]
        print(f"  (2) {name} n = 16, A6 damping max Re: collocation {a6_max(g, 16, xcap, None):+.3e}   "
              f"dealiased {a6_max(g, 16, xcap, 8):+.3e}", flush=True)
    for name, g, xm in grids(16):
        n = g.n; M = n // 2; cfg = Config(n=n, Nt=4, ntau=6); tg = HalfLine(cfg.ntau)
        r, gop = initial_tables(cfg, g, tg, kernel="gibbs")
        for j in range(cfg.Nt):
            o = Ops(g, np.pi * j / cfg.Nt); gop[j] = np.array([o.P * np.exp(-t) for t in tg.xi])
        F = Field(g, tg, r, gop); xcap = xm if xm is not None else g.xi[1]
        for th in (0.0, np.pi / 2):
            ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, M)
            N, Gam, K = transfer_ops_theta(ModeCache(F, tg.xi, smooth=M), th,
                                           alpha_quadrature(th, 8, 24, 1 / g.xi[-1], 0.3 / xcap), tg.w)
            hat = lambda A: Sl @ A @ S
            MG = sum(np.kron(hat(K["G"][t]).conj(), hat(Gam[t])) + np.kron(hat(Gam[t]).conj(), hat(K["G"][t]))
                     for t in range(len(Gam)))
            Lh = hat(ops.L); I = np.eye(Lh.shape[0])
            a = np.linalg.eigvals(MG).real.max(); b = np.linalg.eigvals(MG + np.kron(I, Lh) + np.kron(Lh.conj(), I)).real.max()
            print(f"  (3) {name} n = 16, theta = {th:.2f}: cross-form damping max Re {a:+.3e}; with L {b:+.3e}", flush=True)
