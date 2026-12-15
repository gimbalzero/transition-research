"""Assumption test of W (the table window, DERIV_LRA_T 9.6 ledger), after ximin003 gave kappa 1.93 against 1.47 for the
coarse pass.  A diagnostic, not evidence for any law.  For each frozen a'' state, the stress integrand of I_window per
unit s = ln xi: -2 (2 pi / Nt) sum_theta Re r_uv(theta; xi, xi) (its integral over s is I_window, as fp63), its share
below given xi, and the same for the energy.  A window-independent log layer needs the integrand to vanish toward
xi_min; a flat or rising integrand there means the stress is set by the outer cut-off."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog

HERE = os.path.dirname(os.path.abspath(__file__))
for tag, n, xmin, xmax in (("coarse", 32, 0.01, 30.0), ("ximin003", 37, 0.003, 30.0)):
    r = np.load(os.path.join(HERE, "states_a6", tag + ".npz"))["r"]; g = UniformLog(n, xmin, xmax); g.below = "zero"
    c = 2 * np.pi / r.shape[0]                       # as driver.kappa_of (angles over [0, pi), conjugate half included)
    uv = -c * sum(np.real(np.diag(R[0:n, n:2 * n])) for R in r)                       # per unit s (dxi/xi = ds)
    ek = 0.5 * c * sum(np.real(np.diag(R)).reshape(3, n).sum(0) for R in r)
    Iw = np.sum(g.w * uv / g.xi)                                                    # g.w is the xi weight (driver.kappa_of)
    cum = np.cumsum(g.w * uv / g.xi) / Iw
    print(f"{tag}: I_window {Iw:.4f}")
    for x in (0.003, 0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30):
        if xmin <= x <= xmax:
            print(f"   xi {x:6.3f}: uv integrand per ln xi {np.interp(np.log(x), g.s, uv):.4f}  energy per ln xi "
                  f"{np.interp(np.log(x), g.s, ek):.3f}  share of I below {np.interp(np.log(x), g.s, cum):.3f}")
