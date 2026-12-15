"""DERIV 9.12, step 4 (the wall edge, owner decision 2026-12-15): is the lower-edge growth of L + G7 (fp76) an energy
flux through the window bottom in the A7 operator?  A diagnostic (numerics test), not evidence for any law.

Paper (written before this script was run):
- [EXACT] At theta = pi/2 (k_x = 0) L is lift-up only, P[-(1/xi) v e_1], which is nilpotent: no exponential growth.
- [EXACT] For the continuous A7 operator (nu f')' - nu f, int f* (nu f')' dxi = -nu f* f' |_{xi_min} - int nu |f'|^2.
  With no condition at xi_min the boundary term has either sign, so the operator can inject energy there.  With
  nu = c xi, the injection rate of a mode confined near xi_min scales as nu(xi_min)/xi_min^2 ~ 1/xi_min: fp76's scaling.
- Test (decision rule fixed before the run): the edge growth is "the A7 boundary flux" if all hold at n = 32,
  xi_min = 0.01 and theta = pi/2:
  (a) L alone: max Re eig <= 1e-6;
  (b) the W-Hermitian part of the unprojected A7 block, (W A + A^H W)/2, has a positive generalised eigenvalue whose
      eigenvector peaks at xi_min;
  (c) the summation-by-parts form A_sbp = -W^-1 D^H W diag(nu) D - diag(nu) (the zero-flux form, W-negative definite)
      in place of A7 makes max Re eig of L + G7 <= 1e-6 at both theta = 0 and pi/2.
  Otherwise the growth has another source, and the next candidate is the solenoidal projector at the edge.
G7 uses the coarse a'' production, as fp76.  Prints no kappa, stress, production or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.linalg import eigh
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import subgrid_op, nu_subgrid, production_total
from lra_t.solve import sol_basis_smooth
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.path.join(HERE, "states_a6", "coarse.npz")); r = d["r"]
g32 = UniformLog(32, 0.01, 30.0); g32.below = "zero"; Pt = production_total(g32, r, 8)


def maxeig(ops, S, Sl, M):
    w, V = np.linalg.eig(Sl @ M @ S); i = np.argmax(w.real); v = S @ V[:, i]
    amp = np.abs(v.reshape(3, ops.n)).sum(0)
    return w.real[i], ops.g.xi[np.argmax(amp)]


for n, xmin in ((27, 0.03), (32, 0.01), (37, 0.003)):
    g = UniformLog(n, xmin, 30.0); g.below = "zero"; nu = nu_subgrid(g, Pt, 0.256); W = g.w; D = g.D
    A7 = D @ (nu[:, None] * D) - np.diag(nu)
    Asbp = -(D.conj().T * W[None, :]) @ (nu[:, None] * D) / W[:, None] - np.diag(nu)
    H = 0.5 * ((W[:, None] * A7) + (W[:, None] * A7).conj().T)
    lam, U = eigh(H, np.diag(W)); top = U[:, -1]
    Hs = 0.5 * ((W[:, None] * Asbp) + (W[:, None] * Asbp).conj().T)
    print(f"xi_min {xmin} (n {n}): A7 W-Hermitian max {lam[-1]:+.4f} (peaks at xi {g.xi[np.argmax(np.abs(top))]:.3g}); "
          f"SBP form W-Hermitian max {eigh(Hs, np.diag(W), eigvals_only=True)[-1]:+.2e}")
    for th in (0.0, np.pi / 2):
        ops = Ops(g, th); P = smooth_projector(g, (np.cos(th), np.sin(th)), None, weighted=True)
        S, Sl = sol_basis_smooth(ops, None, weighted=True)
        G7 = subgrid_op(ops, P, nu); G7s = P @ np.kron(np.eye(3), Asbp) @ P
        out = [maxeig(ops, S, Sl, M) for M in (ops.L, G7, ops.L + G7, ops.L + G7s)]
        print(f"  theta {th:.2f}: max Re  L {out[0][0]:+.4f}  G7 {out[1][0]:+.4f} (xi {out[1][1]:.3g})  "
              f"L+G7 {out[2][0]:+.4f} (xi {out[2][1]:.3g})  L+G7_sbp {out[3][0]:+.4f} (xi {out[3][1]:.3g})")
