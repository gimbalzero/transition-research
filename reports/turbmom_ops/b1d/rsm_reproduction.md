# EB-RSM 1-D solver: reproduction of published numbers (expected values and pass line)

Committed before the reproduction runs. **Disclosure:** one trial solve was already seen when this was written
(Re_tau 392.2, 100 cells, while getting the solver to converge: C_f 6.40e-3, U_c+ 20.10). The published values and the
pass line below were not changed in response to any later run.

Published: Yin 2026 (arXiv:2612.09393, preprint), Table 1, "eps-EBRSM" (the Manceau 2015 reference model), a 1-D
finite-volume code with 400 cells per half channel, first cell y+ = 0.12, eps set in the first cell to 2 nu k1/y1^2.
C_f = 2 tau_w / (rho U_b^2).

| Re_tau | C_f x 1e3 | U_c+ |
|---|---|---|
| 178.1 | 7.98 | 18.41 |
| 392.2 | 6.34 | 20.20 |
| 587.2 | 5.70 | 21.19 |

The table's fourth point, Re_tau 1994.8, is **not solved**: it lies within 0.5% of the B1D channel row at Re_tau 2004.

**Pass line:** on grid-converged values, |C_f / published - 1| <= 1.0% and |U_c+ / published - 1| <= 0.5% at each of
the three points. A miss is reported as a gap; no constant or setting is changed to close it.
