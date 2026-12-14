"""DERIV_LRA_T 9.6 (judge R1, R5): kappa of an (a'') fixed-point state.  Run ONLY after the 9.6 freeze commit.
I = I_window + I_A7:
  I_window = -int_0^{2 pi} dtheta int_{xi_min}^{xi_max} dxi/xi Re r_uv(theta; xi, xi)   (driver.kappa_of: trapezoid in
             s = ln xi, the angle sum 2 pi / Nt over [0, pi) times 2 by conjugate symmetry);
  I_A7     = nu(y) U'(y) = C_s P_tot^{1/3} xi_max^{-4/3}, the stress of the sub-table inertial range under the A7 eddy
             viscosity (U' = 1/y in units u_tau/kappa), with P_tot the window production that A7 uses.
kappa = sqrt(I).  args: state.npz n xi_min xi_max C_s  (several states may be given as repeated groups of five)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.driver import kappa_of
from lra_t.markov import production_total
a = sys.argv[1:]
for i in range(0, len(a), 5):
    f, n, xmin, xmax, Cs = a[i], int(a[i + 1]), float(a[i + 2]), float(a[i + 3]), float(a[i + 4])
    d = np.load(f); r = d["r"]; g = UniformLog(n, xmin, xmax); g.below = "zero"
    _, Iw = kappa_of(g, r); Pt = production_total(g, r, r.shape[0]); Ia = Cs * max(Pt, 0) ** (1 / 3) * xmax ** (-4 / 3)
    print(f"{os.path.basename(f)}: I_window {Iw:.5f}  I_A7 {Ia:.5f}  kappa {np.sqrt(Iw + Ia):.4f}  (window only {np.sqrt(max(Iw, 0)):.4f})")
