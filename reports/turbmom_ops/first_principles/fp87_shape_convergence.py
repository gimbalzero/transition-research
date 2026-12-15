"""Item 8 of the operator audit (DERIV_LRA_T 9.14): convergence of the a'''' fixed point in n, by shape only.
e(xi) = sum over angles and components of Re R_cc(xi, xi), normalised by its max.  The two grids (n = 32 and 48 on
[0.01, 30]) share only their end nodes, so "the common nodes" is read as the n = 32 nodes: the n = 48 profile is
interpolated onto them with the grid's 6th-order Lagrange interpolation (reading fixed before any profile was seen).
Prints only the max abs difference of the normalised shapes and the node where it occurs: no kappa, I, P_tot or E.
Rule: <= 0.02 converged, else DEFECT.  args: state_coarse.npz n_coarse state_fine.npz n_fine."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
HERE = os.path.dirname(os.path.abspath(__file__)); S_ = os.path.join(HERE, "states_a6")
A_ = sys.argv[1:] or [os.path.join(S_, "smoke_a4_n32_run.npz"), "32", os.path.join(S_, "smoke_a4_n48_run.npz"), "48"]


def shape(f, n):
    r = np.load(f)["r"]; e = sum(np.real(np.diag(R)).reshape(3, n).sum(0) for R in r)
    return e / np.abs(e).max()


gc = UniformLog(int(A_[1]), 0.01, 30.0); gf = UniformLog(int(A_[3]), 0.01, 30.0); gc.below = gf.below = "zero"
ec = shape(A_[0], gc.n); ef = gf.interp_matrix(gc.xi) @ shape(A_[2], gf.n)
ef = ef / np.abs(ef).max(); d = np.abs(ec - ef); i = int(np.argmax(d))
print(f"item 8: max |e32/max - e48/max| = {d[i]:.4f} at xi = {gc.xi[i]:.4g} -> {'converged' if d[i] <= 0.02 else 'DEFECT: deciding grid must be finer'}")
