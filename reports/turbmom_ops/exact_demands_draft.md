# Exact demands upheld by judges (1-D momentum)

**DRAFT, collected by Griselda on 2026-12-25; the collection itself is not judged and not complete.** Rows marked U* come from pages ruled unsound as a whole and need their own ruling before any use outside this repository. F1 and F2 were judged against older limits. C1 has no allowed wording yet. Several rows are findings on a class of rules, not demands on every rule.

Files: `reports/turbmom_ops/judge/`. SWL sound with limits; UWL upheld with limits; U* = page ruled unsound, this statement allowed or confirmed. nr = not rated. "…" marks a cut; E2, E6, E7 and E3 (rotation) quote the page, allowed by its judge. R = two-point or stress average.

## Energy and possible averages
| # | Judge's wording | Conditions | Binds | Ruling | Novelty | Check |
|---|---|---|---|---|---|---|
|E1|"The inequality for real correlations is exact" (correlation ≤ 1)|not for caps or a response function|two-time closures|exact_motion_form_1b, SWL|textbook|Is any normalised correlation above 1?|
|E2|E1: the nonlinear term "redistributes energy and helicity and creates neither"|as exact Navier-Stokes|exchange terms|v2_rival_and_renew, U*|nr|Sum exchange energy and helicity: zero?|
|E3|"NS alone does not make any closure exact when it maps instantaneous mean, stress, … to stress or its tendencies"|transient states only|claims of exactness|phase_import_notes, UWL|nr|Is exactness claimed? List it as assumed.|

## Carrying and frame
| # | Judge's wording | Conditions | Binds | Ruling | Novelty | Check |
|---|---|---|---|---|---|---|
|C1|Finding only: "Uniform carrying is violated (R1)" counted as decisive|constant density|memory forms|version2_rotation_and_shear, C unsound|nr|Does a uniform velocity change the exchange?|

## Rotation
| # | Judge's wording | Conditions | Binds | Ruling | Novelty | Check |
|---|---|---|---|---|---|---|
|R1|"A closed law in which rotation appears in no equation, coefficient or boundary condition keeps its non-rotating solution at every rotation rate. If that solution is unique, the law can't give the measured difference…" Also v2_ten_ideas (UWL): k-only, rotation-blind laws "can't respond to rotation".|steady rotation, unique solution; second: homogeneous shear|such laws|version2_one_equation 4a, U*|nr|Where does Ω enter?|
|R2|E3: "Two states with the same R can have different sources."|source of u_θu_z, pipe|stress-only pressure terms|v2_rival_and_renew, U*|nr|Does R alone fix your rotation source?|
|R3|E7: with B = 2Ω(S − 2Ω), stream-invariant motion depends on rotation "only through B, apart from a rescaling of u… Every closure must obey this"|no variation along the stream|all closures|same|known (page)|Compare two Ω/S at equal B.|

## Walls
W1-W5: plane parallel walls, constant density, uniform averages along them (version2_wall_first_page, SWL).

| # | Judge's wording | Conditions | Binds | Ruling | Novelty | Check |
|---|---|---|---|---|---|---|
|W1|"W1, W3, W4, W5, W6 — Follow": e.g. −⟨uv⟩ = ½⟨a c_z⟩y³ (a, c: wall du/dy, dw/dy); swirl legs go as y (u, w), y² (v)|no slip; y³ term leading order|near-wall behaviour|as above|nr|Expand at y = 0.|
|W2|"any closure with exact mean momentum and exact linear motion, whose exchange creates no energy … and keeps R a possible, solenoidal, no-slip average, has no lasting turbulence below Re_τ 9.96 (channel) or 4.55 (Couette)…"|as quoted|such closures|as above|N1 (wall branch)|Run below the limit: does it decay?|
|W3|"its steady or time-averaged states have U_b⁺ ≥ 1.539 − 2/Re_τ."|plane channel|W2's class|as above|N1 (weak)|Compare bulk velocity.|
|W4|"If, in addition, the exchange vanishes faster than R, laminar flow is stable to weak disturbances wherever it is linearly stable."|extra premise|W2's class|as above|nr|Scale R by ε: is exchange o(ε)?|
|W5|Swirls uniform along the stream can't live alone: "Exact only without rotation or streamwise curvature"; E6: "Rolls are fed by shorter eddies or not at all."|plane shear|exact exchange|wall (G5); rival (E6), U*|N0/N1 (G5; wall branch)|Do k_x = 0 motions self-sustain?|
|W6|"Shear that depends on y⁺ alone down to the wall, for every profile, violates the wall conditions at zero wall stress."|reaches y = 0|wall-unit laws|one_equation 4c, U*|nr|Set wall stress to zero.|
|W7|"Near Re_τ 181, a law … that uses only nearest-wall distance, viscosity, half-width and the shear-stress profile gives pipe and channel the same shear." (They differ.)|simulation-based|such laws|one_equation 4a, U*|nr|What tells pipe from channel?|
|W8|"a slow, uniform cross-flow shear feels the same depth as the mean shear…"|rough surface statistically even in all directions; unbounded uniform shear; unique mean state|rough-wall conditions|rough_symmetry_statement, SWL|nr|Are your two depths equal?|

## Pressure and shape
| # | Judge's wording | Conditions | Binds | Ruling | Novelty | Check |
|---|---|---|---|---|---|---|
|P1|"At constant density and without viscosity, two swirls make no vorticity where neither has any."|rate, not finite lag; with turning or mean flow, zero mean absolute vorticity|exchanges|version2_shapes_first_page, SWL|nr|Feed swirls with a vorticity-free patch.|
|P2|"A bounded memory, acting with its adjoint, that keeps every region vorticity-free regardless of the state is one number."|demand on the rate|state-blind memories|same|nr|Does your memory read the stirrers?|
|P3|"no constant g4 and g5 (g5 < 2) meet both exact onset and measured steady shear."|rapid term linear in stress; varying coefficients escape|such stress models|v2_third_direction, U*|nr|Test onset and steady shear with one set.|
|P4|"no plain-shear state within the range of seven sources gives an equilibrium with finite ε/(S k) at zero absolute vorticity."|homogeneous, linear in b, fixed constants, g3 = 0.8|that class, not full SSG|v2_class_limit, U*|range known|Solve equilibrium at 2Ω = S.|

## Free shear
Older committed bands; not re-checked.

| # | Judge's wording | Conditions | Binds | Ruling | Novelty | Check |
|---|---|---|---|---|---|---|
|F1|"1/4 < S_w/S_j < 1/2 and 1/4 < S_w/S_r < 1/2 strictly, for any constants." (spreading: wake, plane, round)|thin layer, similarity, small-deficit wake|class C: eddy viscosity or mixing length fixed in position and defect|D45, SWL twice|N2|Uses only y/y_half and local defect?|
|F2|"S_round > S_plane whenever both similarity solutions exist."|jets; stress T(f, −f′), increasing, no explicit position; D51 extends to outward non-increasing, with regularity premises|C_f, C_mono|D48, D51, SWL|N2 (D48)|Order the two jets.|
|F3|"Two DNS temporal wakes share Re_m … β differs by 1.75×. A rule whose only inputs are m, ν and the far-field mean profile cannot match both."|temporal wakes; data fact|such rules|phase_import_notes, UWL|nr|What input separates them?|

## Heat and density
From version2_heat_first_page and version2_density_demands (both U*).

| # | Judge's wording | Conditions | Binds | Novelty | Check |
|---|---|---|---|---|---|
|H1|"carrying conserves the integrals of rho\|u''\|² and rho h''², sound included."|full gas equations|compressible closures|nr|Does carrying keep both?|
|H2|"density follows from chi, <rho v h> = G<v>, and non-conducting particles move without divergence." And "q_w = tau_w times the plain bulk velocity, exactly."|uniform steady pressure; second: steady, uniform force per volume, equal walls|compressible closures|nr|Is <v> forced to zero? Is q_w/τ_w the bulk velocity?|
|H3|"No rho^n u with the true density has both a square energy and a linear divergence condition."|true density|variable choices|nr|Which of the two do you give up?|

## Often repeated, NOT allowed
- That total stress, wall units or separate curvature and rotation terms are exactly forbidden.
- That common rules alone give W4; that uniform-shear growth is necessary or sufficient for wall turbulence.
- That memory on the receiving side breaks the wall behaviour (only memory on the force does).
- That an even rough wall acts as a smooth wall moved down.
- That κ is unfixed class-wide (D84: unsound).
- That wake spreading is equal plane and round for every metric-free law.
- That the constant-density exchange takes over unchanged with density.

## Gaps (not a full sweep)
- No ruling read says an exact demand rules out a named published model.
- R1 could exclude uncorrected laws; its rulings name none. "Equal-rate isotropic return is excluded" (v2_requirements_audit) holds for one simulation only.
- F1 and F2 exclude classes; D51 may not claim Prandtl 1942, Görtler, Reichardt or Schlichting.
- P4 does not reach full SSG, and "no refit can repair the pipe" may not be claimed.
- W2-W3: no published model is shown to fail them.

