"""W gate (DERIV 9.9 F3): rho_W = I(xi_min = 0.003) / I(xi_min = 0.01) for two a''' smoke states, printing only the
ratio (not I, not kappa).  Threshold 10%.  args: state_001.npz n_001 state_0003.npz n_0003."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.driver import kappa_of
I = []
for f, n, xmin in ((sys.argv[1], int(sys.argv[2]), 0.01), (sys.argv[3], int(sys.argv[4]), 0.003)):
    g = UniformLog(n, xmin, 30.0); g.below = "zero"; I.append(kappa_of(g, np.load(f)["r"])[1])
rho = I[1] / I[0]
print(f"rho_W = I(0.003) / I(0.01) = {rho:.4f} -> {'within 10%' if abs(rho - 1) <= 0.10 else 'NOT within 10%: W to paper'}")
