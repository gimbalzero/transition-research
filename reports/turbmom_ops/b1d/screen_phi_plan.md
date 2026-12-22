# Screen S-PHI: does the published pressure-strain model hold on simulated stresses?

Written 2026-12-22 before any number was computed. Screen-grade, paper and data only: no solver. It follows screen S-RSM
([report](screen_rsm.md)), whose verdict was "in between, failing term not named", so that model is not adopted.

**Question.** Put the simulation's own stresses and mean velocity into the modelled part of each stress equation. Does it balance
the exact part? If it does, the closure for pressure-strain and dissipation tensor is sound and the misses come from the
scale (ε) equation or turbulent diffusion. If not, that term is named.

**Quantities.** N_ij = minus the exact production, curvature turning included. M_ij = φ*_ij − ε_ij of
[rsm_equations.md](rsm_equations.md) section 2, published constants, α from its own equation with the simulated k and ε.
Turbulent diffusion is left out and ε is set to the local production P in every flow, the plane channel included, so that the same
error enters the reference.
- Shear: Q = M_rt / N_rt, divided by Q of the plane channel at the same d/δ.
- Wall-normal: D = (M_rr − N_rr)/ε, minus D of the plane channel at the same d/δ.
- Median over d/δ = 0.2 to 0.6, δ the distance from the wall to the zero of the total stress (Couette: half gap).

**Flows.** Plane channel Re_τ 950 (reference; 2000 as the control for Reynolds number; both also with their true ε); curved channel
Re_b 40000, r_c/H 40.5, 20, 10, 6, 3, each wall; plane Couette Re_τ 986. None is a benchmark row except that the Couette
profile's friction is one; only its interior stresses are used here. Count in the register: 3.

**Lines, fixed now.** Judged at r_c/H 40.5 and 20, both walls, and Couette.
- Shear closure *holds* where Q ratio is 0.90-1.10; *fails* outside 0.80-1.20; between: open.
- Wall-normal closure *holds* where |D difference| ≤ 0.07; *fails* above 0.14; between: open.
- If the 2000 control differs from the 950 reference by more than half of the "holds" width, the test cannot decide.
- **Named** if one closure fails on at least two of the five judged places. **Cleared** if both hold on all five. Otherwise
  the pressure-strain is neither named nor cleared, and transported stresses wait for a new idea.

**Expected.** Shear holds on the convex side and Couette; on the concave side it fails low, because the large rolls carry shear stress
that a local closure does not see. Wall-normal: open.
