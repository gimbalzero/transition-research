"""W gate (DERIV 9.9 F3): rho_W = I(xi_min = 0.003) / I(xi_min = 0.01) for two a''' smoke states, printing only the
ratio (not I, not kappa).  Threshold 10%.  args: state_001.npz n_001 state_0003.npz n_0003."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.driver import kappa_of
HERE = os.path.dirname(os.path.abspath(__file__)); S_ = os.path.join(HERE, "states_a6")
A_ = sys.argv[1:] or [os.path.join(S_, "smoke_a3_coarse.npz"), "32", os.path.join(S_, "smoke_a3_ximin003.npz"), "37"]
I = []
for f, n, xmin in ((A_[0], int(A_[1]), 0.01), (A_[2], int(A_[3]), 0.003)):
    g = UniformLog(n, xmin, 30.0); g.below = "zero"; I.append(kappa_of(g, np.load(f)["r"])[1])
rho = I[1] / I[0]
print(f"rho_W = I(0.003) / I(0.01) = {rho:.4f} -> {'within 10%' if abs(rho - 1) <= 0.10 else 'NOT within 10%: W to paper'}")
