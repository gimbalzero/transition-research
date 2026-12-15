"""Why the operator response of fp72 diverges: spectra, in the reduced solenoidal basis of fp62, of L + G7 and of the
S1 operator at tau -> infinity with the a'' weights (1/mu_q), at the frozen coarse a'' state, theta = 0 and pi/2.
A diagnostic of whether A6 has a well-posed fuller version on this grid.  Prints no kappa, stress, production or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, MuField, subgrid_op, nu_subgrid, production_total
from lra_t.response import s1_operator
from lra_t.solve import s1_quadrature, sol_basis_smooth
HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.path.join(HERE, "states_a6", "coarse.npz")); r, mu = d["r"], d["mu"]
g = UniformLog(32, 0.01, 30.0); g.below = "zero"; nu = nu_subgrid(g, production_total(g, r, 8), 0.256)
QQ = s1_quadrature(96, 8, 1 / 3000, 3000); mf = MuField(mu)
for th in (0.0, np.pi / 2):
    ops = Ops(g, th); modes = A6Modes(g, r, None); k = (np.cos(th), np.sin(th)); K = modes.mode(k)
    S, Sl = sol_basis_smooth(ops, None, weighted=True); Gs = subgrid_op(ops, K["P"], nu)
    B0 = Sl @ (ops.L + Gs) @ S; e0 = np.linalg.eigvals(B0)
    S1 = s1_operator(g.D, k, QQ[0], np.array([w / mf.rate(q) for q, w in zip(*QQ)]), [modes.mode(q)["R"].T for q in QQ[0]])
    e1 = np.linalg.eigvals(Sl @ S1 @ S); e2 = np.linalg.eigvals(B0 + Sl @ S1 @ S)
    print(f"theta {th:.2f}: L+G7 max Re {e0.real.max():+.3f} min {e0.real.min():.1f}; S1(inf) max Re {e1.real.max():+.2f} "
          f"min {e1.real.min():.2f}, {int((e1.real > 0).sum())} of {len(e1)} eigenvalues with Re > 0; "
          f"L+G7+S1 max Re {e2.real.max():+.2f}")
