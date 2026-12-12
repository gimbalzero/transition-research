# HUNT: is the hump separated-layer mixing length bounded by kappa d? (2026-12-12, main e755ec7)

Verbatim discriminator report. Scratch scripts copied to reports/turbmom_ops/discriminator/scripts/hunt_hump_*.py (not validation scripts; screen-grade).

DISCRIMINATOR REPORT  mode=HUNT  commit=e755ec7

ASSUMPTION: in the hump's separated shear layer, l = sqrt(−u′v′)/|∂U/∂y| ≤ κd, where κ = 0.41 and d is the distance to the hump surface. The surface is the j=1 line of data/tmr_hump/hump2newtop_noplenumZ409x109.p2dfmt.gz (d = minimum distance to that polyline, the same construction as validation/turbmom_d43_recovery_layer.py:446-455). The PIV data are data/hump_greenblatt2006/profiles_piv.csv. The extract has no x/c 0.7 station; the stations are 0.65, 0.66, 0.8, 0.9, 1.0, 1.1, 1.2 and 1.3. Below, R = l/(κd).

ESTABLISHED (data-only):
- At the stress peak the bound holds with a wide margin. For x/c 0.8, 0.9, 1.0 and 1.1, R_pk is 0.16, 0.25, 0.53 and 0.71. The three gradient estimators (E1 3-point, E2 5-point, E2 9-point) agree within 3%. This matches the committed D43 values (validation/turbmom_d43_recovery_layer.log:284-289: 0.148, 0.253, 0.541, 0.736). In the worst case (x/c 1.1) the stress would have to be 1.98 times its measured value to reach R = 1; the PIV uncertainty is 20% on stress, about 10% on l. At 0.8-0.9 the factor needed is 16-39.
- Rotating the stress into the surface frame (slope −17.8° at 0.8) lowers R further (0.11 at 0.8). It never raises R.

ANOMALIES (ranked by size against an uncertainty of about 12% on l: 10% from the stress, plus up to 10% spread between gradient estimators at these points):
1. Lower flank of the layer at x/c 1.0-1.1. R rises above 1 for d < 0.035-0.040 c, which is still inside the half-peak band (−u′v′ at 66-89% of peak where R crosses 1; U 0.03-0.26, so not backflow; ∂U/∂y 7-8, not near zero). Band maximum R is 1.41 at x/c 1.0 and 1.79 at 1.1; 14% and 28% of the band points have R > 1. The excess is 3-6 times the uncertainty. This is not specific to the hump. On the step (Driver-Seegmiller, α=0, R = l/(κy)), the band maximum is 1.7-2.9 at x/H 4-6.5, with 17-43% of points above 1. Possible physics: stress carried down from the layer by turbulent transport or large eddies, i.e. gradient diffusion failing locally, rather than a too-short length.
2. Peak after reattachment, x/c 1.2-1.3: R_pk is 1.27-1.37 at 1.2 and 1.26-1.42 at 1.3 (across estimators), 2-3.5 times the uncertainty. The step at the same bubble phase (x/H 7-8) gives 1.05-1.17. This is #45 territory and was already found in D43 H-a.
3. Measured length against SA, not against the assumption. At the peak, l_exp/l_SA is 1.24, 1.31, 1.52 and 1.60 at x/c 0.8-1.1. SA's own R is only 0.13-0.37 at the peak, and its band maximum is at most 0.92 inside the bubble. So SA's stress deficit is not caused by a κd cap being active. The data/SA ratio of R stays at about 1.4 when stations are matched by bubble phase (data x/c 1.0 at phase 0.75 against SA x/c 1.1 at 0.72; SA reattaches at 1.267).
4. The seed's "doubling" at x/c 0.65 to 0.66 is a reading hazard, not physics. The 5.36e-3 value is the lowest PIV point at 0.66 (U = 0.39); the README says the PIV is unreliable near the wall there. The highest point above the wall gives 3.90e-3, a factor of 1.50, not 2. The tunnel-frame −u′v′ there is mostly (uu−vv) projected by the rotation: in the surface frame the 0.65 peak falls from 2.60e-3 to 0.30e-3, and at 0.66 it changes sign. A frame-invariant change between the two stations is not established.

RIVALS FOR 1-2 (hypotheses):
- PIV resolution: points 1 mm apart, with the layer spanning 25-29 points; this matters only at 0.65-0.66 and within two spacings of the lowest point.
- 3-D or side-wall effects (end plates 1.4c apart): not testable with committed data.
- Slot lip: the scout's "near x/c 0.65" is unverified; the repository confirms no slot location.
- Gradient computation: ruled out at the size seen (estimator spread ≤ 10%).
- Mean-field mismatch: does not apply, because R is computed from the data's own gradient.
- Non-local transport, i.e. gradient diffusion failing below the peak: shared with the step.

CLASS STATEMENT "every wall-bounded length fails the hump a priori":
- Refuted at the separated-layer stress peak (x/c 0.8-1.1): the data sit 29-84% below κd, against roughly 10% uncertainty on l. Neither the hump-versus-step contrast nor the 1.7-2.0 SA deficit can be blamed on a κd bound.
- Holds pointwise in the lower flank (x/c 1.0-1.1) and after reattachment, by 3-6 times the uncertainty. The step behaves the same way, so this is a statement about local gradient diffusion near the wall in separated flow generally, not about the hump.

RESIDUAL AMBIGUITY:
- Whether anomaly 1 is a length too short or stress imported by transport. This needs the full 2-D PIV field (Giveout_Case3_2DPIVnew, 0.63 < x/c < 1.39, posted on the CFDVAL2004 page and not committed), which gives ∂V/∂x, ∂U/∂x, the full strain and an x/c 0.7 station, or triple moments, which the hump extract lacks and the step data carry.
- Periodic hill: nothing to check; no profile data are committed (data/periodic_hill_breuer2009/README.md says so).
- 3-D effects: needs spanwise data.

SEEN (computed with scripts in /tmp/claude-0/s/755704392552/scratchpad/hunt_hump/):
- hump_lkd.py: all R values above, the band statistics and the surface-frame values. Per-station tables are in /tmp/claude-0/s/755704392552/scratchpad/hunt_hump/prof_*.txt.
- extra.py: the lowest PIV points at 0.65 and 0.66, the surface-frame stresses, and where R crosses 1 relative to the U_min height.
- step_sa.py (run with PYTHONPATH=src): the step band R values and SA's l and R at x/c 0.8-1.3.
- Read: validation/turbmom_d42_step_ownership.log lines 25-48 and validation/turbmom_d43_recovery_layer.log lines 229-290.

NOT CHECKED:
- Ledger item "L8": no "L8" string found in reports/turbmom_ops/discriminator/assumptions.md; rows #40, #45 and #46 were read.
- R61's full length (the D·min(th^p, ω) factor). Only its κd upper bound was tested.
- The stereo-PIV set and SA on the step.
- No solver was run.
