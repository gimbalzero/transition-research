# First-principles walk: what is machine-checked (owner sandbox, 2026-12-13)

Status: exploration with the owner, outside the lines. Nothing here is a law, a result or scoreboard evidence. The
numbers from the linear model are screen-grade. The checks confirm known mathematics; none is new physics.

Run each script with the pinned interpreter; each exits non-zero on any FAIL and has its `.log` beside it.

| Step of the derivation | Check | Script | Outcome |
|---|---|---|---|
| 1. Averaging the Navier-Stokes equations leaves exactly one extra term, the divergence of `<u'u'>` | A0-A4 (symbolic, one Fourier mode with free shapes) | `fp1_exact_identities.py` | exact |
| 2. The nonlinear term and the pressure move fluctuation energy but create none | B0-B2 (symbolic, divergence-free field from a vector potential) | `fp1` | exact |
| 3. The pressure obeys a Poisson equation with a part linear in the mean shear (non-local) | C1 (symbolic) | `fp1` | exact |
| 4. In parallel shear the mean gradient feeds only `uu`; `vv` and `ww` get nothing directly | D1-D3 (symbolic) | `fp1` | exact |
| 5. A linear system driven by white noise closes at second moments: `dR/dt = L R + R L^T + B B^T` | E1 (symbolic); M (4000-member ensemble against the moment equation, energy ratio 0.995) | `fp1`, `fp2` | exact; ensemble within sampling error |
| 6. The same on the real linearised operator (Orr-Sommerfeld and Squire) | V (Orszag's eigenvalue to 8 digits); L (Lyapunov residual 1e-10, covariance positive) | `fp2_linear_operator.py` | pass |
| 7. In that linear system the energy budget is production - dissipation + input = 0; mean advection and pressure do no net work | B (resolution study, residual 8e-6 of the input at N = 128, falling with N) | `fp2` | pass to the stated tolerance; convergence is algebraic, not machine precision |
| 8. The exact mean-momentum and energy statements hold in real turbulence | total stress and `k`-budget integrals, channel Re_tau 1000 and 5200, Couette 500 (two boxes); worst residual 0.23%, dissipation/production 0.9993-0.9997 | `fp3_dns_exact.py` | pass (tolerance 2%) |
| 9. Structureless (white) forcing with molecular viscosity is the wrong guess for the nonlinear term | S: at `kx = 0` the energy of `u` grows as `Re^3`, of `v`, `w` as `Re` (exact two-term form to 1e-11); `uu/(vv+ww)` reaches 8521 (Couette) at Re 2000 | `fp2` | pass; reproduces Bamieh & Dahleh (2001) |

## What this establishes

- The chain is: exact equations -> one unknown one-point term -> its two-point parent `R(x, x')` obeys
  `L R + R L^H = -N`, where `L` is known from the mean flow and `N` is the two-point statistic of the nonlinear term.
  Everything in `L` is verified here. All of the missing information is in `N`.
- `N` is constrained exactly by: no net energy (step 2), `R` positive (step 6), and the mean being the one `R` itself
  sustains (step 8). These constraints do not determine `N`.
- The simplest `N` (white, with only molecular damping) fails by orders of magnitude and in a known way (step 9).

## What is not checked

- No check uses the measured `N`. The committed DNS sets hold one-point statistics only; `N` needs two-point or
  spectral data, which we do not have.
- Component budgets (`uu`, `vv`, `ww` separately) are not committed for the channel, so step 4 is checked on paper
  only, not against data.
- Step 7's first attempt failed: with white forcing the input per mode is unbounded and the budget cannot converge,
  and the wall condition `dv/dy = 0` is enforced only inside the fourth-derivative matrix, so convergence is
  algebraic. The check was rewritten as a resolution study with smooth, wall-vanishing forcing; the looser form of
  the claim is what is recorded.
- Step 9's first attempt (a single power-law fit) failed for Poiseuille flow (exponent 2.97): the energy of `u` is
  `f Re + g Re^3`, not a pure cube. The check now tests that exact two-term form.

## Sources

Orszag (1971) J. Fluid Mech. 50, 689 (eigenvalue). Bamieh & Dahleh (2001) Phys. Fluids 13, 3258 (energy scaling).
Trefethen (2000) Spectral Methods in MATLAB (collocation matrices). Farrell & Ioannou (1993) Phys. Fluids A 5, 2600
(stochastic forcing of the linearised equations). Lee & Moser (2015, 2018) DNS as cited in the data directories.

## Loop conjecture, three-rate version: FAIL (2026-12-13)

Frozen in `LOOP_FREEZE.md` (c48eaea) before computing; numbers in `fp4_loop_numbers.py/.log` (the script exits
non-zero by design because the frozen criterion fails).

- Computed: `c = 0.2697` at `a* = 0.59` (fundamental mode), `g = 0.3235`, `sigma/S = 1.222`.
- Predicted `-uv/uu = 1.22`, `vv/uu = 1.89`. Measured in the log layer of the channel at Re_tau 5200: 0.183 and 0.250.
  Errors +568% and +655% against a 25% criterion.
- `kappa b = 5.0` (not scored).

Assumption that broke (diagnosis made after the numbers, so it is a reading, not a test): the structure, not only
the values. Matching both measured ratios inside the three equations would need `g = 1.18` and `alpha = 1.62`; a
fraction above 1 is impossible. The model lets the streak lose energy only by hand-over and lets the stress decay
only at `sigma + gamma`; no choice of its rates reproduces a flow in which `uu` is four times `vv`.

This does not test the two-point form `L R + R L^H = -N`, the even-split claim for the slow pressure term, or any
version with direct dissipation of the streak.

## Hand-over as N with the exact operator, wall-free: FAIL by a narrow margin (2026-12-13)

Frozen in `LOOP2_FREEZE.md` (4165b57) before computing; numbers in `fp5_handover_shear.py/.log` (exits non-zero by
design). No fitted number: the one rate is chosen by maximum growth, `s* = 0.32`, growth rate 0.228.

| Ratio | Predicted | Rogers & Moin median [range], St >= 8 | Error | Channel 5200 log layer (not scored) |
|---|---|---|---|---|
| uu/q2 | 0.520 | 0.552 [0.495, 0.675] | -6% | 0.604 |
| vv/q2 | 0.156 | 0.160 [0.105, 0.210] | -3% | 0.151 |
| ww/q2 | 0.324 | 0.280 [0.220, 0.307] | +16% | 0.245 |
| -uv/q2 | 0.114 | 0.156 [0.146, 0.167] | -27% | 0.111 |

Criterion: all four within 25%. `-uv/q2` misses, so the verdict is FAIL. Self-checks (Crow's 2/15 limits) and
refinement pass. The diagnostic table shows no value of `s` brings the worst error below 27%: the stress is too low
at every rate, so it is H1 (the form of the hand-over) that is short, not only H2 (the selection of the rate).

Readings, made after the numbers and therefore not tests: the model is inviscid while the DNS is at low Reynolds
number; the predicted `ww` is above the measured range and the predicted stress below it; the match of `-uv/q2` to
the channel value (0.114 against 0.111) was not a frozen prediction and counts for nothing.

## Hand-over with the pressure-derived rate `kx^2/k^2`, wall-free: FAIL (2026-12-13)

Frozen in `LOOP3_FREEZE.md` (8b2ec02) before computing; numbers in `fp6_handover_kx.py/.log` (exits non-zero by design).

- The growth rate rises with `s` over the whole grid, so there is no interior maximum: FAIL by the frozen rule.
- The weakness stated in advance is what happened. Modes with `kx = 0` are never replaced and pile up as streaks:
  for `s` between 0.1 and 10 the model gives `uu/q2` 0.84 to 0.93 against a measured 0.55, and `vv/q2` below 0.08
  against 0.16. The worst error never falls below 48%, against 27% for the uniform rate of LOOP2.
- The rows with `s` of 8 and above are not converged (at `s` = 20 the growth rate is 0.474 on the base grid and
  0.287 on the refined one) and must not be read as numbers.

Assumption that broke: H1' as written. Making the replacement vanish at `kx = 0` removes the only thing that limits
the streaks. The three exact statements are still true; what they do not say is that streaks are immortal. A streak
is destroyed by motions that vary along the stream growing on it, which is a term second order in the streak and is
not in a rate that depends on the mode's own direction alone.

Standing after three frozen tests: the uniform random replacement (LOOP2) is the best of the three and misses only
the shear stress (27% low); both attempts to improve it by reasoning from the pressure equation made it worse.

## Uniform hand-over with viscosity, wall-free: PASS of the frozen criterion, with limits (2026-12-13)

Frozen in `LOOP5_FREEZE.md` (33b8831) before computing; numbers in `fp8_handover_viscous.py/.log`.

| Ratio | Predicted | Rogers & Moin median [range], St >= 8 | Error |
|---|---|---|---|
| uu/q2 | 0.533 | 0.552 [0.495, 0.675] | -4% |
| vv/q2 | 0.162 | 0.160 [0.105, 0.210] | +1% |
| ww/q2 | 0.305 | 0.280 [0.220, 0.307] | +9% |
| -uv/q2 | 0.122 | 0.156 [0.146, 0.167] | -22% |

`d* = 0.0293` (set by the measured dissipation, 0.0886), `s* = 0.32` (interior, by maximum growth). Net growth
rate 0.156 against a measured 0.142 (not scored). Energy balance closes to 1e-5; refinement changes the ratios by 3e-5.

Limits, all of which matter:
- The shear stress is 22% low and below the measured range; the criterion was 25%. This is a pass near the edge.
- The test was not blind to LOOP2: viscosity was added because LOOP2's miss was seen first.
- One measured number (the dissipation) goes in. One flow, one low Reynolds number, no wall.
- The first run crashed in the solver at `d` = 0.1 (no growing state at some `s`); the solver was changed to skip
  such cases and the bracket for `d` is found on the printed grid. The model and criterion were not changed, but
  the diagnostic rows up to `d` = 0.03 had been seen before the rerun.
- H3 (all energy born at one wavenumber) is crude; no spectrum is predicted.
- Prior art not checked. The form (rapid distortion plus an isotropising term) is close to known models; only the
  maximum-growth rule for the rate may be new.

What it supports: the form "exact linear operator plus energy-conserving uniform scrambling, rate chosen by maximum
growth" is worth carrying to a second wall-free flow at a different Reynolds number and then to the wall. It is not
a result and not evidence for any law on the scoreboard.

## Hand-over at a rate set by the surrounding eddies, wall-free: PASS of the frozen criterion (2026-12-13)

Frozen in `LOOP4_FREEZE.md` (3e9826b) before computing; numbers in `fp7_handover_selfconsistent.py/.log`. Inviscid,
no measured input, no fitted number. The first launch was stopped by a time limit before printing anything; the
rerun differs only in running the two grids side by side.

| Ratio | Predicted | Rogers & Moin median [range], St >= 8 | Error |
|---|---|---|---|
| uu/q2 | 0.511 | 0.552 [0.495, 0.675] | -7% |
| vv/q2 | 0.182 | 0.160 [0.105, 0.210] | +14% |
| ww/q2 | 0.306 | 0.280 [0.220, 0.307] | +9% |
| -uv/q2 | 0.127 | 0.156 [0.146, 0.167] | -19% |

`s* = 0.45` by maximum growth, interior, same on the refined grid; growth rate 0.253; the fixed point converged at
all 31 values of `s`; refinement changes the ratios by 9e-5. In the diagnostic table the value of `s` selected by
maximum growth is also the one with the smallest worst error.

Limits:
- The shear stress is 19% low and below the measured range. The criterion was 25%.
- Not blind to this data set: the same medians had been seen in LOOP2 and LOOP3 before this model was written.
- One flow, low Reynolds number, no wall; the model is inviscid while the data are not.
- The coupling `k . u` includes sweeping (weakness stated in the freeze); not examined.
- Prior art not checked (direct-interaction closures use the same coupling).

Standing: two forms now pass on homogeneous shear, LOOP4 (this one, no input) and LOOP5 (uniform rate, viscous, one
measured input). The blind test on curved shear flow (LOOP6) was frozen for the uniform-rate form before this
result was read.

## Blind test on curved shear flow (uniform hand-over, maximum-growth rate): FAIL, 2 of 6 (2026-12-13)

Frozen in `LOOP6_FREEZE.md` (0986d87); prediction table committed at 69698a0 before any data row was read; scored
by `fp10_curved_compare.py/.log` against Holloway & Tavoularis (1992), `data/curved_shear_holloway_tavoularis1992`.
This is the only test of the day that the data could not have influenced.

- **Stabilising curvature (A, C, E):** 2 pass, 1 fails by a small margin. Normal stresses within 12% in all three.
  `|uv|/q2` measured 0.115, 0.105, 0.064; predicted 0.097, 0.076, 0.050 (-16%, -27%, -21%). The fall of the shear
  stress with curvature is predicted, with the same shortfall as in the straight case.
- **Destabilising curvature (B, D, F):** all fail. The growth-maximising rate sits at the lower end of the grid
  (seen in the table before the data were opened), and the predicted state is far too streaky: `uu/q2` 0.66-0.73
  against 0.44-0.52, `vv/q2` half the measured value in B and D.

Assumption that broke: H2, the maximum-growth rule for the rate. When the linear operator is itself unstable
(destabilising curvature), any scrambling only lowers the growth rate, so the rule switches the nonlinear term off.
The measurements show the opposite: destabilised turbulence is closer to isotropic than the straight case, so it
is scrambled more, not less. Maximum growth cannot be the principle that sets the rate. Its agreement on straight
shear (LOOP2, LOOP4, LOOP5) may be a coincidence of that one flow.

Not broken by this test: the exact operator with a rate of order 0.3 to 1 on the stabilised side. Not tested: the
LOOP4 form (rate set by the surrounding eddies) on curved flow; it uses the same selection rule for its one
number, so the same failure is expected unless the rule is replaced.

Limits of the comparison: the model gives a long-time state and the experiments reach total strains of only 3.7
to 10; the last two stations were averaged as frozen.

## Rate tied to the dissipation, curved shear flow: FAIL, 2 of 6 (diagnostic, not blind) (2026-12-13)

Frozen in `LOOP7_FREEZE.md` (379eb71); numbers in `fp11_curved_rate.py/.log` (exits non-zero by design).
`sigma = a * 2 eps/q^2` with `a = 1.806` fixed on straight shear and the dissipation inferred from each case's
measured energy balance.

- Passes: A and B. Fails: C and E (shear stress 31% and 33% low, normal stresses within 13%), D (`vv` 28% low,
  everything else within 18%), F (far off).
- Against LOOP6 on the destabilised side the change is large: B goes from a 60% error to a pass, D from 54% to 28%.
  The rate tied to the dissipation is the better rule there.
- F fails because the input is unusable: the inferred `e` is 0.028 (growth of `q^2` over four stations almost
  equals the production), which gives almost no scrambling. With a total strain of 4.5 the flow is far from a
  long-time state and the four-point slope is not a measurement of the dissipation.
- The shear stress is low on every stabilised case, here and in LOOP6, by 16 to 33%.

Assumptions that broke or are in doubt: (i) inferring the dissipation from four noisy stations; (ii) comparing a
long-time state with flows at total strain 3.7 to 10; (iii) the uniform isotropic replacement under-predicts the
shear stress throughout, so the form of the replacement, not only its rate, is short.

## Scrambling rate from Kaneda's parameter-free theory: self-check FAILS as frozen; statement holds either way (2026-12-13)

Frozen in `LOOP9_FREEZE.md` (92692a8); numbers in `fp13_lra_rate.py/.log` (exits non-zero: the frozen self-check fails).

- My reduction of the theory's response equation gives `g(1), g(2), g(3) = 0.701, 0.316, 0.113`. The frozen bands,
  read by eye from the paper's figure 1, were 0.55-0.68, 0.10-0.20, below 0.05. FAIL.
- After the run I read the figure from a 400 dpi render instead of by eye: `g = 0.817, 0.513, 0.273, 0.132, 0.058,
  0.025` at `xi = 0.52, 1.02, 1.52, 2.02, 2.52, 3.02`. With the kernel of my reduction doubled, the computed curve
  is `0.827, 0.523, 0.281, 0.137, 0.062, 0.027` at `xi = 0.5, 1, ..., 3`: the same curve to plotting accuracy.
  So my reduction is short by a factor of exactly 2 in the kernel, and I have not found where. Until that factor
  is traced to the equations, the reduction is an unverified reading, and my by-eye bands were also too loose at
  `xi = 1`.
- The one-point number under each reading: as frozen (factor 1) `I_inf = 1.679`, `a_i = 1.54`, `a_ii = 3.07`,
  interval [1.23, 3.84]; with the factor 2 that matches the figure `I_inf = 1.187`, `a_i = 2.17`, `a_ii = 4.35`,
  interval [1.74, 5.43]. The calibrated 1.806 is inside both, near the lower end of the second.

What this supports, weakly: the number calibrated on straight shear is the size the parameter-free theory gives
for the response time of the energy-containing eddies. The interval is a factor of three wide by construction, so
this is a consistency check, not a derivation of 1.8. What it shows clearly: the theory's rate depends on eddy size
(`eps^(1/3) k^(2/3)`), so a model with all sizes lumped cannot have a universal rate. Carrying eddy size is the
next structural step.

## Scrambling with memory (births inherit the parents' stress), wall-free: FAIL (2026-12-13)

Frozen in `LOOP8_FREEZE.md` (1d36e73); numbers in `fp12_handover_memory.py/.log` (exits non-zero by design).

- At `s* = 1.25` (maximum growth, interior, converged, refinement 3e-4): `uu/q2` 0.455 (-18%), `vv/q2` 0.223
  (+39%), `ww/q2` 0.322 (+15%), `-uv/q2` 0.127 (-18%). `vv` is outside the 25% criterion: FAIL.
- Stated purpose: the log prints YES for "closer to 0.156 than LOOP4's 0.127", but the value is 0.127 to three
  figures, the same as LOOP4; the YES is a rounding artefact and the honest answer is NO. Across the whole table
  the shear stress never exceeds 0.127.
- The best row of the table (`s` = 0.9) has a worst error of 21%, no better than LOOP4's 19%.

Assumption that broke: that the shortfall in shear stress comes from the re-created eddy forgetting its parents.
Letting it inherit their stress changes the normal stresses (more `vv`) and leaves the shear stress where it was.

Pattern across LOOP2, LOOP4, LOOP5, LOOP8: with the exact inviscid operator and any energy-conserving scrambling
tried, `-uv/q2` tops out at 0.114 to 0.127 against a measured 0.156. Four different forms of the scrambling give
the same ceiling, which points away from the scrambling and towards what all four share: the lumping of all eddy
sizes, the neglect of viscosity acting differently on different sizes, or the comparison itself (a long-time
inviscid state against a DNS at low Reynolds number that is still evolving).

## The committed LOOP4 state against a wind-tunnel shear flow at higher Reynolds number: PASS (2026-12-13)

Frozen in `LOOP10_FREEZE.md` (145c47d) before the rows of the file were read; scored by `fp14_high_re_shear.py/.log`
against Tavoularis & Corrsin (1981), `data/homogeneous_shear_tavoularis_corrsin1981`. No model was rerun: the
prediction is the LOOP4 state committed earlier (689b8c1), which has no measured input and no fitted number.

| Quantity | LOOP4 | Measured (last three stations) | Error |
|---|---|---|---|
| uu/q2 | 0.511 | 0.526 | -3% |
| vv/q2 | 0.182 | 0.188 | -3% |
| ww/q2 | 0.306 | 0.287 | +7% |
| correlation coefficient -uv/(u'v') | 0.416 | 0.444 | -6% |

Criterion: all four within 15%. The implied `-uv/q2` is 0.139 measured against 0.127 predicted (-9%). LOOP2
(uniform rate) is outside 15% on `vv` (-17%).

What this supports: much of the 19% "shortfall" in shear stress against the DNS was the low Reynolds number of
that DNS. Against the higher-Reynolds-number experiment the inviscid LOOP4 state is within 7% on every scored
quantity. The pattern noted under LOOP8 should be read with this in mind.

Limits:
- One more flow of the same kind (straight uniform shear). No wall, no other mean deformation.
- I declared a textbook memory of roughly these values before opening the file; the rows themselves were unseen.
- The rate in LOOP4 is still chosen by maximum growth, the rule that failed for destabilising curvature (LOOP6).
  Agreement on straight shear does not rescue that rule.
- Three stations of one experiment; no measurement uncertainty is given in the file.
- Prior art for the LOOP4 form is being checked and is not yet in.

## Prior art for the hand-over models (AFTER check, 2026-12-13)

Report stored verbatim in `reports/turbmom_ops/prior_art_reports/first_principles_handover.md`. Rating: N1, low
confidence, shallow (one paper read in full).

- **The core model is already published.** Van Slooten & Pope (1997) use exact rapid-distortion modes as particles
  and randomise the wave-vector direction at a rate tied to `eps/k`; that is LOOP2/LOOP5/LOOP7 with diffusion on
  the sphere in place of jumps, and with calibrated constants. Their table gives `-uv/q2` 0.156 on homogeneous
  shear. Weinstock (2013) appears to be the closed-form version (abstract only). The Kassinos-Reynolds particle
  models are the same family. LOOP2/5/7: N1.
- **Possibly not published (N2, nearest work not excluded):** choosing the rate by maximum growth; the coupling
  rate `n.R.n` of LOOP4; births with the projected parent stress (LOOP8); the negatives (maximum growth failing
  under destabilising curvature). No test of any of these models on the Holloway & Tavoularis flows was found.
- **The Rotta number:** no derived numerical value was verified; 1.8 is the standard calibrated value.

Consequence: nothing from today may be called new without reading Van Slooten & Pope (1997) and Weinstock (2013)
in full. What today's work adds, if anything, is the absence of calibrated constants in LOOP4 and the explanation
of when maximum growth applies (LOOP11), both untested beyond homogeneous shear.

## Reading of Van Slooten & Pope (1997), pages 1085-1096 of 1085-1105 (2026-12-13)

Read from the open copy on the authors' group site (scanned pages; the last nine pages, on axisymmetric expansion and
the inhomogeneous extension, were not read). What the paper does, as far as read:

- Exact rapid-distortion particles (velocity and unit wave vector), the same linear part as ours (their Eq. 34).
- The non-rapid part is a **diffusion**: a continuous random walk of the wave vector on the sphere plus Langevin terms
  on the velocity (Eqs. 50-62). It is not a replacement of whole modes.
- The rates are constants times `epsilon/k` (`a_e`, `a_u`, `gamma`), "specified to yield good results" for the
  asymptotic state of homogeneous shear (their words, p. 1093). The dissipation comes from a standard model equation
  with `P/epsilon = 1.6` built in (Eqs. 63-64).
- Homogeneous shear with frame rotation is shown only as energy growth for three rotation rates, described as
  qualitatively right and quantitatively poor (p. 1094-1095).

What was **not found** in the pages read: a rate chosen by maximum growth or by any parameter-free rule; a rate that
depends on the wave-vector direction through the Reynolds stress (our LOOP4 form); whole-mode replacement with a closed
renewal equation; a comparison with the Holloway-Tavoularis curved-shear data. So the earlier rating stands and is a
little firmer: the linear core is known (N1); the selection rule, the stress-projected rate and the renewal form are
not in this paper. Weinstock (2013) has still not been read in full, so nothing here is called new.

## LOOP11: curved flow as an initial-value problem (frozen 488dc13; `fp15_curved_transient.py`)

**Verdict as frozen: FAIL**, on a numerical self-check, not on the physics count. Screen-grade, not blind.

- Cases: **5 of 6 pass** with the coupling form (rate `3 s n.R.n/q^2`, `s = 0.45` kept at its straight-shear value, no
  input from the curved data other than the curvature and the strain time). A, B, C, D, F pass; all three destabilised
  cases pass, which LOOP6 (maximum growth applied to the curved flow) failed outright. The shear-stress fraction follows
  the measured rise under destabilising curvature (D: 0.141 to 0.177 against 0.148 to 0.186; F: 0.142 to 0.202 against
  0.150 to 0.203).
- Case E (strongest stabilising curvature, `Sc = +0.18`) fails: shear stress 0.031 against 0.064 (-51%), `vv` -25%. The
  model's shear stress collapses faster than the measured one.
- Self-checks: both spin-up states reproduce the renewal solutions within 2% (pass). The refinement check on case D gave
  a 2.4% change against the frozen 2% (**fail**), so the frozen verdict is FAIL. A convergence diagnostic
  (`fp15b_convergence.py`) was run afterwards to find out whether the step or the direction count is responsible; it
  does not change the verdict.
- Systematic: `vv/q^2` is low in every case (-9% to -25%); C's shear stress sits at -23%, close to the limit.
- The uniform-rate form (reported, not scored) would pass 2 of 6; its `vv` is low by 21-28% throughout.

**What this supports, with its limits.** The LOOP11 reading (over the short strain of these experiments the eddies keep
the scrambling rate they had in straight shear; "maximum growth" is a long-time outcome, not a rule to apply locally) is
consistent with five of six cases at a 25% tolerance, having seen the data before. It is not a pass.
**Assumption that broke (case E):** that the rate stays fixed under strong stabilising curvature, or that isotropic
re-injection is adequate when production nearly switches off; the test does not separate the two.

**Convergence diagnostic (`fp15b_convergence.log`, after the verdict).** Case D, final ratios against the finest grid
(24x48 directions, step 0.025): base grid 2.0%, base directions with half step 1.4%, 17x34 directions 0.4% at either
step. The direction count, not the step, caused the miss; the scored numbers are within about 2% of converged values,
which cannot move case E (-51%) and moves case C (-23%) away from the limit, not toward it. The count of 5 of 6 is
therefore numerically sound at screen grade; the frozen verdict stays FAIL because the check was frozen at 2%.

## LOOP12: blind test on the S-bend (frozen bd58f1f; table committed 31c4380 before the stresses were opened)

**Verdict as frozen: PASS.** Screen-grade; one flow; blind to the stress data.

Chebbi, Holloway & Tavoularis (1998): sheared turbulence through a destabilising bend, then a stabilising bend, then a
straight section; 27 stations. Model unchanged from LOOP11 (rate `3 s n.R.n/q^2`, `s = 0.45` fixed at its straight-shear
value, isotropic re-injection, inviscid, no input from this data other than the curvature history).

| Quantity | Mean absolute error over 27 stations | Limit |
|---|---|---|
| `uu/q^2` | 3.0% | 15% |
| `vv/q^2` | 10.1% | 15% |
| `ww/q^2` | 3.0% | 15% |
| `-uv/q^2` | 13.7% | 15% |

Change in `-uv/q^2` over the destabilising bend: measured +0.043, model +0.033. Over the stabilising bend: measured
-0.074, model -0.069. Both self-checks pass (spin-up state; half step changes values by at most 0.7%).

**Limits, stated plainly.**
- The shear-stress error (13.7%) is close to the limit. The model is low almost everywhere.
- The model responds too fast to the reversal: it reaches its low plateau (0.088) by `s/h = 7`, the measurement reaches
  about 0.10 only near `s/h = 8`. In the final straight section the measurement recovers to 0.163 by `s/h = 11.9`; the
  model reaches only 0.124 (its straight-shear value), so the measured overshoot above the entry value is not captured.
- `vv/q^2` is low at every station (the same bias as in LOOP10 and LOOP11).
- The curvature is weak (5-6% of the shear). The strong stabilising case E of LOOP11 still fails.
- The strain per unit distance (`G = 1.6`) was assumed from the earlier experiment in the same tunnel; `G = 1.2` and
  `2.0` give the same errors within 0.5 points, so the result does not hinge on it. The mirrored sign convention gives
  30% on the shear stress, so the test does discriminate.
- Not independently replayed. Homogeneous flow only: nothing here touches the scoreboard flows.

**What it supports.** The reading derived for LOOP11: the scrambling rate belongs to the eddies and is carried through
a change of mean flow; the "maximum growth" value is where straight shear puts it. This is the first frozen, blind
prediction of this model family on a flow outside straight shear that passed.

## LOOP13: eddy size carried, LRA rate, no fitted number (frozen f36ecbf; `fp18_size_carried.py`)

**Verdict as frozen: FAIL.** Screen-grade, not blind.

- All five self-checks pass: the exact energy identity to 0.09%, the inertial-range spectrum against `K_o` to 0.1%,
  half bin width 0.2%, double directions with half step 0.5%, nothing lost below the bottom bin.
- Scored (`I = 1.187`, `K_o = 1.72`): a self-similar growing state exists, growth rate 0.038 (measured about 0.1 to
  0.14); production over dissipation **1.25** (frozen range 1.3 to 1.9): fail; `uu`, `vv`, `ww` over `q^2` = 0.531,
  0.180, 0.290 (-4%, +12%, +3%): pass; `-uv/q^2` = **0.095** against 0.156 (-39%): fail.
- Not scored: `I = 1.679` gives 1.13 and 0.092; the coupling form is in the log.
- One thing came out without being put in: the replacement rate at the energy peak is `sigma/S = 0.45` (0.32 with the
  other `I`), the values LOOP4 and LOOP2 had selected by maximum growth. This is an observation, not a scored result.

**Assumption that broke: A2** (the hand-over only moves energy to smaller sizes and re-injects it isotropically at
every size). The energy-containing range then holds a mixture of bands, most of them scrambled faster than the best
band, so the shear stress is diluted and the growth is weak. The borrowed constants (step 3, 4) and the numerics are
not implicated by the self-checks. Follow-up is with parallel session FP-A (branch `claude/fp-a-size-transfer`).

## Parallel sessions launched (2026-12-13, at the owner's request)
FP-A size transfer (`claude/fp-a-size-transfer`), FP-B wall and log layer (`claude/fp-b-wall`), FP-C blind battery and
replay (`claude/fp-c-blind-battery`), FP-D selection principle, the factor of two and prior art in full
(`claude/fp-d-theory`). Each writes under `first_principles/line<X>_*/` and ends with `REPORT.md`; merged here on report.

**Session change, 10:58 UTC (owner's instruction).** The four parallel sessions were stopped at a planned hand-over,
their branches merged to main (594cb93), and replaced by sessions on another model that resume the same tasks from the
same branches (FP-A2, FP-B2, FP-C2, FP-D2). Runs in progress at the change are rerun by the replacements exactly as
frozen. Line A left no hand-over file; its state is its freezes and logs.

## Correction to the LOOP11 argument (from line D, `lineD_theory/Q1_replacement_rate.md`, merged b4b6621)
The step in the LOOP11 derivation that said competition between size bands makes the maximum-growth band dominate is
**not supported**: the selection would need a total shear of 160 to 340, the data have 10 to 30, and exchange of energy
between sizes removes the argument. What survives is narrower: the rate is carried by the eddies through a change of
mean flow (tested blind in LOOP12), and its straight-shear value is not explained. Exact within the model: the growth
rate equals twice the shear-stress fraction, so "maximum growth" is "maximum shear stress". The factor of two of LOOP9
is traced (line D, Q2): `I = 1.187`, `K_o = 1.722`. No element of the model is rated above N2; Weinstock (2013) is
still unread.

## Reset to first principles (2026-12-13, after the owner's remark)
See `RESET_first_principles.md`. The work left the equations at LOOP2, where the nonlinear term was replaced by an
invented picture; LOOP2 to LOOP14 and lines A to C tested that picture. The note lists the exact statements about the
nonlinear term, what they force in the logarithmic layer (the log law's form; the pressure-strain terms fixed at
-4/3, +2/3, +2/3 of the dissipation; the identity `kappa^2 = eps/(S^3 y^2)`), and counts the gap: four pure numbers
at one point, zero equations left; the undetermined object is the third-moment transfer in the two-point equations.

**Model-free check (`fp20_exact_uv_budget.py`, a diagnostic, rows seen beforehand).** In the Hoyas-Jimenez channels,
window `y+ >= 100`, `y/h <= 0.2`, the pressure-strain term is 0.836, 0.864, 0.888 of the production of `-uv` at
`Re_tau` = 550, 950, 2000, and the dissipation of `-uv` is 0.081, 0.067, 0.050 of it. The exact limit is 1 and 0. The
trend is toward the limit; at `Re_tau` = 2000 it is still 11% away, so the leading-order statements are not yet
accurate statements about these simulations. The component budgets needed for the -4/3, +2/3, +2/3 statement are not
in the repository.

## The extremum principle the equations give (`EXTREMUM_from_equations.md`, `fp21_bound_check.py`)
Derived in full for plane Couette flow (the background-flow argument, known since 1992; rederived, not new): the mean
dissipation obeys `eps <= dU^3/(8 H)`, that is `(u_tau/dU)^2 <= 1/8`, for every solution. Check against six committed
Couette simulations: the bound holds; the measured value is 154 to 280 times below it and falls with Reynolds number
(8.1e-4 at `Re_tau` 170 to 4.5e-4 at 1975) while the bound is constant. The equations give the inequality and not the
statement that turbulence attains an extremum: the extremal field uses one integral balance and none of the rest of
the equations, and where such bounds are sharp they are attained by the most extreme invariant state, not the
observed one. "Maximum dissipation" and "maximum growth" are therefore hypotheses. The principle that does select the
observed state is the variational principle for the physical invariant measure, exact under a hypothesis about
chaos and no easier to evaluate than the flow.

## Model-free check of the pressure split, F2 (frozen 1f5597e before the files were downloaded; `fp22_pressure_split.py`)
**Holds, as frozen.** Hoyas-Jimenez channels, window `y+ >= 100`, `y/h <= 0.2`. Pressure-strain over the dissipation
of `k`, at `Re_tau` = 550, 950, 2000:

| Component | 550 | 950 | 2000 | Exact limit |
|---|---|---|---|---|
| `uu` | -1.231 | -1.257 | -1.295 | -4/3 |
| `vv` | +0.588 | +0.609 | +0.640 | +2/3 |
| `ww` | +0.643 | +0.647 | +0.654 | +2/3 |

Distances from the limit at 2000: 2.9%, 4.0%, 1.8%, each shrinking with Reynolds number. The departures are the two
named assumptions: the dissipation is not yet isotropic (1.10, 0.90, 1.01 of the isotropic share at 2000) and
transport is 2 to 5%. This is a consequence of the budgets and those two assumptions, a classical result and not
new; its use here is that any closure must return these three values in a long logarithmic layer, with no freedom.
Limits: one flow type (channel), three Reynolds numbers, two rows only at 550.

## From Newton's law for one parcel (`PARCEL_from_newton.md`, paper only)
Exact: `-<uv> = U' x (time integral of the parcel's cross-stream velocity correlation) + (time integral of the
correlation of that velocity with the pressure force)`. The first term is the mixing-length idea; with the memory times
in the record it would give `-uv/vv` of 1.8 to 2.7 (screen-grade), against 0.70 to 0.75 measured, so the pressure
give-back is about two thirds of the carried momentum. The pressure force contains the nonlinear term again: the same
single unknown, seen from the parcel. Classical; not new.

## The pressure give-back from the equations (`PRESSURE_giveback.md`, `fp23_giveback_checks.py`: ALL PASS)
Exact: the shear-induced pressure hands back the fraction `2 k_x^2/k^2` of the carried momentum, mode by mode; in the
`-uv` balance it removes `g = 2<k_x^2/k^2>_vv + 2<k_x k_y/k^2>_uv` of the production (3/5 for shapeless eddies, Crow's
value). In a long logarithmic layer the eddy-induced pressure terms are then fixed in value by the balances
(`1 - g` for `-uv`). The unknown moves from pressure terms to the shape and size distribution of the stress-carrying
eddies; the amount of missing information is unchanged. No number is predicted. No spectra in the repository to
evaluate `g`. Classical pieces; not new.

## LOOP14 outcome (`LOOP14_FREEZE.md`, `fp19_wall_size.py`): FAIL
A result about the hand-over model, not a step of the first-principles record. The stationarity condition has no root
in the frozen range of `Y` (0.5 to 16): the largest eigenvalue stays below one (0.09 to 0.83), at the scored grid, at
half bin width and at the finer direction grid with half step. The wall-free self-check passes (0.9996). Trials seen
before the frozen run put the root between `Y` = 16 and 64, a Kármán constant of 0.02 to 0.06 against 0.38 to 0.41.
Assumption that broke: the size-carrying replacement model itself (too little shear stress, as in LOOP13).

## The eddy-shape measurement (`SHAPE_FREEZE.md`, `fp24_shape_extract.py`, `fp25_shape_score.py`): FAIL as frozen
Measured from the two-dimensional spectra of three channel simulations (Re_tau 547, 934, 2003), no model. Both
self-checks pass (spectrum sums within 1.9% of the committed profiles on the window planes; dropping the highest
quarter of wavenumbers changes nothing above 0.5%). Convention settled on `uu` of one plane as frozen: weight one per
stored mode.

Spread over the seven window planes: `a_vv` 11.8% (limit 10), `a_uv` 12.3% (limit 10), `m_vv` 40.2% (limit 20),
`m_uv` 18.0% (limit 20, the one pass). So the shape function is not one universal function over the frozen window.

What the numbers show (readings after the fact, not scored):
- The eddies that carry the shear stress nearly are universal. At Re 2003, from y+ 100 to 600, `a_uv` stays within
  0.134 to 0.143 and `m_uv` within 1.9 to 2.4 (a wavelength of about three wall distances). Their spread in the
  window comes from the lowest Reynolds number (0.148 at 547 against 0.134 at 2003 at the same y+).
- The cross-stream energy is not. `m_vv` rises steadily with height (3.6 to 6.9 at Re 2003) and is the same at the
  same y+ in all three simulations (3.9, 3.7, 3.6 at y+ 100): its size is tied to viscous units as well as to wall
  distance, because much of `vv` sits in small eddies that carry no stress. `a_vv` moves the same way (0.37 to 0.42).
- All shapes are far from shapeless: `a_uv` about 0.14 and `a_uu` about 0.17 against 0.5 for no preferred direction
  (the carriers are long in the stream direction); `a_ww` about 0.5.

Assumption that broke: that `vv` and `-uv` are carried by one population of eddies scaling on wall distance alone.
Consequence for the give-back formula: the weight that matters there should be taken over the stress carriers, not over
all of `vv`. Limits: one flow type; the wall-normal wavenumber is not in these spectra, so `g` itself (which needs
`k_x^2/k^2` in three dimensions) is still not evaluated; the logarithmic layer at these Reynolds numbers is short.
The stream-elongated, wall-attached shape of the stress carriers is well known (Townsend; del Álamo et al. 2004); the
measurement is not new.

## Stress-carrier shape from the linearised equations (`LINSHAPE_FREEZE.md`, `fp26`, `fp27`): FAIL
Linearised Navier-Stokes about the measured mean, damped by the mean-flow eddy viscosity (H1) and forced by white
noise (H2), stationary covariance from a Lyapunov equation (H3); no constant tuned. Predictions committed (e1b232e,
89d1c85) before the blind spectra (Re_tau 186 planes 3-7, Re_tau 2003 planes 3-7, y+ 14 to 93) were opened.
Result: 0 of 10 planes have both `a_uv` and `m_uv` within 20%. Self-check 2 also fails (N 128 against 192 at
Re 2003 differ by up to 27%); self-checks 1 (Orr-Sommerfeld, 1e-9) and 3 (residual 2e-11) pass.
What the comparison shows: below y+ 40 the measured carriers are streamwise-uniform (`a_uv` 0.00 to 0.05; measured
`-uv/vv` 1.0 to 2.4), the model gives `a_uv` 0.20 to 0.25 and `-uv/vv` 0.1 to 0.5; the model's `vv` sits at scales
3 to 4 times too small (`m_vv`), because white forcing feeds every scale equally. Only at Re 186, y+ 63 to 93 is
`a_uv` close (+25%, -5%), and there the size misses by about 20%.
Assumption that broke: H2 (the nonlinear term is not white; it is concentrated at the energetic scales), with H1 not
separately tested. Prior art says the same (Zare, Jovanović & Georgiou 2017: white forcing cannot reproduce the
channel's second-order statistics; coloured forcing is needed, and its colour is the unknown). So computing the shape
from linear dynamics moves the unknown into the forcing spectrum: the same single unknown again.

## Homogeneous shear from a constant-free closure (`EDQNM_SHEAR_FREEZE.md`, `fp28`-`fp31`): FAIL as frozen
Stage 1 (`fp28`): isotropic EDQNM gives K_o = 1.397 at lam = 0.36 (literature 1.4), exponent 2/3 exact; lam = 0.4918
for K_o = 1.72 (LRA). Stage 2 (`fp29`, `fp30`): the three-dimensional transfer conserves energy to 1e-16 and the rapid
limit gives d b12/d(St) = -0.13323 (exact -2/15); the shell transfer differs from the isotropic kernel by up to 36% at
N = 32 (10-20% on most shells; the shells' lattice-point counts scatter by 10%; halving the exponential-sum step changes
the transfer by < 0.1%), so self-check 3 fails and the verdict is FAIL whatever the scored values. Convergence runs
(self-check 5) not done.
Scored (Rogers & Moin C128U, mean of St 8-14; seen, so constant-free but not blind):
`b12` -0.160 against -0.164 (-2%); `P/eps` 1.49 against 1.70 (-12%); `S q^2/eps` 9.34 against 10.38 (-10%);
`b22` -0.197 against -0.170 (+16%); **`b11` 0.342 against 0.218 (+57%)**; **`b33` -0.145 against -0.048 (x3)**.
Reading: the closure, with nothing tuned, gets the shear stress and the energy budget of uniform shear; it fails on how
the energy is shared between the streamwise and spanwise components: too little is handed from `u` to `w`. The error is
present early (St 2-4: `b11` +25%, before the large eddies reach the box) and grows with St. Two assumptions are
candidates: C2 (mean shear left out of the third-moment relaxation, which carries the slow pressure redistribution)
and box confinement at kp = 4 on a 32 lattice (growing with St). They are separated by the box test below.

## Box-size diagnostic for the shear closure (EDQNM_BOX_FREEZE.md, 86d2ed7), outcome

Same code and constant; box 1.5x larger relative to the eddies (`N = 48`, `kp = 6`; 14457 s). Log
`fp29_run_N48_kp6.log`, score `fp31_edqnm_score_N48_kp6.log`. Means over St 8-14, larger box against the small box
(and DNS): b12 -0.158 (-0.160; DNS -0.164), b11 0.253 (0.342; 0.218), b22 -0.169 (-0.197; -0.170), b33 -0.084
(-0.145; -0.048), P/eps 1.46 (1.49; 1.70), Sq2/eps 9.25 (9.34; 10.38).

Verdict against the frozen rivals: **box confinement** (b11 error +57% -> +16%, below 29%; b33 x3.05 -> x1.76, below
2x). The closure rival (change below a quarter) is rejected. The two boxes agree within 2% up to St 4 and part after,
as confinement would. The remaining b33 error (+76%) is not resolved: the integral scale keeps growing (q2 doubles
from St 8 to 14), so it may still be the box, or C2. With the larger box, 5 of the 6 frozen criteria pass; b33 fails.
The earlier frozen verdict on the small run is unchanged (FAIL; self-check 3 failed, and self-check 5 was not run).
Screen-grade; not blind (the DNS was seen before the freeze); not evidence for a law.

## Owner rule (2026-12-13): paper before any simulation

No simulation runs (in particular none taking hours) until a pen-and-paper derivation is complete end to end:
equations, mathematics and physics, every step exact or a named assumption. The box-doubling run and the speed-ups
are shelved. Part 1 of the channel derivation: `DERIV_CHANNEL_CLOSURE.md`. Its finding: the chain is exact up to the
third cumulant, and the eddy-damping assumption C2 has no derivation next to a wall; next is an LRA derivation of it.

## Channel-closure building blocks, coded and tested (fp39, 2026-12-14; owner: "code the building blocks and run the tests")

No solve for kappa. Each block of the outside derivation (replies 4-5) was coded here independently and tested against
an exact identity (log `fp39_ilra_blocks.log`, 5 s). Earlier checks: fp36 (isotropic LRA K_o = 1.730), fp37 (half-line
Green function and projector), fp38 (rapid distortion, symbolic).
- **B1, triad energy identity of the bounded-domain vertex (155): PASS, to 7e-16 of the term size.** The fields are
  solenoidal, with v = 0 at the wall and u, w != 0 there (inviscid slip). The reply's complex form also holds, to
  8e-16. So conservation needs only no-penetration, as claimed.
- **B2, homogeneous limit of the slow-pressure self-energy (119): PASS, to 9e-13 on 200 random triads.** Its trace
  equals the integrand of (69), the kernel that gives K_o = 1.73.
- **B3, rapid-distortion operator in the velocity basis (100)-(101), U = ln y: PASS, converging.** The operator
  combines advection, stretching and the Neumann rapid pressure. It was evolved exactly against inviscid
  Orr-Sommerfeld/Squire. The difference is 7e-5 / 7e-4 at n = 96 and 4e-6 / 4e-5 at n = 128, on amplitudes 50 / 24.
  The divergence after evolution is 6e-4 -> 6e-5 of |u|, and v = 0 at the walls to 1e-13.

Not yet coded:
- the assembled transfer T (114)-(115);
- Sigma^(L) (110)-(111), H (112), and the sheared-derivative form of Sigma^(S) (140).

Their tests are:
- energy conservation of the assembled T on random fields;
- the channel code reproducing K_o = 1.73 far from the wall;
- the homogeneous-shear LRA limit (150)-(153).

These are the pieces that carry the new physics, and assembling them is a separate, larger job.

## Assembled transfer T, energy test (fp40, 2026-12-14; owner: "build and test the remaining three pieces")

Seconds-long machine check; no solve. Log `fp40_transfer_energy.log` (31 s). Setup:
- 8 wall-parallel modes between two impermeable walls (Chebyshev grid);
- the bounded-domain vertex with its discrete Leray projector;
- random two-time Q and G with the Hermitian symmetries.
- **T in the standard renormalised form, built here independently: PASS.**
  - The total energy rate divided by its scale is 2.7e-5 (n = 16), 1.5e-7 (n = 24) and 1.3e-12 (n = 32). This is
    spectral convergence to zero.
  - Noise and damping both scale as Q^2, as they must.
- **The reply's damping (14)/(115) is wrong.** It carries Q_p(t,s) and Q_-p(s,t) together, i.e. three Q's.
  - Its energy rate is -0.26 of scale, so it does not conserve energy.
  - When Q is doubled, its damping grows x6.9 instead of x4.
  - The fix is to drop one Q: the response G_q multiplies a single Q_p, as in the standard form used here.
- **Found on paper: the reply's (10) omits one term.** That is the first-order field psi^(1) acting on the mean
  slow-pressure gradient -<Pi>.
  - It vanishes in the log layer, because <v^2> is constant there and <p> = -<v^2> + const.
  - It does not vanish in the buffer layer, so it matters for the intercept B.
- **Sigma^(L) (110)-(111) and H (112): not tested.**
  - There is no independent reference: the short-time O(tau^2) identity does not reach them.
  - The homogeneous-shear limits (150)-(153) come from the same reply, so they are not independent.
  - They need an independent derivation before they can be tested.

## Shear-distortion pieces Sigma^(L), H against exact relabelling (fp41, 2026-12-14)

**Literature.** YoshidaIshiharaKaneda2003 (open copy; section II, eqs 14-24 read) is the nearest published reference.
It is Kaneda's own LRA in homogeneous shear, and it contains **no** Sigma^(L) and **no** H. In its two-time
equations, the mean shear enters only through the linear term -P_im(k) S_mn G_nj. So the reply's extra terms are not
the published LRA. They are its own extension, and literature cannot validate them.

**Direct test, homogeneous shear** (log `fp41_relabel_kernel.log`, 5 s). Setup:
- The rapid-pressure operator is seen through a random, volume-preserving particle displacement a = x + X(x).
- It is evaluated exactly by grid quadrature on a periodic box, with one displacement mode and one source mode.
- Each order in the amplitude is extracted by Richardson extrapolation.

Results:
- **First order: the shear-distortion kernel (150), after the projector P(K), PASS (2.5e-8).** My commutator form,
  2iS X_b beta_b [beta_i beta_1/beta^2 - K_i K_1/K^2], matches the exact value to 2.8e-8. The parts along K that
  differ from the reply's term 2 are removed by the projector, so term 2 plays no role.
- **Second order, phase-averaged (the local trajectory-diffusion part of (110)/(151)): the reply is wrong.**
  - Exact values, three components: -31.23, 64.92, -45.20.
  - My form, -sum D_ab K_a K_b [K_i K_1/K^2 - Q_i Q_1/Q^2] with Q = K - alpha, matches to 1e-6.
  - The reply's (151) gives 50.9i, -37.8i, 32.9i: an extra factor i, and not proportional to the exact values.
  - The cause: the reply puts the x-derivative of the pressure source at the output wavenumber k_x. It must sit at
    the source wavenumber q_x = k_x - alpha_1. Its (110) has the same slip: cos(theta) in place of the shifted
    wavenumber.
- **Found on paper.** The reply's displacement covariance (108)-(109) uses plain Q_ab. The true displacement (130)
  carries the shear weight S_ac(tau - s), i.e. X_1 picks up U' (t - s) v_2. In homogeneous shear the missing part is
  O(S^2). In the log layer U' tau ~ 1 at the energy-containing scales, so there it is O(1).

**Status.**
- The first-order kernel is right in the homogeneous limit.
- The local part of Sigma^(L) is wrong as written; the corrected form is above.
- Not tested:
  - the memory part Sigma^(L,2) (111)/(152);
  - the source H (112)/(153);
  - the bounded-domain kernels (136)-(137) away from the homogeneous limit.
- There is also an open question whether Sigma^(L,2) and H belong in the closure at all, since the published LRA has
  neither.

## The LRA damping is the displaced projector (fp42, 2026-12-14; owner: "you are now fully autonomously in charge")

Owner decision 2026-12-14: no more outside-model rounds; the derivation is done here. The rule that rules out long
runs still holds.

- **Structure of the published LRA** (YoshidaIshiharaKaneda2003 eqs 15-25):
  - Q and G obey the same equation, so Q(t,s) = G(t,s) R(s) exactly (their eq. 25). **The LRA has no history
    source H.**
  - The response damping multiplies G(k,t,s) itself. Its coefficient is int_s^t Q(q,t,s') ds'.
- **fp42 (3 s; log `fp42_displaced_projector.log`).** A solenoidal perturbation is carried by randomly displaced
  particles, made solenoidal again by the Leray projector, and read back on the labels. Evaluated exactly:
  - The first-order change, projected, is 6e-11, i.e. zero.
  - The second-order, phase-averaged change equals -sum D_ab K_a K_b P(K) Q Q^T P(K)/Q^2 to 3.5e-9.
  - This is the LRA decay tensor [k.Q(q).k] P(k) p p P(k)/p^2 (lineD Q1/Q2).
  - With d/dt D = 2 int_s^t Q ds', it is the response equation with the factor c = 2, which gives K_o = 1.72 (fpD1).
- **Consequence.** LRA damping is pressure re-projecting a perturbation as the particles carrying it are displaced.
  The same rule, applied to the rapid pressure and the local shear term (fp41), gives the shear and wall
  generalisation, with no extra terms. This is written up in `DERIV_LRA_T.md`.

## Judge on DERIV_LRA_T: FAIL (2026-12-14)
The verbatim report is `../judge/fp_DERIV_LRA_T_derivation.md`. The checks reproduce, but the derivation
overclaimed:
- "no H" does not follow, because for Q the disturbance is u(s) itself;
- D versus d/dt D was asserted;
- the force list was incomplete;
- the wall-free checks were stretched to the log layer;
- there is no numerical prediction.

Revision in `DERIV_LRA_T.md` section 8:
- the exact linearised Lagrangian disturbance equations (8.1)-(8.3), with the new terms (iv) mean-shear
  displacement, (v) pressure Hessian and (vi) Eulerian correction;
- the closure restated as their second-order mean, with no term chosen by hand;
- Lagrangian FDT demoted to assumption A2', with a rival;
- five owed items before any freeze.
- **fp43 (owed item 1 of DERIV_LRA_T 8.4): PASS.** The exact linearised Lagrangian disturbance equations (8.1)-(8.3)
  were checked against finite differences of two nearby full Euler states. Setup: 2D periodic box with
  U = 0.8 sin y, an exact steady Euler flow with U'' != 0, so term (iv) is exercised. Relative differences:
  acceleration 8.3e-8, trajectory 8.9e-12, Eulerian disturbance 3.0e-8 (Richardson residual). Terms (iv), (v) and
  (vi), and the slow-linear pressure source, have the signs and factors written.
- **fp44: the LRA response equation follows from the exact disturbance equations plus A1 (U = 0, no wall).**
  - Exact grid evaluation agrees with -2 sum [p.C.p] P K'K'^T P / K'^2 to 1e-6, and the term is a decay. Here
    C = <X u> = int_s^t Q.
  - Every other term is a pressure gradient at undisplaced labels and is removed by the projection.
  - This answers judge findings 2 and 3 in the unsheared case. The slow pressure pairs one X with one u; the rapid
    pressure pairs X with X.
  - DERIV_LRA_T 8.6 lists every term that survives with shear and wall (F1-F4, S1-S5) and defines M.

## Owner decision 2026-12-14: "You have my permission to do anything you want"
The rule against long runs is lifted. The freeze-before-solve, judge and convergence rules still apply.
- DERIV_LRA_T 8.8: every term of 8.6 scales as a rate under the log-layer dilation. Each is large-scale convergent,
  so the fixed point is h-independent and kappa = sqrt(I) stands. This answers judge finding 8 by counting.
- The solver plan is `SOLVER_PLAN_LRA_T.md`: self-similar log-layer variables, a seven-module build order with an
  exact test per module, the cost to be measured first, and the freeze written before the physical solve.
- **LRA-T build, modules 1-3 (fp45-fp47): PASS.**
  - Module 1: half-line grid, spectral (fp45).
  - Module 2: walled projector, Eulerian operator and exact RDT propagator (fp46). Orr-Sommerfeld converges
    4e-2 -> 1.5e-2 -> 2e-4 for n = 32, 48, 64 on xi >= 0.1. The slow part is near-wall resolution of ln(xi) in the
    test's own numerical Delta, which is a resolution warning for the solver.
  - Module 3: fast local triad transfer (Gaussian pairings as elementwise products, O(n^3) per triad) (fp47). It
    equals fp40's dense vertex to 9e-16. Energy conservation: 1e-4 -> 1e-7 -> 4e-11.
  - Next: the similarity layer for T (rescaled angle tables) and the response terms.

## 2026-12-14: owner limits; module 3b and module 4 (S1)
- Owner: "You are allowed to do literally anything that you want to get this job accomplished." Also: work on this
  session for the next 24 hours only, and sub-agents are fine but not several large ones at once.
- Speed (fp50): the vectorised triad equals the loop reference to 6e-16. A triad now costs 0.058 s at n = 32, down
  from 5.1 s.
- Alpha-quadrature (fp51): the half-plane with both orders, polar Gauss-Legendre.
  - Finding: a row at height xi is fed by |p| ~ 1/xi, so the rho cuts must span [~0.1/xi_max, ~10/xi_1].
  - A cap of 100 below 1/xi_1 = 233 changed the near-wall rows by 100%. These are local eddies near the wall, not a
    divergence.
- S1 on the wall grid (fp52, lra_t/response.py): S1_aj = 2 sum_q sum_bi Pi_{ab,ij}(p+q) * C_bi(q), Neumann pressure.
  - Pairing identity: 5e-16.
  - Homogeneous limit (windowed plane waves): error 9.6e-2, 4.3e-2, 1.9e-2 for sigma = 4, 6, 9, i.e. the expected
    sigma^-2 window error. PASS.
- Owner (same day): small side sessions to investigate single questions are fine; no return to multiple research
  lanes.

## 2026-12-14 (later): rival (a) fails as frozen; rival (a') screens (no kappa evaluated anywhere)
- Judge re-review of 8.9: PASS WITH CONDITIONS C1-C7 (`../judge/fp_DERIV_LRA_T_rereview_8_9.md`).
- Bug found by the C3 check (fp56). The two-sided Lagrangian table convention e^{icU(y)tau} G e^{-icU(y')tau} is not
  Galilean invariant, and so not self-similar. Fixed to the label-frame form G_L = e^{icU(y)tau} G_eul. fp49 and fp54
  still pass; fp55 is unchanged in substance.
- Frozen rival (a), with the shear term in X, has no realisable fixed point.
  - The response grows exponentially for streamwise-varying modes: max|G| 4.6e27 at tau = 2.24, theta = 0 (fp55,
    frozen coarse numerics).
  - Named assumption: A1 (second order in X). Under shear <X_1 u> grows like U' tau times the Lagrangian integral time
    of v, without bound, and the S1 part it feeds has indefinite sign. The Eulerian-frame form of the drift is worse.
    With no drift (plain YIK form) G stays bounded at theta = 0.
- Rival (a') screens at n = 12, mechanics only:
  - Direct steady solve: R not positive (min weighted eig -16% of max).
  - Backward-Euler marching: R grows at the wall rows at about the local shear rate, then blows up. This holds with
    dt = 0.5 and 0.05, and also with the wall-node limits (lift-up -U'v -> -v'(0), and U(0) = ln xi_1 - 1, the cell
    average).
  - Reading: the rows xi < ~10 xi_1 lose their damping eddies (q ~ 1/y), because the grid-tied cap q < 1/xi_1 is
    needed against aliasing. This is a truncation the similarity grid cannot remove by refinement alone.
- Owner: the 24 hours are counted in Eastern time. The limit message arrived 2026-12-14 03:53 UTC (22:53 EST on
  12-13), so the window runs to about 22:53 EST on 2026-12-14. As of 23:40 EST, about 23 hours remain. The earlier
  notes that the limit rules out the next design are withdrawn.

## 2026-12-14 04:50 UTC: fp58, damping spectrum; next rival (a'') on paper
- fp58: the discrete one-time damping (YIK cross form) has growing directions at every resolution:
  - collocation: max Re grows with n (4.5, 13, 46 at n = 8, 12, 16, theta = 0);
  - dealiased basis (M = n/2): +0.88 at n = 12 and +5.9 at n = 16;
  - alpha refinement leaves the n = 12, M = 6 value converged (+0.88 to +1.05).
- Conclusion: the cross form is not realisable after truncation. Rival (a') stays blocked.
- DERIV_LRA_T section 9 drafts rival (a''): a Markovianised LRA with scalar memory per mode (A6), in Lyapunov form.
  Its memory comes from the S1 response, with no constant. Not yet coded, not judged, not frozen.

## 2026-12-14 05:10 UTC: the anti-damping was a spurious mode of the collocation projector (fp61)
- On the Lobatto grid with the top node dropped, v = c (1 - T_N) has the following properties:
  - it vanishes at the wall and at the top;
  - D v = 0 at every interior node (T_N' = 0 there).
  So the collocation Leray projector keeps it as a divergence-free sawtooth. Every background covariance R_p built
  through `projector` carries it (projected vv of a Gibbs mode: about 53 at odd nodes, about 0 at even nodes).
- Its vertex products with D at the wall rows gave the growing directions of fp58-fp60. The rates scaled like 1/xi_1
  and grew with n; on LogLine they were enormous.
- Fix (a numerical option, default unchanged): project every mode's R and G onto the dealiased solenoidal space
  `assemble.smooth_projector(grid, m, M)`, through `ModeCache(smooth=M)` and `Config(smooth=M)`.
- With it, on both HalfLine and LogLine:
  - the A6 damping and the YIK cross-form damping have max Re eig < 0 for every tested n, cap and field;
  - with L added, the operator is stable except on the delta-correlated (diag) test field at n = 12, theta = 0.
- Consequence: rival (a') is unblocked. fp58-fp60 stand as diagnostics of the bug, not of the closure.
- Also new: `grid.LogLine` (Chebyshev in ln xi), with uniform relative resolution. It is not adopted for the freeze
  unless needed.

## 2026-12-14 05:55 UTC: rival (a') smoke runs with dealiasing (sketch grade, no kappa evaluated)
- Settings: HalfLine(12), smooth = 6, Nt = 4, N_tau = 6, alpha 8 x 16, q 16 x 8, weight "none", Gibbs start.
- Picard (relax 0.3):
  - positivity is lost by sweep 4 (min weighted eig / max|r| = -0.90, then -2.0);
  - the change in G stays about 1 per sweep.
- Marching (backward Euler, dt = 0.3):
  - R stays PSD for 4 steps while E grows about 7% per step;
  - then it blows up (step 7: E 7.7, min eig -0.42, G change 1.8).
- Response on the start tables (energy-weighted g = Re tr(W G R)/tr(W R)):
  - it decorrelates by tau ~ 1 at theta = 0 (shear phases);
  - it keeps a tail (0.47 at tau = 14, theta = 0; 0.30 at theta = pi/2);
  - so the memory integrals depend on the lag-table extent.
- Energy budget at the isotropic start: production 0 and net transfer -10% of the noise, so the cut acts as a sink.
  Budget along the march: running.
- Budget along the march, at fixed height (weight d xi, all 4 angles):
  - step 3: production +0.054, net transfer +0.096;
  - step 6: production +0.092, net transfer +1.54.
  The truncated closure creates energy.
- Mechanism: per-triad conservation (fp49) needs the same memory integral in every frame, and the lag tables are
  under-resolved.
  - Response tests on a longer lag table (HalfLine(10, L = 8)): theta = pi/2 decays cleanly (0.03 at tau = 76).
  - At theta = 0, 4 and 16 Magnus substeps agree for tau <= 15 (g ~ 0 by tau ~ 8) and disagree beyond (-335
    against -16 at tau = 319). The earlier "tail" was integration error: the phases need h << 1/(q_x Delta U),
    with Delta U ~ 9.
  - A frame-dependent truncation of an unresolved memory breaks conservation.
- Decision: rival (a') needs about 10x more lag nodes and substeps, about 30 min per sweep at n = 12, which does not
  fit the owner's window. Rival (a'') (DERIV section 9, A6) removes the lag dimension and is realisable by
  construction. Next: build (a''), test it, freeze, judge, run.
- Prior art (PRIORART_closure_kappa.md): no forward DIA/LRA-family solve of a wall flow giving kappa was found (N2,
  low confidence). The RMC (Bowman, Krommes & Ottaviani 1993) is the standard realisability remedy for Markovian
  closures.

## 2026-12-14 07:00 UTC: rival (a''), A6 Markovian (lra_t/markov.py): build and screen findings (sketch grade, no kappa)
- Solver: scalar exponential memory, mu from the S1 response, a Lyapunov solve per angle. It runs at about 10 s per
  sweep (n = 12). B is stable and R is PSD to round-off at every sweep.
- Energy conservation needs a W-orthogonal projector: smooth_projector(weighted = True) and
  sol_basis_smooth(weighted = True). With the pinv projector a triad does not conserve (relative 1.0); with the W
  projector it conserves to about 1e-5 at every scale ratio (common grid).
- Fixed-height budget: the net transfer is positive (+13% of the noise), and this persists:
  - after the frame-invariant triad cut (max/min |m| <= Lambda);
  - after alpha and angle refinement;
  - on a smooth analytic field with M = n - 2 (where E converges), at n = 16, 24, 32 (T/noise 0.17, 0.15, 0.13).
- Similarity covariance test (n = 24): a^2 int T dy = 2.9e-3, 9.8e-3, 5.0e-3 at |k| = 0.5, 1, 2, against noise 0.067,
  0.064, 0.056.
- Diagnosis: the Chebyshev HalfLine is not scale-covariant. The net transfer is a residual of order 10% of the noise,
  and the frame-to-frame discretisation error is as large as that residual. A |k| = 1 similarity solve on this grid
  cannot resolve it at affordable n.
- Next: a grid uniform in s = ln y. A similarity shift by a multiple of Delta s is then exact, so the frames agree up to
  boundary effects. The dealiased space must also be shift-invariant.

## 2026-12-14 07:45 UTC: (a″) on UniformLog (screen-grade, κ blind)

- New grid `UniformLog` (uniform in s = ln ξ, 6th-order FD, smooth bump space). On a test field correlated in s the A6 net transfer is 0.2–0.7% of the noise and the noise is scale-covariant to 2%, unlike HalfLine (13%, not covariant).
- Smoke n = 40, Λ 4, C_s 0.2, ξ_max 30, Nt = 4: the evolved state creates energy (net T ≈ +30% of the noise, covariant, uniform in height) and R loses positivity at the two lowest nodes (ww diagonal < 0).
- Hypothesis under test: Nt = 4 angular rectangle rule cannot integrate an angle-dependent transfer (cancellation between angles missed). Test: t(φ) at 16 angles on interpolated tables (scratch `angq.py`).
- No κ or stress integral computed.

## 2026-12-14 08:20 UTC: (a″) energy creation is not quadrature error (screen-grade, κ blind)

- 16 angles (tables interpolated from Nt = 4): net T / noise = +0.32, same as Nt = 4. t(φ) peaks at φ = π/2 (13.3 against 0.3 at φ = 0).
- Triad quadrature at fixed k converged: φ = 0, t = 0.3074 / 0.3075 / 0.3069 / 0.3077 for (npsi, nrho) = (8,16), (16,32), (32,32), (16,64); φ = π/2, 13.35 / 13.51.
- So the per-k transfer and the angle sum are resolved; the creation is in the operator or the domain, not the quadrature.
- Evolved state: the along-k horizontal component piles up at the bottom node (w ≈ 24 at φ = π/2 against ≈ 2 four nodes up; u ≈ 2.1 at φ = 0). Candidate: the C1 continuation below ξ_min feeds legs with |p| < 1 from a reservoir outside the budget. Test: `UniformLog.below = "zero"` (new option, default unchanged).

## 2026-12-14 08:25 UTC: the bottom layer carries most of the creation (screen-grade, κ blind)

Same evolved state, triad quadrature (8,16), 4 angles (φ = 0, π/4, π/2, 3π/4):

| field | t(φ) | mean t / mean noise |
|---|---|---|
| as solved, C1 continuation below ξ_min | 0.31, —, 13.3, — | +0.32 (16 angles) |
| `below = "zero"` | 0.28, 0.40, 0.68, 0.40 | +0.135 |
| zero below, and r windowed by tanh((s − ln 0.02)/0.7) | 0.21, 0.21, −0.46, 0.21 | +0.03 (4 angles); **−0.016 (16 angles)** |

Reading: the creation sits in the near-cut layer that the solve builds at the bottom nodes. Proposed mechanism (to be put on paper, not yet tested): for ξ < 1/Λ the eddies that should damp mode k at that height are the local ones, |m| ~ 1/y, i.e. |m|/|k| ~ 1/ξ > Λ, so the frame-invariant cut removes them; A7 only replaces scales with |m| y > ξ_max. The k-mode therefore has no eddy damping near the wall, piles up energy in a layer of width ~Δs at node 0, and the sharp layer is then mis-resolved in the shifted frames of a triad (window and interpolation mismatch), which shows up as non-conservation. If so the missing piece is the nonlocal (|p| ≫ |k|) part of the same A6 closure, which can be taken in its asymptotic eddy-viscosity form, computed from the table rather than assumed.

## 2026-12-14 08:28 UTC: DISCLOSED DEVIATION from κ-blindness

- `production_total` is P_tot = ∫dφ∫dξ tr(LR + RL†). By similarity the production at height y is −⟨uv⟩U′ = I/y, so P_tot = 2I = 2κ² of the state it is evaluated on (up to the W-weighted pressure trace, zero for a divergence-free field).
- I printed it, without noticing this identity, in two smokes:
  - (a′) march: steps 3 and 6, 0.054 and 0.092 (above, and in the commit history);
  - (a″) UniformLog: 0.86.
- Those states were not fixed points of any closure. The (a′) march was blowing up, and the (a″) state creates energy (+32% of the noise), is not positive semidefinite at the bottom nodes, and depends on the triad cut that 9.5 now removes. So they are not predictions of the closure. Still, the numbers have been seen. The judge is to be told of this at the DERIVATION call, and the freeze must state it.
- From now on no script prints P_tot or any quantity proportional to I. The A7 sink uses P_tot internally only. The energy-budget checks report T and the sink as fractions of the noise, never against P.

## 2026-12-14 10:06 UTC: (a″) uncut smoke (screen-grade, κ and P blind)

`a6x.py 32 8 0.5 48 0.2 30 0.01`: UniformLog n = 32, ξ ∈ [0.01, 30], below = "zero", no triad cut (radial quadrature 48 Gauss nodes over |p| ∈ [1/3000, 3000]), A7 C_s = 0.2, relaxation 0.5, Nt = 4. 11 min per iteration.
- B stable at every iteration (max Re −0.09 to −0.30). R positive semidefinite (min eig ~ −3e-16, min diagonal 0).
- The bottom pile-up is gone: uu and ww at the bottom node are 0.005-0.09 against 24 with the cut.
- Not converged after 8 iterations (dr 0.98 → 0.10). μ at φ = 0 still rising (1.26 → 6.4). E rising (2.0 → 5.4).
- Net transfer still positive and rising (T +0.02 → +0.11); the sink is −0.08. Its size against the noise and its location in height are being measured (`tprof.py`).
- 10:16 UTC, `tprof.py` on the iteration-8 state: net T / noise = +0.032 (per angle 0.13, 0.05, 0.015, 0.05). In height it is a cascade pattern, not an edge leak: loss at ξ ≈ 0.08-0.6, gain at ξ ≈ 1-8, under 2e-4 of the noise per node at both table ends. The +3% is the size of the Nt = 4 angular error seen on the windowed state (+3% at 4 angles, −1.6% at 16), so Nt must be raised for any number that counts. Resumed for 12 more iterations.

## 2026-12-14 12:14 UTC: (a″) uncut smoke does not converge at Nt = 4 (screen-grade, blind)

- Resumed 10 iterations (18 in all).
- dr stalls at 0.08 and μ keeps rising (φ = 0: 6.9 → 8.9).
- E grows by an accelerating step (5.7 → 8.6; increments 0.26 → 0.41). T rises to +0.17 and the sink to −0.20.
- B stays stable and R stays positive semidefinite throughout.
- Reading: a slow runaway in amplitude, not a fixed point.
  - Scaling R → cR with μ² ∝ R (the S1 rate) makes a fractional creation error grow like c^{3/2}, while the A7 sink grows like c^{4/3}. So a few-percent creation by the Nt = 4 angle sum can win at large amplitude.
  - Test: t(φ) at 16 angles on the iteration-18 state (`angx.py`), giving the T/noise ratio at Na = 4, 8, 16.

## 2026-12-14 12:30 UTC: speed, and the remaining creation is not quadrature (screen-grade, blind)

- **Speed.** The 11 min per iteration was thread oversubscription: four forked workers, each with a multi-threaded BLAS. With OMP_NUM_THREADS=1, one transfer at n = 32 with 768 triad nodes takes 14 s, and the 16-angle check runs in 53 s instead of over 30 min. Every run from now on is single-threaded per worker. (The troubleshooting skill should carry this; to be added by the coordinator.)
- **Angles.** Iteration-18 state, tables interpolated from Nt = 4. T/noise is +0.0204, +0.0163 and +0.0164 at Na = 4, 8 and 16. t(φ) is positive at nearly every angle, so this is not angular error.
- **Radial and ψ nodes,** Na = 8: T/noise is +0.0165 (NR 48, ψ 16), +0.0112 (NR 96, ψ 8), +0.0113 (NR 96, ψ 16) and +0.0114 (NR 192, ψ 8). The quadrature is converged at NR = 96 with a residual creation of +1.1% of the noise.
- The +1.1% is then a property of the grid (n = 32, Δs = 0.26, Lagrange interpolation across shifted frames) or of the table window. To be measured on the converged state.
- **Next.** The solve at Nt = 8, NR = 96, n = 32 (fresh start, 40 iterations).

## 2026-12-14 13:22 UTC: (a″) at Nt = 8, NR = 96: slow drift, a top-of-table bottleneck (screen-grade, blind)

- 48 iterations (40 at relaxation 0.5, then 8 at 1.0).
- B stable throughout (max Re −0.12 → −0.50). R positive semidefinite throughout.
- T/noise falls 0.038 → 0.0015, so conservation is good at this resolution. Sink/noise is steady at about −0.026.
- Not converged. dr falls about 6% per iteration (0.98 → 0.026). E grows by about 0.7 per iteration, the step shrinking only about 1.5% per iteration (1.7 → 21.8).
- Where the energy goes (last 8 iterations): 80% at ξ ≈ 1-5, near the top of the table (ξ_max = 30), mostly uu; under 2% below ξ = 0.2.
- Reading: a bottleneck. The resolved cascade delivers energy toward ξ_max faster than the A7 plateau eddy viscosity removes it. The homogeneous cut-off eddy viscosity has a cusp near the cut that A7 omits.
- If a fixed point exists, it may be dominated by the cut region. ξ_max and C_s sensitivity will decide.
- Now running Anderson mixing (m = 6, PSD-safeguarded) to reach it.

## 2026-12-14 13:59 UTC: judge DERIVATION on section 9: required changes R1-R9; 9.6 rewritten

- Report: judge/lra_t_9x_derivation.md. 9.6 has been rewritten to meet R1-R9 (not yet frozen; a re-review is due).
- Smoke fixed point (coarse settings, C_s 0.2, from the scratch copy of the solver, now fp62):
  - converged in 30 Anderson iterations from the 48-iteration Picard state;
  - dr 2.6e-6, B max Re −0.595, R positive semidefinite, T/noise −0.008, sink/noise −0.031, E 38.3;
  - κ not evaluated.
- fp64 (R2): triad conservation on UniformLog is discretisation-limited. The worst local residual is 3.1e-3 at n = 32 and 1.2e-3 at n = 48. That is about second order, below the sixth order of the differences.
- C_s central value is now 0.256, the cited Chollet-Lesieur value. Every frozen run is new.

## 2026-12-14 14:05 UTC: 9.6 FROZEN

- The judge re-review (F1-F3) has been applied. The runs launched at 14:00 were stopped and deleted unread.
- The seven scored runs now start from this commit; each log records the SHA.

## 2026-12-14 23:26 UTC: frozen runs restarted after a container restart

- The container restarted at about 23:15 UTC (uptime 10 min at 23:25). That killed the first attempt at the frozen runs at iteration 4 of the coarse pass.
- Nothing committed was lost. The partial log was not read beyond the iteration lines (no κ).
- Restarted from scratch at the frozen code (identical to 5f298b1) in two parallel lanes: fine, and coarse followed by the alternatives in the order cs0195, alt, ximin003, ximax60, cs015.
- The owner's 24-hour window ends at about 03:53 UTC. If a run is not finished by then, it is reported as not done, not as a result.
- 23:34 UTC: the first fine attempt (n = 40, NT = 12) ran out of memory beside the coarse run, at over 3 GB per worker. A worker was killed, which hangs the pool, so the run was stopped unread.
  - fp62 gains a worker-count option, NWORK. Its default is the frozen min(4, NT). It changes no number: the angles are independent and the same work is done in any order.
  - Schedule:
    - the coarse pass runs alone at 4 workers;
    - then the fine pass at NWORK = 3, beside the alternatives one at a time at NWORK = 1.
  - Disclosed as a mechanical deviation from the frozen script text.
- 23:39 UTC: the frozen runs are split across machines.
  - Two helper cloud sessions at code 1e1788b (frozen numerics plus NWORK), on branches claude/frozen-run-fine and claude/frozen-run-alts:
    - the fine pass;
    - ximin003, ximax60 and cs015.
  - Here: the coarse pass, then cs0195 and alt (NWORK = 1), plus a backup fine pass (NWORK = 3).
  - The helpers are told not to evaluate κ; κ is evaluated here with fp63 on the pushed states.
- 23:40 UTC: at the owner's request, one machine per run.
  - Helper sessions, each running one frozen pass at code 1e1788b and pushing to branch claude/frozen-run-<tag>:
    - fine;
    - fine2 (a backup);
    - ximin003, ximax60, cs015, cs0195, alt.
  - Here: the coarse pass, then a third fine copy at NWORK = 3.
  - Copies of the same pass are bit-identical in principle; any difference is reported.
- 23:43 UTC: `fp65_verdict.py` applies 9.6 rules 1-7 mechanically. It is committed before any κ is evaluated and will be run once the runs are in.
  - The fine value comes from the first valid copy among fine, fine2 and fine3; all copies are shown.
  - The owner lifted the 24-hour limit (00:00 UTC Dec 15), so the runs complete in full.

## 2026-12-15 00:20 UTC: frozen coarse pass: κ = 1.47 (rule 2 needs the fine pass; a near-certain FAIL)

- fp62_coarse.log: converged in 58 iterations. dr 6.1e-6, B max Re −0.557, min eig −8e-16, T/noise −0.0061, sink/noise −0.038, E 33.6. Valid under rule 1.
- fp63_kappa_coarse.log: I_window 2.158, I_A7 0.0045, **κ = 1.4706**. The band is [0.37, 0.43].
- The formal verdict waits for the fine pass (rule 2). A coarse-fine move of over 70% would be needed to reach the band, so the outcome is expected to be FAIL. It is evaluated now because every numerical setting is frozen and every run is already going, so it cannot steer anything.
- Consistency checks:
  - P_tot / (2I) = 1.00001. The κ evaluation agrees with the energy budget, so no factor error exists between the stress and the production.
  - The shear block of L is −1/ξ (U = ln y).
- Reading (an assumption ledger entry, not a new claim): the fixed point carries 14× too much stress for its shear. Equivalently, the closure transfers and drains energy too weakly, so the amplitude rises until production balances a weak sink.
  - This matches the signed expected failure of A6′ (exponential memory at the asymptotic rate, so θ too small and too little transfer).
  - It also matches the A7 bottleneck seen in the smokes (energy piling at ξ ~ 1-5, drained only by the sub-table viscosity).
  - The cs0195 and cs015 passes will show how much κ is set by A7.
- I/E = 0.064, against about 0.14 in measured log layers (−uv / 2k ≈ 1/7). The energy is also too large relative to the stress.
- 00:21 UTC: the alt pass (helper; amplitude ×10, kernel width ×2) converged in 39 iterations to κ = 1.4707, against 1.4706 for the coarse pass: the same fixed point from two different starts (rule 5). fp63_kappa.log collects the κ values as runs arrive.

## 2026-12-15 00:55 UTC: A6′ assumption test (fp66): the exponential memory makes the transfer about 5× too small

- fp66_memory_diag.log was run at the frozen coarse fixed point, with R and μ held fixed. It tests ledger assumption A6′ (exponential memory at the asymptotic rate). It is a diagnostic, not evidence for any law.
- The self-consistent response g(φ; s) of the 9.3 equation was solved without the exponential shortcut. Its rate rises from 0 at τ = 0 to η_∞ as τ → ∞, not η_∞ from the start.
  - The half-life of g is 0.53-0.69 (in s = |k|τ). The exponential's half-life is 0.07-0.20, so the true memory lasts 3-7× longer.
- θ_true / θ_exp over the 12288 quadrature triads: median 5.25, 5-95% range 3.5-7.6, noise-weighted mean 4.8.
- A7 carries under 1% of η_∞ at this state. The sub-table viscosity is therefore not what sets the decorrelation rate; the cs runs will show whether it sets κ some other way.
- Reading:
  - A6′ is the leading named suspect for κ = 1.47. The frozen run decorrelates triads about 5× too fast, so it transfers and drains about 5× too little energy per unit of energy.
  - A crude amplitude scaling (R ∝ θ-factor^-2) would lower I by about 25×. That is the size of the 14× excess, but it is NOT a prediction: θ, μ and R all move together at a new fixed point.
- Next (roadmap step 2, option a): rival (a‴), the A6 closure with the self-consistent memory θ_kpq = ∫ g_k g_p g_q dτ and g from the scalar response equation in place of the exponential. Paper first (DERIV 9.8), then a judge DERIVATION review, then a freeze.
- 00:51 UTC: the local fine3 copy died silently after iteration 1 (log last written 00:26, which overlaps the fp66 run). It was restarted at 00:52 with the same frozen arguments and code (no change in lra_t or fp62 since 1e1788b). The helper copies of fine and fine2 are still running.
- 00:53 UTC: cs0195 pass (helper, branch claude/frozen-run-cs0195 at aee61a6) converged in 62 iterations: dr 3.5e-6, B −0.598, min eig −1e-15, T/noise −0.0083, sink/noise −0.030. Valid under rule 1. **κ = 1.5678** (I_window 2.455, I_A7 0.0036).
  - Lowering C_s by 24% (0.256 → 0.195) raises κ by 6.6%. A7 moves κ, but in the direction that cannot close a factor of 3.7. Together with the <1% A7 share of η (fp66), this points to A6′, not the A7 bottleneck, as the main cause.
- 01:02 UTC: ximin003 pass (helper, branch claude/frozen-run-alts at 3d571fb) converged in 69 iterations: dr 9.6e-6, B −0.637, min eig −8e-16, T/noise −0.0057, sink/noise −0.042. Valid. **κ = 1.9329** (I_window 3.731), against 1.4706 at ξ_min = 0.01. Rule 4: the window shift moves κ by 31%. (The verdict stays FAIL, since both values are outside the band.)
- 01:03 UTC: assumption test of W (fp68_window_diag.log; a diagnostic only).
  - The stress integrand per ln ξ is concentrated at 0.3 < ξ < 10, peaking at ξ ≈ 1-3. Under 0.2% of I lies below ξ = 0.03 in both states. So the stress is not carried by the edge modes.
  - The energy per ln ξ is not small at the edge: 1.15 at ξ_min in the coarse state (about 15% of its peak of 7.7).
  - With the wider window, the whole state is stronger: the stress integrand at ξ = 1-3 is about 1.8× larger and the energy about 1.8×. μ also rises, from 9.7 to 22 at φ = 0.
  - Reading: W fails indirectly. The large horizontal scales (ξ ≪ 1, wall-attached, the "inactive" motion of a real log layer, which is set by δ) feed the stress-carrying scales, presumably through the distant triads in the noise F. In a real log layer the stress does not depend on δ/y, so the model's coupling of active to inactive motion is too strong. This is a second named failure, beside A6′.
  - Owed for a‴ (lessons.md rule): measure the ξ_min dependence on the a‴ smoke state before any freeze. If it persists with the full memory, the distant-triad noise is the next assumption to examine on paper.

## 2026-12-15 01:17 UTC: judge on 9.7-9.8: UNSOUND (judge/lra_t_9_8_derivation.md)
- The equations and code are consistent with 9.2-9.3. Ten findings follow.
  - Two simplifications are unlisted: the shear weight and the advection phase in the response.
  - The window failure (+31%) is missing from 9.7 and 9.8.
  - The smoke printed E, which leaks κ through I/E.
  - The owed items lack thresholds.
  - The a″ limit and conservation are not code-checked.
  - The validity rules need g-solve criteria.
  - The K_o item rests on an unread paper.
- Action now: fp67 prints E only with SHOWE=1. The two helper smokes were restarted without E. Disclosure: the local smoke (stopped at iteration 4, not converged) printed E = 1.28-1.31, and that is seen.
- 9.9 answers the findings on paper before any freeze.
- 01:20 UTC: size of the shear weight (judge finding 1; fp69_shear_weight_diag.log; at the coarse a″ state, R fixed).
  - Σ_q b_k(q) = −1.6 to −2.5, against Σ a_k = 7.7 to 9.5.
  - At s → ∞, the shear weight lowers η by 1-2.6% (−0.3 of 31.6 at φ = 0; −0.01 at φ = π/2). The half-lives are unchanged to three digits.
  - θ(with)/θ(without): median 1.003, 5-95% range 1.000-1.004.
  - It is small, but exact under A1 and cheap, so it is included in the a‴ response rather than listed as a shortcut (lessons rule: measured, then removed).
- Finding 2 on paper: the advection phase in rival (a)'s C, e^{+i q_x U(y) τ′}, converts the Eulerian two-time covariance to the label frame of the particle at y. Under A6, Q is defined in that label frame (g R), so there is no residual phase. The shear distortion of mode q over the memory time is part of A6 (scalar memory). DERIV 9.9 states this.
- 01:27 UTC: fp72 (A6 size test, operator response with the shear weight, at the a″ R with the a‴ g; helper, branch claude/diag-fp72 at 6c50ccb).
  - The operator response diverges: m reaches 1e22 by τ = 2 at every angle. Before that, at τ = 0.25, m = 0.77-0.81 against g = 0.83-0.88.
  - This is the 8.10 A1 failure again: with the shear weight in X, the operator S1 grows without bound (rival a, fp55: 4.6e27). So the gate cannot be evaluated against this fuller version, which is ill-posed under A1.
  - The scalar projection of the shear weight is well-defined and small (fp69: 1%).
  - Next: fp72 with SHEARW=0 (the operator S1 without the shear weight; bounded in fp55) measures A6 for the remaining part.
- 01:29 UTC: three results.
  - **fp70 (code check, finding 6):** transfer_mem with g = exp(−μs) reproduces transfer_a6 within 0.4-1.0% in N and 0.9-1.6% in Gam, which is the angle-interpolation level. T/noise is −0.00601 against −0.00612: they agree within 1.1e-4, which passes the 1e-3 gate. The NTI = 4 refinement check is still owed.
  - **fp72 with SHEARW = 0:** the operator response still diverges (m ~ 5e22 by τ = 2). At τ = 0.25, m = 0.78-0.80 against g = 0.83-0.88.
  - **fp74 (the reason):** at the a″ state, in the reduced basis:
    - L + G7 alone has max Re eig +0.65 (θ = 0) and +0.82 (π/2);
    - the S1 operator at τ → ∞ has 2-3 of 29 eigenvalues with Re > 0 (up to +12), against a most negative of −173-185;
    - L + G7 + S1: max Re +9 to +13.
  - So the operator response, the "fuller version" of A6, is ill-posed on this grid even without the shear weight. A6's size cannot be measured against it. A6 is a closure choice that makes the one-time problem well-posed, as the 9.5 cut was a closure choice and not numerics. DERIV 9.10 records this; lessons.md gets the clause.
- 01:38 UTC: ximax60 pass (helper, branch claude/frozen-run-ximax60 at 43d049b). It stopped at the 80-iteration cap with dr 1.4e-4 and dmu 1.8e-4: valid under rule 1 (dr < 1e-3), but it did not reach the 1e-5 stop. B −0.78, min eig −1e-15, T/noise −0.0095, sink/noise −0.017. The helper disclosed PYTHONUNBUFFERED=1 (output flushing only). **κ = 1.6387** (I_window 2.683, I_A7 0.0019): +11% against coarse when ξ_max goes from 30 to 60. The window dependence is now measured at both ends: ξ_min +31%, ξ_max +11%.
- 01:53 UTC: cs015 pass (helper, branch claude/frozen-run-cs015 at 357d2a8; a container restart killed the first attempt at iteration 54, and it was rerun from scratch) converged in 71 iterations: dr 7e-6, B −0.62, min eig −8e-16, T/noise −0.0099, sink/noise −0.024. Valid. **κ = 1.6637**. C_s 0.256 → 0.195 → 0.15 gives κ 1.471 → 1.568 → 1.664. All runs except the fine pass are now in.
- 02:03 UTC: fp70 PASS. With the angle tables refined 4×, the N and Gam differences drop from 0.4-1.6% to 0.03-0.13%, and T/noise agrees exactly (−0.00612). transfer_mem is correct in the a″ limit.
- 02:03 UTC: a‴ coarse smoke (screen-grade; helper, branch claude/smoke-a3-coarse at ac41cf2; SHEAR=1, code 03fd7d4) converged in 36 iterations: dr 9.3e-6, B −0.50, min eig −1e-15, T/noise −0.013, sink/noise −0.013. Every iteration's g solve converged, and g(s_max) = 0. It meets the a‴ rule 1.
  - The g half-lives are 2.4-2.7, against 0.53-0.69 at the a″ state: the memory is longer again at the a‴ fixed point.
  - A7 share of η(∞): 0.2-0.4%, below the 1% A7′ bound (F5).
  - fp71 (angle interpolation) is running on this state.
- 02:12 UTC: the a‴ pre-freeze gates (9.9 F5), all on the screen-grade smoke states, with κ, I and E not printed:
  - **W:** a‴ ξ_min 0.003 smoke (helper, branch claude/frozen-run-alts at b5ff928) converged in 40 iterations: dr 8e-6, B −0.55, T/noise −0.012; valid. fp73: ρ_W = I(0.003)/I(0.01) = **0.927**, within 10%. For a″ the same ratio was 1.73. With the closure's own memory, the large-scale window coupling almost disappears; the sign is reversed and the size is 7%. ρ_W is SEEN.
  - **fp71:** θ with g tables at 16 against 8 angles: median change 1.6e-4, 95th percentile 2.3e-3; within 2%.
  - **A7′ bound:** A7 share of η(∞) is 0.20-0.39%, within 1%.
  - Shear weight: included (fp69). A6: a declared closure choice (9.10).
  - All gates pass. Next: the frozen prediction 9.11, then the judge.

## 2026-12-15 02:37 UTC: owner decision on the a‴ gate: option C
- The original A6 gate stands: a‴ is not frozen, and A6 goes to paper (9.12). 9.10's reclassification is withdrawn as a basis for a freeze.
- One SKETCH (screen-grade, never a result or evidence, never on the scoreboard): fp63 κ of states_a6/smoke_a3_coarse.npz. The reading below is written down before the number is computed:
  - κ ≤ 0.6: the long memory moves κ most of the way to the band. The well-posed matrix memory is the main path.
  - 0.6 < κ < 1.2: a partial effect. The memory work continues, but another named cause (W, A7, A1) needs paper in parallel.
  - κ ≥ 1.2: the memory is not the main cause, despite the 5× θ. Go back to the assumption ledger before any memory work.
- 02:38 UTC: SKETCH result (screen-grade; sketch_a3_kappa.txt). The a‴ coarse smoke gives κ ≈ 0.340 (I_window 0.114, I_A7 0.0017), against 1.47 for a″.
  - Deviation, disclosed: the single command also evaluated the ξ_min = 0.003 smoke (κ ≈ 0.327). One number was planned; two were computed.
  - Reading, by the rule written at 02:37: κ ≤ 0.6, so the long memory moves κ most of the way. The well-posed matrix memory is the main path.
  - The value sits about 8% below the band's lower edge (0.37). That is not a pass and not a claim: the setting is a single coarse grid, A6 was declared after its gate failed, and there is no fine pass.
  - This number may not appear on the scoreboard, in a result or as evidence. It sets the priority of the paper work, nothing else.
- 02:45 UTC: fp76 (A6 to paper, step 1; a numerics diagnostic).
  - Every growing direction of the operator response sits at the lower window edge.
  - L + G7 alone: the growing eigenvector peaks at ξ = ξ_min at every n (24-48), with no grid-scale content (share 0.00). It holds 63-87% of its amplitude below 3 ξ_min. Its rate scales like the local shear 1/ξ_min: +0.17, +0.65, +2.6 at ξ_min = 0.03, 0.01, 0.003 (θ = 0).
  - S1(∞): the positive eigenvalues (+12, +6 at θ = 0; +9, +7 at π/2) also peak at ξ = 0.01-0.013, and are smooth. The interior S1 directions damp or are near-neutral.
  - Reading: the ill-posedness of the fuller A6 version is an edge effect of the window W, at the cut where the local shear is 1/ξ_min. It is not interior physics and not the grid scale. Its rate diverges as ξ_min → 0, which is the A1 regime of 8.10 (Sτ ≫ 1 at the bottom of the table).
  - DERIV 9.12 records the consequence and the paper plan.

## 2026-12-15 03:16 UTC: A6 gate at the a‴ state: not evaluable; a‴ blocked
- The judge ruled 9.12 step 3 UNSOUND (judge/lra_t_9_12_step3.md). The clip deletes transient growth, which is what
  A6 is suspected of dropping, so candidate (c) is withdrawn.
- The original 9.9 F5 measurement was then run at the a‴ smoke state: fp72 with TMAX = 20, at NSTEP 4000 and 8000.
  - The operator response diverges at every angle; both steps agree.
  - Before the divergence (τ ≤ 0.5), m is within 1.3% of g. This is information, not a gate.
- No well-posed fuller version of A6 exists so far, so a‴ cannot be frozen under the owner's rule. Owner asked.

## 2026-12-15 03:21 UTC: edge growth of L + G7 is a boundary-flux defect of the A7 operator (fp77); 9.13 freeze held
- The rule was stated before the run, and all three criteria hold.
  - L alone does not grow.
  - The A7 block injects energy at ξ_min at a rate ∝ 1/ξ_min.
  - The zero-flux (SBP) form removes all growth.
- G7 is in every a″/a‴ solve. The 9.13 freeze is held until the S1 edge growth is checked for the same cause.

## 2026-12-15: S1 growth is mostly edge (∝ 1/ξ_min) plus one interior direction (fp78: INTERIOR by rule)
- The next paper step is the zero-flux form of S1 from its energy identity. The interior direction is a separate
  question.
- The 9.13 freeze stays on hold.

## 2026-12-15 03:18 UTC (recorded at 03:25): owner decision, freeze a‴ with A6 untested, fix the edge in parallel
- The owner chose "Freeze + fix edge" over "fix edge first" and "beyond second order".
- After it:
  - fp77/fp78 found the edge growth to be an operator defect (G7 certainly; S1 mostly).
  - The judge showed that the a‴ runs could only confirm the seen sketch (judge/lra_t_9_13_freeze.md, finding 1).
- So the a‴ run programme is not launched, and a‴ is set aside without a verdict (DERIV 9.13 answers). The edge
  work continues as rival a⁗.

## 2026-12-15: SKETCH fp79 (screen-grade): adjoint derivatives in S1 do not remove its edge growth
- The edge growth stays in all three variants:
  - left adjoint: hundreds to over 1000;
  - right adjoint: up to about 2500;
  - both: 8-29, against 9-38 for the committed form.
- So unlike G7, the S1 edge growth is not a one-sided outer derivative. The candidates left are:
  - the Neumann pressure row at a boundary that is not a wall;
  - the truncation itself, with legs below ξ_min missing (the A1 / Sτ ≫ 1 reading of 9.12 step 1).
- The shear-weight term is not the cause: fp76 (ii) without it showed the same +12.
- Next on paper: the energy identity of the continuous S1 on a half-line closed at ξ_min, listing its boundary
  terms. Then each term is tested separately.

## 2026-12-15: fp80: the S1 edge growth vanishes under refinement (UNCLEAR by rule; sign change)
- The S1(∞) edge eigenvalue is +12 at n = 32, −30 to −35 at n = 48 and −41 to −47 at n = 64. No direction grows at
  n ≥ 48.
- The background is interpolated, and the edge is not yet converged.
- Next: step 5, the A6 gate on a resolved edge with the zero-flux G7, judged first.

## 2026-12-15: operator audit list (owner setting: short decisive checks first)
Each item gets an exact property, a rule written first, and a run of at most about 10 minutes.

| # | operator or assumption | exact property to check | status |
|---|---|---|---|
| 1 | A7 (G7) | energy form ≤ 0; consistent at the edges | done: fp77 defect, fp82 SBP4 fix |
| 2 | S1, lower edge | no growth under refinement | fp80: vanishes at n ≥ 48 (interpolated R); fp84: the same at ξ_min 0.003, n ≥ 56 |
| 3 | S1, interior direction | +2.0 at ξ ≈ 0.84 (fp78, ξ_min 0.003): physical backscatter or numerics? converges with n? | fp84: NUMERICAL. The interior max Re goes +0.68/+1.99 → −0.37/−0.23 → −0.33/−0.22 at n = 37/56/74. The edge growth also vanishes at this window (+38 → −97 → −127), confirming fp80 at a second ξ_min |
| 4 | Leray projector P (smooth, weighted) at the edges | W-self-adjoint (an orthogonal projector in the energy norm), P² = P | on paper: the smooth weighted projector S Sl is W-orthogonal by construction (Sl = (S^H W S)^-1 S^H W). The defect is the collocation ops.P inside L (fp83); the fix is the Galerkin form Sl A S, exact by algebra |
| 5 | L energy form | it is pure lift-up (∫ Re f* L f = −Re ∫ (1/ξ) f_u* f_v), with no edge residue | fp83: DEFECT by rule (minor). The residue is 0.77% → 0.47% → 0.34% of the lift-up form at n = 32/48/64 for θ ≠ π/2 (zero at θ = π/2), at the lower edge (ξ 0.013-0.017), converging slowly (~ n^-1.2). Advection is exact (1e-15). L alone does not grow (fp77). The source is the collocation pressure projector at the edge; owed: use the W-orthogonal smooth projector in L |
| 6 | transfer T and noise F at both edges | each triad conserves energy on the refined grid; T/noise is a resolution check | fp85: DEFECT by rule (minor). Single-triad imbalance on the closed window (members at \|p\| 0.3-3): 0.23-0.67% at n = 32, 0.24-0.44% at 48, 0.11-0.20% at 64, falling but above 1e-3; \|p\| 0.7 not monotone (2e-6, then 4.4e-3, then 2.0e-3). fp49 (HalfLine) had 1e-6 at n = 40. Location tests (each with its rule written before the run), all negative: the cut below ξ_min (c1 continuation: same residuals); the non-SBP derivative (SBP4 D and weights: worse, 0.4-0.8% at n = 64); flux through the window ends (tapered background: same). Remaining reading: the vertex is not in skew-symmetric (split) form, so the discrete product rule fails, converging ~ n^-2.5. Fix if needed: the split form. Not a growth source; far inside the 5% T/noise rule |
| 7 | A6Modes background at |q| ≠ 1 (below = "zero", tail above) | modes scaled outside the window: the energy share lost, against refinement | open |
| 8 | Lyapunov fixed point at n = 32 vs 48 | the fixed point itself converges in n (a κ-free quantity, e.g. a normalised energy profile shape) | open |

## 2026-12-15: exact checkpoint and resume in fp67 (CKPT=1, RESUME=1)
- The checkpoint holds r, gtab, the iteration counter and the Anderson history after each iteration.
- Test (fp67_ckpt_check.log): 4 iterations straight, against 2 iterations then a resume to 4. The final r and gtab
  are bit-identical (max difference 0.0) and the iteration lines match.
- So a frozen a⁗ run may resume after a container restart with no change to its result. This is to be stated in the
  a⁗ freeze; it does not apply to the a″ runs (fp62).

- 2026-12-15 04:38 UTC, fp88 (A7′ size, 9.13 finding 6). Fuller version: the sub-table bands respond with their own
  Kolmogorov memory. Result: θ is 0.5-2.3% too small under A7′ (τ_c bracketed ×3), and ∫g is 0.2-0.9% too small.
  So A7′ stays declared with this size; it is under the 10% threshold. To be repeated on the a⁗ n48 smoke state
  before the freeze. Logs: fp88_a7prime_size{,_tcf3,_tcf033,_ximin003}.log.

- 2026-12-15 05:05 UTC, resume backbone (owner decision ~04:45 UTC: "implement the architecture … to continue from
  checkpoints"). Pieces:
  - exact checkpoints in fp62 (new), fp67 (existing) and fp81 (new, per angle);
  - one idempotent launcher, tools/run_resumable.sh;
  - a watch loop plus a check-in calling it after restarts;
  - the rule in CLAUDE.md, orchestration.md, lessons.md and the skills.
  run_resumable_check.log: a kill -9 mid-run, then a relaunch, is bit-identical to the uninterrupted run for all three
  solvers.
- 2026-12-15, fp81 n48 s4000 (first of the three step-5′ runs; the reading waits for n64 s4000 and s8000):
  - bounded: max m 1.0022 ≤ 1.01, |m(20)| 2.3e-3 ≤ 1e-2;
  - ∫m/∫g = 1.09 (φ = 0) to 1.37 (φ = π/2): the operator memory is longer than the scalar g.
  - If n64 confirms this within 2%, step 5′ takes the "bounded and >10%" branch: A6 to paper, with a well-posed
    fuller version now in hand.

- 2026-12-15 05:09 UTC, step 5′ reading so far (fp81 logs n48 s4000, n64 s4000, n64 s8000; all at the a‴ coarse
  state interpolated, SBP4 A7):
  - evaluable in every run: max m 1.0022, |m(20)| ≤ 2.5e-3;
  - time step: n64 s4000 equals s8000 to every printed digit;
  - grid: |r64/r48 − 1| = 3.0%, 2.7%, 2.1% at φ = 0, 0.39, 0.79 (> 2%), and 1.1% and 0.95% at 1.18 and π/2.
  - So, by the rule, n = 80 runs once (launched here through tools/run_resumable.sh, NWORK 3).
  - r = ∫m/∫g at n64 is 1.12-1.38: the operator memory is longer than g at every angle.
- **Split check, rule written before the run (fp81 LIFTUP=0, n48 s4000).** The response is recomputed with the
  lift-up term −U′v e_1 removed from L, keeping mean advection, S1 and A7; the default path is unchanged (checked).
  Reading at φ = π/2, where r_full(n48) = 1.366:
  - r_noLU − 1 ≤ 0.122 (a third of 0.366): the longer memory there is mainly lift-up, i.e. shear re-feeding the
    streak, which the scalar g (eddy damping only) cannot carry;
  - r_noLU − 1 ≥ 0.244: mainly the spread of damping rates (the Jensen gap: an average of exponentials outlives the
    exponential of the average rate);
  - otherwise mixed.
  The same three numbers are reported at φ = 0 (r_full 1.087). Screen-grade diagnostic; it is not evidence for a law.

- 2026-12-15 05:18 UTC, split check read (fp81_a6_gate_resolved_n48_s4000_noliftup.log, helper, 6c89a78).
  - At φ = π/2: r_noLU − 1 = 0.259 ≥ 0.244, so by the rule as written the longer operator memory there is mainly
    "not lift-up" (the rule's label "spread of damping rates" overreached; see the correction below). Lift-up adds the other 0.107 (29%): it keeps m ≈ 1 at early times
    (m(0.25) = 1.000 with lift-up, 0.987 without; g 0.986).
  - At φ = 0: r_noLU = 1.096 against r_full 1.087, so lift-up plays no part.
  - Reading: without lift-up, m and g share the initial slope at every angle and separate later. [Corrected 05:24,
    judge 9.17: what remains is "not lift-up". It mixes rate spread, non-normal and non-commuting parts, differential
    advection and the projection, and their shares are not measured. "Biased short by construction" is withdrawn.]
    Paper: DERIV 9.17 and its answers.

- 2026-12-15 05:26 UTC, events and new screens.
  - Container restart at 05:16:52 killed the fp81 n80 run before any angle was saved. It was relaunched through the
    launcher (fresh, 05:25). More scheduled check-ins were added so that every wake calls the launcher.
  - A6‴ screen (fp81 WEIGHT=P, n48 s4000, helper; default checked unchanged): the response memory weighted by the
    projector P (m^G) against the energy-weighted m. It reports ∫m^G/∫m per angle. This is information only: the A6‴
    gate (10%) is applied on the a⁵ state (9.17 answers, item 3), not here.
- 05:28 UTC: the NSTEP=1000 check at n48 agrees with NSTEP=4000 to every printed digit of ∫m/∫g
  (fp81_a6_gate_resolved_n48_s1000.log), so a5 uses NSTEP5 = 1000 (TMAX5 = 20). The a5 resume is bit-identical
  (run_resumable_check.log). a5 smokes (screen-grade; they print no κ, I, P_tot or E) are launched on helpers:
  - n48 on [0.01, 30];
  - n56 on [0.003, 30].

## 05:41 UTC: fp89, the A6″/A6‴ measuring script (code test only; screen-grade, decides nothing)
- fp89_a6pp_gate.py measures, on one solved state:
  - A6‴: ∫m^G/∫m per angle;
  - A6″: Reading A of 9.18 answers item 5, the operator triad (shared T) against the a⁵ closure as solved, per angle;
  - phase 0: an fp49-type energy residual for one triad, with operator legs and with scalar legs.
- opmem.operator_memory gains keep= (returns m^G and the reduced propagators). The default path is untouched (keep=None
  returns before any new line).
- Code tests on the n32 a‴ smoke state (NR 6, NPSI 4; not a deciding state):
  - The scalar legs through the τ quadrature reproduce the closure (sn/sc): 1e-4 at TMAX5 20 with NTAU 24.
  - Energy residual per triad at n32: operator legs 2.1e-3, scalar legs −9.6e-4. Both are of grid size, and neither
    changes from NTAU 24 to 48 (spatial, as in fp49). To be re-measured at the deciding n.
  - At TMAX5 20 the n32 response grows without bound (expected: n32 is below the n ≥ 48 the edge needs, fp80). Those
    A6″ numbers are meaningless.
- Cost: triad_ops takes 17 ms per τ node at n48 and 61 ms at n80. Phase 2 is about NTAU × the scalar transfer: about
  40 min per angle at n48 (NTAU 48, NR 96) and about 2.5 h per angle at n80.
- Memory: memory.transfer_mem caches every mode, about 2 GB per worker at n48 and 5.6 GB at n80. fp89 empties its own
  cache node by node. The a⁵ frozen runs at n80 will need this fix in transfer_mem, behind no option change, with
  bit-identical output to be shown.
- 05:41 UTC: transfer_mem now frees the modes of earlier quadrature nodes. The arithmetic is unchanged: N and Γ are
  bit-identical to the old code (np.array_equal) at θ = 0 and 0.7 on the n32 smoke state. Peak memory per worker is now
  O(1) modes instead of all of them (about 5.6 GB at n80 before).

## 05:42 UTC: A6‴ screen (fp81 WEIGHT=P, n48 s4000, helper "alt" d483b8e; information only, screen-grade)
- Background: the n32 a‴ smoke interpolated to n48, the same as fp81_a6_gate_resolved_n48_s4000.log. This is not an
  a⁵ state.
- m^G, the R-independent response projection (9.17 answers item 3), against m, the R-weighted projection:

  | φ | ∫m^G/∫g | ∫m/∫g | ∫m^G/∫m |
  |---|---|---|---|
  | 0 | 1.293 | 1.087 | 1.19 |
  | 0.39 | 1.311 | 1.109 | 1.18 |
  | 0.79 | 1.361 | 1.170 | 1.16 |
  | 1.18 | 1.422 | 1.247 | 1.14 |
  | π/2 | 1.447 | 1.366 | 1.06 |

  - m^G starts lower (0.971 against 0.984 at τ 0.25) and decays more slowly (half-life 2.9-3.6 against 2.4-3.5).
  - Bounded: max m^G 1.000, |m^G(20)| ≤ 4.0e-3.
- Reading, against the threshold of 9.17 answers item 3: on this background the FDT-type identification would be off
  by 6-19%, above 10% at four of the five distinct angles.
- If the same holds on the a⁵ state (measured there by fp89 phase 1), a⁵ needs two memories: m for the correlation and
  m^G for the response. That is a paper change to 9.17 before any freeze. It is not acted on until the a⁵ state is in.

## 06:02 UTC: fp90, the three-weight energy identity (9.19 answers item 2; the check the judge said was owed)
- Setup: Q = m R, G = m^G P with m^G = m^0.7 (so Q ≠ G R). One triad, six ordered rates, 48 physical τ nodes. Each
  response component is switched on alone, then all together. The background is the n32 a‴ smoke, interpolated to the
  grid as in fp81.
- Residual / scale for k-, p- and q-response and for all three together:
  - n32: −1.0e-3, +7.2e-4, +6.0e-5, −9.7e-4;
  - n48: +9.5e-4, +1.4e-3, +1.5e-3, +4.0e-3;
  - n64: +4.1e-4, +7.4e-4, +5.6e-4, +1.7e-3.
- The single-memory closure (GAM 1) gives the same numbers to two digits: n48 total +4.1e-3, n64 +1.7e-3 (logs _gam1).
- Reading: each component conserves energy to the closure's existing spatial residual, which falls from n48 to n64. The
  three-weight assignment adds no error of its own. The judge's owed numerical check is done.
- The grid residual itself (about 2e-3 at n64) belongs to the wall closure, single or two memories alike. It is named
  here and not chased now.

## 06:04 UTC: a⁶ code (9.19 two memories) behind MEMFORM=operator2; built ahead, not run on a deciding grid
- New code:
  - memory.transfer_mem2: three triad weights θ_k (noise) and θ_y (damping, response at y);
  - fp67 MEMFORM=operator2: m and m^G from one propagator, the m^G table in the run, checkpoint and state files, prints
    for m^G validity and ∫m^G/∫m, θ_k minimum at the transfer nodes;
  - opmem.theta_min with mGtab=.
- Checks:
  - transfer_mem2 with m^G = m equals transfer_mem to 4e-16 (θ = 0, 0.7, n32);
  - the a⁗ and a⁵ paths are bit-identical to commit 5671bed: fp67 n24, 2 its, every npz key array_equal;
  - a⁶ n24 smoke (TMAX5 4, NSTEP5 100): iteration 0 bounded (max m, m^G 1.000; ∫m^G/∫m 1.035-1.067; θ_k min +7e-4);
    iteration 1 unbounded (m^G 46) and θ_k < 0, so it would be flagged INVALID. n24 is below the n ≥ 48 the edge needs
    (fp80), the same as the a⁵ n24 test. Decides nothing.
- a⁶ runs only if A6‴ > 10% on the a⁵ state (9.19 plan).

## 06:05 UTC: step 5′ decided (DERIV 9.12 step 5′ READING)
- n80 against n64 agrees within 1.1% at every angle, so n80 decides.
- r − 1 = 0.13-0.39 on n80, beyond 10% at every angle. Branch "bounded and beyond 10%": A6 goes to paper, and a⁗ is
  not frozen.
- The a⁵ (and a⁶) deciding grid is n80.
- Cost at n80: triad_ops takes 61 ms per call (fp89 note); transfer_mem now frees modes, about 0.5 GB per worker
  instead of 5.6.

## 06:06 UTC: a⁵ smokes interim (helpers, n48 and n56@0.003; screen-grade), audit item 8, a⁵ n64 launch
- a⁵ n48 smoke (helper fine2, 5 its) and n56@0.003 (helper cs0195, 3 its):
  - bounded, max m ≤ 1.0067;
  - θ_min (S1 nodes) +7.7e-4 and +2.4e-4;
  - dr falling from 0.36 to 0.065.
  - **Flag against a⁵ rule 1: |m(TMAX5 = 20)| = 1.4-1.5e-2, above 1e-2.** The a⁵ memory is longer (∫m 3.6-5.7) than
    the a‴ g, so TMAX5 = 20 is too short for a⁵. The window must grow (TMAX5 40, NSTEP5 2000, the same step 0.02) before
    any a⁵ freeze. This is an amendment to 9.17 answers item 4, owed with the freeze entry.
- Audit item 8 (fp87, a⁗ n32 against n48, both converged smokes): the max shape difference is 0.275 at ξ = 8.2, a
  DEFECT against the 0.02 rule.
  - This fits n32 being under-resolved (fp80; step 5′ decided n80).
  - The difference sits in the outer window, not at the edge, so shape convergence has to be shown at n48 against
    n64/n80 on the rival that is frozen. fp87 takes any two states.
- Launched locally through the launcher: a⁵ smoke n64, TMAX5 40, NSTEP5 2000, settings as helper fine2 otherwise,
  log fp67_smoke_a5_n64_t40.log. It gives the tail at a longer window and the n48→n64 shape (item 8) on a⁵.
- tools/run_resumable.sh: the provenance env list now includes MEMFORM, TMAX5, NSTEP5, LIFTUP, WEIGHT, NTAU, ANGLES,
  XMAX and others. The a⁵ helper logs lack MEMFORM in their first line; their outputs ("operator memory") show it was
  set.
- 06:35 UTC: a⁵ n64 at TMAX5 40 (local; resumed from its checkpoint after a container restart, launcher "resume").
  - Iteration 1: |m(40)| ≤ 5.1e-4, within the 1e-2 rule. The tail flag of the TMAX5 = 20 smokes is gone at the longer
    window.
  - max m 1.0011; θ_min +8.3e-4 (S1 nodes) and +8.1e-4 (transfer nodes).
  - Screen-grade.
- 06:42 UTC: fp89 handles a⁶ states. A bug was caught by its own sn/sc check on a synthetic a⁶ state (m^G = m^0.7): the
  damping used G_k† and must use Q_k† = (m_k R_k)†, the correlation leg of k (9.19). The two forms are the same when
  Q = G R, as in a⁵ and the operator triad. After the fix:
  - sn/sc is 1e-4 for damping and F on both a⁵ and a⁶ test states;
  - the scalar-leg energy residual is −9.7e-4, matching fp90.

### 07:10 UTC, 2026-12-15: a⁵ smokes, interim reading (screen-grade, no κ)
- n48 at TMAX5 20 (16 its) and at TMAX5 40 (10 its) give the same dr and T/noise to three digits at every
  iteration: the memory tail beyond τ = 20 does not move the iteration. TMAX5 40 is kept because the tail rule
  |m(TMAX5)| ≤ 1e-2 needs it, not because the answer depends on it.
- T/noise starts at +0.04 to +0.07 and falls to within ±0.005 by it 9-15 on every grid seen (n48, n56@0.003): the
  energy rule [−0.05, 0.01] is met near convergence, not at the start.
- Watch: n48 TMAX5 20 has dr 7.0e-3, 6.5e-3, 6.7e-3 at its 13-15. If dr stalls above 1e-3 the run is not valid by
  rule 1; no change of rule is made after the fact.
- Cost: n80 takes about 23 min per iteration on 4 cores (n64 13-25 min, n48 6 min). A converged n80 run is of the
  order of 10 h, so the seven-run frozen table needs helpers or more cores.

### 08:30 UTC, 2026-12-15: check-in (screen-grade, no κ)
- a⁵ n48 TMAX5 20 (helper fine2): dr 1.96e-4 at it 30; the plateau near 7e-3 at its 13-19 was passed, no stall.
  T/noise −0.010, inside [−0.05, 0.01].
- a⁵ n48 TMAX5 40 it 19 dr 6.4e-3; n56@0.003 it 20 dr 4.2e-3; n80 it 3 dr 0.108; n64 (local) it 5 dr 0.057, resumed
  twice by the launcher after restarts.
- a⁗ n56@0.003 converged (59 its, helper branch claude/frozen-run-ximax60 at 8c45dda); that helper now runs the first
  a⁶ smoke (MEMFORM=operator2, n48, TMAX5 40) as a hedge for gate G1.
- Baseline: verification merged; Result 113 (fixes and re-scoring) frozen at b2a3b96 after two GATEs
  (judge/R113_gate_1.md FAIL, R113_gate_2.md PASS WITH CONDITIONS C1-C8, adopted verbatim); the helper is implementing.

### 09:16 UTC, 2026-12-15: hand-over of the n64 run; fp89 on the converged a⁵ n48 state (screen)
- The local container restarts about every 45 min and the n64 a⁵ run stayed at it 5 between check-ins: stopped here
  and handed to the helper on branch claude/frozen-run-fine2 (OUT smoke_a5_n64_t40h), whose n48 TMAX5 20 run is
  converged (dr 4e-5 at it 36; state copied to states_a6/smoke_a5_n48_run.npz).
- Local job now, restart-safe by per-angle checkpoints: fp89 on that n48 state (TMAX5 40, NSTEP5 2000), the sizes of
  A6‴ (phase 1) and A6″ (phase 2). Screen only: the deciding grid for gates G1 and G2 is n80. Relaunch line:
  STATE=states_a6/smoke_a5_n48_run.npz TMAX5=40 NSTEP5=2000 NWORK=4 CKPTDIR=states_a6/fp89_ckpt_a5n48
  ../../../tools/run_resumable.sh fp89_a5_n48 fp89_a5_n48.log 'states_a6/fp89_ckpt_a5n48/*.npz' --
  ../../../.venv/bin/python fp89_a6pp_gate.py

### 10:00 UTC, 2026-12-15: fp89 phase 1 on the converged a⁵ n48 state (screen; deciding grid is n80)
- A6‴ size, ∫m^G/∫m − 1 at φ = 0, π/8, π/4, 3π/8, π/2: +0.102, +0.095, +0.072, +0.040, −0.061. On the a‴ background
  the same ratios were +0.19 to +0.06: self-consistency in the a⁵ solve roughly halves the difference, and at π/2 the
  sign reverses. Against the 10% rule of gate G1 the n48 reading is marginal (0.102 at φ = 0, the other angles
  inside). No reading of the gate is taken from n48; the rule is applied once, on the n80 state, as written in 9.20.
- Because the value sits on the threshold, both branches are being prepared: the a⁵ runs continue and the a⁶ smoke
  (n48) is running on a helper. No change to the threshold.
- Phase 0: one-triad energy residual 3.5e-3 (operator legs), 3.7e-3 (scalar legs). Phase 2 (A6″) is running.

### 10:45 UTC, 2026-12-15: fp89 phase 2 moved to a helper
- Phase 2 of fp89 at n48 with TMAX5 40 takes more than 45 min per angle, longer than this container stays up, so no
  phase 2 checkpoint was ever written here in 85 min. Stopped locally; the helper on branch claude/frozen-run-alt
  runs it (log fp89_a5_n48h.log). Phase 1 here is complete (fp89_a5_n48.log).
- Mistake recorded: commit e12f789 included eight phase-1 checkpoint files (62 MB each). Untracked in 6331767 and
  ignored (fp89_ckpt_*/); they remain in history. No history rewrite without the owner's decision.
- Local work from here is limited to jobs of a few minutes (paper, reading logs, short checks).

### 11:56 UTC, 2026-12-15: history rewritten to remove the checkpoint files (owner's decision)
- The six commits from the one that added the fp89 checkpoint files were rewritten without them (same trees
  otherwise, same messages and dates). Old → new: e12f789 → a991d95, 6331767 → aa55598, 0be78bc → 6abfb5c,
  6d10a22 → b75a50b, 73075c5 → 841fbd2, 227ba8b → 3bb84a9. References to the old SHAs in earlier notes, in
  RESTART.md and in messages mean the new ones.
- Branches that had merged the old commits (claude/frozen-run-alt, claude/baseline-verification) are asked to apply
  the same rewrite before anything from them is merged.

### 12:11 UTC, 2026-12-15: a⁶ against a⁵ on n48 (screen, shape only, no κ)
- a⁶ smoke n48 TMAX5 40 (helper branch claude/frozen-run-ximax60): it 30, dr 1.3e-4, bounded (max m 1.004,
  max m^G 1.000, tails 1e-4, θ_min +7.6e-4 at the transfer nodes). In its own self-consistent state
  ∫m^G/∫m − 1 = +0.094, +0.087, +0.069, +0.044, −0.058: the same size as on the a⁵ state (+0.102 … −0.061).
- Shape difference (fp87's measure, max abs difference of the normalised energy profiles, same n48 grid):
  a⁵ against a⁶ 0.0029 (at ξ = 0.42); a⁗ against a⁵ 0.032 (at the inner edge, ξ = 0.012).
  Reading: replacing the scalar memory by the operator-projected one (A6, a⁗ → a⁵) moves the profile ten times more
  than giving the response its own memory (A6‴, a⁵ → a⁶). The branch that gate G1 selects is not expected to matter
  much for the answer; the gate is still read once on n80 and its rule is unchanged.
- a⁵ n56@0.003 (near-wall variant) converged (dr 6e-5 at it 48); a″ fine pass at dr 7.7e-4 (it 49).

### 12:53 UTC, 2026-12-15: G4-type screen on a⁵ (screen; G4 itself is read on n80)
- fp73 on the two converged a⁵ states at TMAX5 20 (n48 on [0.01, 30], n56 on [0.003, 30]): ρ_W = 1.0152, within
  10%. Prints only the ratio. The two states differ in grid as well as window, so this mixes both effects; it
  agrees with the step-5′ finding that the inner window edge is not where the a⁵ answer is decided.

## a″ formal verdict (DERIVATION 9.6, fp65), 2026-12-15 14:10 UTC
- The fine pass (n40) finished on its helper: exit 0, 64 iterations, never resumed from a checkpoint (claude/frozen-run-fine, 9baa6cf).
- **Disclosed deviation:**
  - The frozen fp65_verdict.py could not parse the n40 log, because its iteration record wraps onto a second line.
  - Rule 1 now joins each record with its continuation line. Parsing only; no rule or threshold changed.
- **Rule 1:** all seven runs VALID.
- **Rule 2:** coarse κ 1.4706, fine κ 1.4306, Δ 2.80% > 2%.
- **Headline under rule 7: UNCONVERGED.** This is the frozen verdict, and it is reported as is.
- Context, not a verdict: every valid state gives κ 1.43–1.93, against the band [0.37, 0.43]. That is about 3.5–4.5× too high, far outside the band at any grid.
- The named causes stand (A6′ memory θ about 5× too small; window W).
- a″ is closed. Rivals a⁵/a⁶ continue under 9.20.
- Log: fp65_verdict.log.

## fp89 phase 2 (A6″, Reading A) on the a⁵ n48 state, 2026-12-15 14:35 UTC (screen-grade; gate G2 is formally read on n80)
- Run: helper "alt start", claude/frozen-run-alt-clean 1fe513f. DONE exit 0, no restarts. Log: fp89_a5_n48h.log.
- Check sn/sc: 1e-4 at every angle, so the τ quadrature reproduces the scalar legs.
- **A6″, operator triad against the scalar closure, relative W-Frobenius:**
  - damp: 0.26–0.33;
  - F: 0.28–0.34.
  - The difference is largest at φ = 0 and smallest at φ = π/2.
  - Every angle is 3× the G2 limit of 10%.
- Phase 1 (A6‴) repeats the earlier reading: 0.040–0.102.
- **Reading, screen-grade:**
  - On this grid, the scalar projection A6″ that a⁵ and a⁶ share is a 30% approximation, not a 10% one.
  - A drop from 30% to under 10% between n48 and n80 is not expected: the n48 to n56 shape changes were ≤ 0.003.
  - G2 on n80 is therefore expected to fail. In that case, 9.20 freezes neither a⁵ nor a⁶, and the next rival is the two-time system, or a realisable operator Markovian closure (9.18 answers item 4).
  - The paper on that rival starts now, so that no time is lost waiting for n80.
  - The n80 runs continue: G2 is read formally on them, and G1 and G3 are read as well.

### 01:05 UTC, 2026-12-16: a⁸ not launched: its starting legs fail R5 (DERIV 9.22.9; label corrected 2026-12-16 per judge); option 2a screened by E0
- R5 (two-time kernel PSD test of the LRA operator legs Q = G R) on the a⁵ states:
  - n48: −1.70e-3 and −3.63e-2;
  - n64 (iteration 58, not converged): −1.88e-3 and −4.34e-2;
  - n80 (converged): −1.53e-3 and −4.70e-2 (φ = 0, π/2);
  - each value is stable under sampling and time-step refinement.
- Verdict, by the coordinator's rule: a⁸ is INVALID by R5 (corrected 2026-12-16: a⁸ not launched; its starting legs fail R5). Broken assumption: A2′ (FDT legs). No long a⁸ run.
- There is no STATE.md for this line under reports/turbmom_ops/lines/, so this file and DERIV carry the record.
- Option 2a chosen on paper (9.23.8). E0 (fp95) is running; it is a sketch with its rule committed before the run.

### 03:40 UTC, 2026-12-16: judge rules 9.23 UNSOUND; LRA-T benched
- Judge DERIVATION on 9.23 at 22a6bd3: UNSOUND ([report](../judge/LRA_T_9_23_derivation.md)). 2b has no prediction; the 9.23.6 D10 choices are open and would now come after R5 and E0; the trilemma is not [EXACT].
- Corrected labels: "a⁸ not launched: its starting legs fail the R5 test" (not "INVALID"); E0 is a sketch screen of 2a with a⁸ legs, not a self-consistent 2a failure. The n80 "stable under time-step refinement" wording above is withdrawn (NSTEP5 2000 only).
- Decision (coordinator, under the lesson "two failed freezes or designs in a row: stop and re-derive or close"): a⁸ not launched, 2a failed its screen, and 9.23 is UNSOUND. LRA-T is benched. The 2b draft (9.23.10, c7f0608 on claude/lrat-a7-paper) is not merged and goes to no screen. Reopening needs a new derivation that makes the D10 choices with R5/E0 listed as seen, then a judge DERIVATION.
