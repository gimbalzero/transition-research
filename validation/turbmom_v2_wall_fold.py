"""Exploration, screen-grade, made after seeing the data: is the low-speed fall of the near-wall mixing length a plain fold (square-root edge)?
Inputs: the falls over y+ 5 to 15 against channel Re_tau 5200 already printed on reports/turbmom_ops/ideas/v2_low_re_damping.md, section 8. No model is solved.
Form: -ln(l/l_high) = C (1 - sqrt(1 - Rc/Re_tau)); each neighbouring pair fixes C and Rc. One fold needs one Rc per geometry, below every speed at which
the flow is known to be turbulent. Page: reports/turbmom_ops/pieces/wall/page.md, section 12."""
import numpy as np
from scipy.optimize import brentq
for name, R, fall in (("channel", [109.4, 150.], [.28, .18]), ("pipe", [181., 361., 550., 1000.], [.22, .091, .058, .030])):
    a = -np.log(1 - np.array(fall))
    for i in range(len(R) - 1):
        n = np.log(a[i] / a[i + 1]) / np.log(R[i + 1] / R[i])
        g = lambda q: (1 - np.sqrt(1 - q / R[i])) / (1 - np.sqrt(1 - q / R[i + 1])) - a[i] / a[i + 1]
        rc = brentq(g, 1e-3, R[i] * (1 - 1e-12))
        print(f"{name}: Re_tau {R[i]:.0f} to {R[i+1]:.0f}: falls as Re_tau^-{n:.2f}; a plain fold would then end turbulence at Re_tau {rc:.0f}")
