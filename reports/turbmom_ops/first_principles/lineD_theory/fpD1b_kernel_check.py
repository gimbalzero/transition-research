"""fpD1b: after-the-verdict check for LOOPD1 (not part of the frozen criterion). The d = 3 kernel printed in Gotoh &
Kaneda (2023, Atmosphere 14, 1053, eqs. 37-40), J_3(x) = (8/15) x F(1, -3/2; 7/2; x^2) for x <= 1, J_3(1/x) = J_3(x),
with mu = int dp k p J_3(p/k) int G E ds', against the reduced kernel of LOOPD1, which in the same variables is
(c/4) x A(x), A(x) = int (1 - mu^2)^2/(1 + x^2 - 2 x mu) dmu. Prints the implied c. Line D, 2026-12-13."""
import numpy as np
from scipy.special import hyp2f1

mu, w = np.polynomial.legendre.leggauss(2000)
for x in (0.01, 0.2, 0.5, 0.8, 0.95, 1.25, 3.0):
    A = np.sum(w * (1 - mu**2)**2 / (1 + x**2 - 2 * x * mu))
    xx = x if x <= 1 else 1 / x
    J3 = 8 / 15 * xx * hyp2f1(1, -1.5, 3.5, xx**2)
    print(f"x = {x:5.2f}: J_3 = {J3:.8f}, x A/4 = {x*A/4:.8f}, implied c = {J3/(x*A/4):.8f}")
