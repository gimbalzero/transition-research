## D49 (2026-12-12). What does the linear operator of the measured mean flow supply as a scale, and what can it not supply? Status: OPEN (draft 1, line `stability`, branch `line/stability`; judge DERIVATION pending). A class statement about operators of the mean (scale source 4 of D47 item 5); no rule is proposed.

**1. Question and literature.** D47 lists "an operator of the mean with its own scale" as one way a wall-distance-free
rule could get a determinate log layer. This entry asks what the linear operator of the measured mean flow actually
supplies, and where it stops. Literature, read in the parts cited: Malkus (1956) and Reynolds & Tiederman (1967)
(measured channel profiles far from marginal under the molecular operator); Butler & Farrell (1993) and del Álamo &
Jiménez (2006) (optimal streaks with spacing proportional to y, the latter with a Cess eddy viscosity in the operator,
which carries the wall distance); Pujals et al. (2009); Hwang & Cossu (2010); Markeviciute & Kerswell (2024, arXiv
2206.09681v3, read in full: a transient-growth threshold diagnostic with DNS inputs, channel only); Zare, Jovanović &
Georgiou (2017, JFM 812, 636-680, §§1-4 read): with white-in-time forcing and the molecular operator about the
turbulent channel mean, the DNS velocity covariance cannot be reproduced (§2.3, §4.1). Prior-art reports:
`prior_art_reports/stability.md`, `stability_transient_growth_and_lessen.md`, `forced_linear_response_I10.md`.

**2. Governing equations.** Incompressible Navier-Stokes linearised about a parallel mean U(y) (channel: walls at
y = 0, 2h; self-similar free shear: the thin-layer similarity profiles). Disturbances ~ exp(i(αx + βz − ωt)). The
operator on the disturbance carries either the molecular viscosity only (channel, part B) or no viscosity
(free shear, part C). No eddy viscosity enters the operator anywhere in this entry.

**3. Exact consequences** (check script parts 1 and 2).
- E1 (scale invariance in a log layer). For α = 0 and no viscosity, about U′ = u_τ/(κy) on y > 0, the streak
  equations u_t = −U′v, v_t = −p_y, w_t = −p_z, v_y + w_z = 0 are invariant under (y, z, t) → λ(y, z, t), and κ enters
  only as t → κt (sympy). Hence: if the optimal response over a horizon T has height y_c and size s (envelope width
  or spanwise wavelength), then over λT it has λy_c and λs. The ratios s/y_c and T u_τ/(κ y_c) are pure numbers of
  the log profile: free of wall distance, of κ and of the horizon. The operator supplies a length ∝ y in the log
  layer, with no constant.
- E2 (similarity relations). For a uniform eddy viscosity the self-similar thin-layer solutions give S R_T = k with
  R_T = U_s y_½/ν_t: k = 4 artanh²(1/√2) = 3.1073 (plane jet), 8(√2 − 1) = 3.3137 (round jet), 2 ln 2 = 1.3863
  (plane wake) (sympy). Used only to convert the sketch-lane criteria of part C to spreading rates.
- E3 (not exact; stated to avoid a false claim). A dissipative operator need not lower modal growth (viscosity
  destabilises wall flows), so no bound from the inviscid growth to the viscous growth is claimed.

**4. Closure assumptions** (diagnostic assumptions; nothing closes the mean equations here).
| | Statement | Why | Where it should fail |
|---|---|---|---|
| B1 | The disturbance dynamics are linear about the time-mean profile | standard in transient-growth and resolvent work | where the streaks' own amplitude matters (Markeviciute & Kerswell 2024 use a secondary step) |
| B2 | Molecular viscosity only on the disturbance (part B); inviscid (part C) | any ν_t in the operator carries its own length (Cess: the wall distance), which would make B circular | an operator with a flow-derived ν_t is not covered |
| B3 | Streamwise-uniform streaks (α = 0) give the optimum's size and height | they dominate optimal energy growth in channels (Butler & Farrell 1993) | oblique optima are not tested |
| B4 | "Size" = the half-power width w of the optimal response's energy envelope, or its spanwise wavelength λ_z; "height" = the envelope's peak | definitions, fixed before the sketches S5/S6 were run | other definitions (centroid, rms width) not tested |
| B5 | Mixing length l_m = √(−uv)/|dU/dy| from the same DNS file | definition fixed beforehand | near the centre l_m is a ratio of two small numbers |
| C1 | The self-similar far-field profiles (sech², Schlichting n = 1) represent the jets' mean flows | thin-layer similarity solutions with uniform ν_t | measured profiles differ in the tails |
| C2 | Spreading criteria of the forms S1-S4 (`lines/stability/STATE.md`) are the class examined | sketch-lane record | other functionals of the operator |
Nothing is calibrated in the statements below.

**5. Derived results** (check script parts 3 and 4; committed channel DNS of Hoyas & Jiménez 2008 at Re_τ 550 and
2000; numbers from `validation/turbmom_d49_operator_scale.log`).
- R1 (the log scale is supplied). On the measured channel mean, with molecular viscosity only and no wall distance,
  the optimal streak's height y_c advances with the horizon T, and its size grows with it. On the advancing branch
  in the log window (y+ ≥ 60, y/h ≤ 0.15): w/y_c averages 1.44 (Re_τ 550) and 1.31 (2000), and λ_z/y_c lies in
  4.2-5.8 (both Re_τ, both resolutions) over y+ ≥ 60, y/h ≤ 0.5. So the operator supplies a length ∝ y with no wall distance (D47 source 4 exists).
  E1 explains the size ratio only in part: the horizon at which the optimum reaches y_c is not self-similar on data
  (T/t_s, t_s = 1/U′(y_c), rises from 22 to 102 across the Re_τ 2000 log window), so molecular viscosity, not the
  inviscid scaling alone, selects which optimum lives at which height.
- R2 (the outer cap is not supplied). Toward the centre the optimum keeps growing in proportion to its height (λ_z/y_c
  stays in 4.2-5.8 (both Re_τ, both resolutions) up to y/h 0.5), or nearly so (w/y_c 1.31-1.44 in the log window, 1.06-1.07 in the core), while the
  measured mixing length saturates: l_m/w is 0.296-0.310 in the log window at Re_τ 2000 (0.26-0.27 at 550, whose log window is short) and
  0.226-0.234 in the core (y/h 0.35-0.55) at both Re_τ. Ratio log/core 1.31-1.36 at Re_τ 2000, 1.11-1.17 at 550 (two
  resolutions each). So no single constant turns either size
  into the mixing length of both regions; a constant fitted in the log layer misses the core by about 30%, and one
  that splits the difference gives κ ≈ 0.33 (outside L1).
- R3 (stresses under unfitted forcing): not re-derived. Zare, Jovanović & Georgiou (2017), §2.3 and §4.1: with
  white-in-time forcing and the molecular operator about the turbulent channel mean, the DNS velocity covariance is
  not reachable (A X_dns + X_dns A* has eigenvalues of both signs); every model there that matches the one-point
  stresses takes them as constraints (fails R9). Cited, not checked here.
- R4 (round/plane ordering, free shear). Inviscid spatial amplification of the self-similar profiles: J (plane jet,
  sinuous) = 0.847, J (round jet, n = 1) = 0.111, peak spatial rate per half-width round/plane 0.27 (converged to
  4 digits between 20 and 40 points per e-fold). Any criterion S = J/(pN) with one N gives S_round/S_plane = 0.072,
  against 0.78-1.02 from the public bands. Sketches S1, S3, S4 (screen-grade, not used as evidence here) found the
  same ordering under a uniform ν_t on the wave, a finite-horizon gain at all but the shortest horizon, and a
  two-point operator.

**Statement (what is shown, within B1-B5 and C1-C2).** The linear operator of the measured mean flow, without an
eddy viscosity, supplies the log-layer length (∝ y, no wall distance, no constant), but not the outer cap of the
mixing length; and its inviscid modal amplification ranks the self-similar round jet an order of magnitude below the
plane jet. A wall-distance-free rule that takes its length from this operator must take its outer cap, and its
free-shear ordering, from somewhere else.

**6. Prediction (blind for the operator quantities).** On the committed channel profiles at Re_τ 950 (Hoyas &
Jiménez) and 4200 (Lozano-Durán & Jiménez 2014), with the script's settings (N chosen so that the first point is
below y+ 0.5 and two resolutions agree within 2% on the core value; α = 0; horizons to 100 h/u_τ; the advancing
branch only):
- P1. λ_z/y_c ∈ [4.0, 6.2] for every advancing optimum with y_c+ ≥ 60 and y_c/h ≤ 0.5, at both Re_τ.
- P2. The log/core ratio of l_m/w (log window y+ ≥ 60, y/h ≤ 0.15; core y/h 0.35-0.55) is ≥ 1.10 at Re_τ 950 and
  ≥ 1.20 at Re_τ 4200 (it rose from 1.11-1.17 at 550 to 1.31-1.36 at 2000 as the log window lengthened).
Uncertainties, kept apart: prediction uncertainty: P1's band is the spread seen at 550 and 2000 widened by the
β-grid quantisation (about ±10%); P2's bounds sit below the values at the neighbouring Re_τ by about the log-window
resolution change (4.5% at Re_τ 2000, 3.5% at 550). Measurement spread: DNS statistics of −uv and dU/dy near the
centre (B5), not quantified here. Numerical error: the two-resolution change of the script, reported in its log.
**Falsifier:** P1 or P2 failing at either Re_τ beyond those errors; P2 failing would mean the operator does supply
an outer cap at high Re_τ, and the statement's second half would be wrong.

**7. SEEN.** Channel Re_τ 550 and 2000 operator maps (sketches S5, S6, `line/stability`); Couette Re_τ 1033 and
1975 operator maps (S7). Measured mixing-length and outer-length quantities on Re_τ 950 and 4200 already in the
repository and read by this author or available to them: D5, D7 (outer length and −uv/k across channels),
D27-D28, D33-D37 (outer caps), D41, `validation/turbmom_highre_wall_targets.log` and the logs of those entries. No
optimal-disturbance quantity on Re_τ 950 or 4200 exists in the repository (grep of `validation/`, `data/*/README*`
and this log, 2026-12-12). Hence P2, which combines the measured l_m (seen in the sense above) with the operator's w
(not seen), is blind only in w.

**8. Unresolved.** (a) Oblique optima (B3). (b) Operators with a flow-derived eddy viscosity that carries no wall
distance (outside B2). (c) The pipe and the boundary layer (different geometry; not computed). (d) Whether R2
persists at Re_τ ≫ 4200, where the log window is long. (e) A statement for free shear in the same frame as R1-R2
(the optimal size of a jet's streaks against its mixing length) is not attempted.

**9. Check script.** `validation/turbmom_d49_operator_scale.py`, `.log`; module `src/turbmom/meanop.py` (new,
diagnostic only; no default changed). Parts: 1 (sympy, E1), 2 (sympy, E2), 3 (Rayleigh continuation, R4, two
densities), 4 (channel optimal maps at Re_τ 550: N 120, 160; 2000: N 200, 260; R1, R2). No benchmark row is solved.

**10. After the test.** (empty)
