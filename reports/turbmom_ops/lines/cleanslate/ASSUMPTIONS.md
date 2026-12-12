# Assumption ledger of line `cleanslate`

Started 2026-12-12 by the line lead. Written on paper first, from the incompressible Navier-Stokes equations, before
reading any other line's work, the derivation log, the numbered results, the findings synthesis, the prior-art log or
the novelty register (charter isolation rule). The lead has read the turbulence literature in training; that prior is
not claimed away. It is listed here, row by row, so that each piece of it can be tested or dropped.

**Status words.** *Exact*: follows from the equations, boundary conditions and definitions with no further statement.
*Derived under conditions*: follows exactly once named earlier rows are granted. *Assumption*: an added statement
that the equations do not supply. *Premise*: an assumption about physics or numerics that this line does not try to
test (it sits below the level of the project). **Verdict** is filled only by a frozen, declared test; until then it is
*untested*. All test numbers are **screen-grade** (sketch lane). No constant from the literature is used anywhere in
this file: every number below is either derived, a declared test tolerance (marked as such), or a property of a named
committed data file.

## 0. The starting point

    ∂_t u_i + u_j ∂_j u_i = −∂_i p + ν ∂_j ∂_j u_i + f_i,     ∂_i u_i = 0,

with ρ = 1, no slip u_i = U^wall_i on solid walls, a stated inflow, outflow, periodic or far-field condition on every
other boundary, and an initial field u_i(x, 0). The problem data are: the geometry, ν, the forcing f_i (or the imposed
flow rate or pressure drop), the wall velocities, the inflow or far-field state and the initial field. Nothing else is
given.

## 1. The ledger, in the order the usual treatment adds each statement

| # | Statement (exact wording used for testing) | Where the field uses it | Status | Verdict |
|---|---|---|---|---|
| A1 | The fluid is a Newtonian, incompressible, constant-property continuum; the equations of §0 hold. | everything | premise | not tested by this line |
| A2 | For the problem data of interest a solution exists for all time, and DNS of the committed data approximates it (grid and time-step converged as their authors state). | every DNS target | premise (open mathematically in 3-D; numerically supported by each source's own resolution check) | not tested |
| A3 | **Choice of average.** The predicted object is an average ⟨·⟩ with three properties: linear; commutes with ∂_t and ∂_{x_i}; idempotent on products, ⟨⟨a⟩b⟩ = ⟨a⟩⟨b⟩. An ensemble average over a measure on initial fields has all three exactly. A time average has them only if the long-time limit exists (A5) and then ∂_t⟨·⟩ = 0. An average over homogeneous directions commutes only with derivatives along them. A spatial filter of finite width (LES) is not idempotent and does not commute with ∂ near walls. | the RANS equations | exact for ensemble averages (by definition); derived under A5 for time averages; fails for filters | — |
| A4 | **Ergodicity.** The time average at a point, the average over homogeneous directions and the ensemble average are equal. | every comparison of DNS (time and plane averages), experiment (time averages) and a model (ensemble statement) | assumption | untested |
| A5 | **Statistical stationarity.** For steady problem data the long-time average exists and is finite. | every steady RANS row | assumption | untested |
| A6 | **Uniqueness of the long-time state.** The long-time statistics do not depend on the initial field. Strictly false for pipe and plane Couette flow, whose laminar solution is linearly stable at every Reynolds number, so it is a second long-time state. The usable form is: the turbulent statistics are the same from every initial field that does not decay to the laminar state. | every model that is solved as a boundary-value problem with no history | assumption (the strict form is false by an exact argument; the restricted form is an assumption) | untested |
| A7 | **Statistical symmetry.** The statistics inherit the symmetries of the problem data (homogeneity along periodic directions, reflection symmetry of a symmetric channel, steadiness of steady data); no symmetry is broken in the mean. | 1-D mean profiles, 2-D mean fields of spanwise-homogeneous flows | assumption | untested |
| A8 | **Independence from artificial data.** The statistics do not depend on the periodic box length, the inflow-generation method, the tripping or the finite averaging time, beyond a stated sampling error. | every DNS and LES target | assumption | untested |
| A9 | **Reynolds decomposition.** u_i = U_i + u'_i with U_i = ⟨u_i⟩, ⟨u'_i⟩ = 0. | the mean equations | exact (definition, given A3) | — |
| A10 | **Mean momentum equation.** ∂_t U_i + U_j ∂_j U_i = −∂_i P + ν ∂_j∂_j U_i + F_i − ∂_j ⟨u'_i u'_j⟩, ∂_i U_i = 0. | everything below | exact given A3, A9 | — |
| A11 | **Closure problem.** The mean equations have six more unknowns than equations. The exact equations for ⟨u'_i u'_j⟩ add third moments, the pressure-velocity correlation and the dissipation tensor; every finite level of moments adds unknowns. | the reason any rule is needed | exact | — |
| A12 | **No finite statistic suffices in general.** The instantaneous mean, the Reynolds stress, the dissipation tensor, the spectrum, the full two-point covariance, or finitely many moments of the mean profile, even with their history, do not fix the stress tendency or the momentum flux in general (exact counterexamples recorded in `requirements.md`, judged 2026-12-12). | — | exact (as a statement about general fields) | — |
| A13 | **Parallel-flow momentum balance.** In a statistically steady, streamwise-homogeneous flow between walls, ν dU/dy − ⟨u'v'⟩ = τ_w (1 − y/h) for the pressure-driven channel of half-height h; = τ_w (constant) in plane Couette flow; = τ_w (1 − y/R) in the pipe of radius R (y = R − r). The total stress is fixed by the data; only its split between viscous and turbulent parts is unknown. | every wall row; the R8 requirement | derived under A3-A5, A7 | — |
| A14 | **Wall asymptotics.** Near a smooth wall −⟨u'v'⟩ = O(y³), k = O(y²), ε → finite, from no slip and continuity. | wall damping functions; R7 | exact (Taylor expansion with no slip and ∂_i u_i = 0) | — |
| A15 | **Existence of a mean-flow closure.** There is a map from the mean field (U_i over the domain) and the problem data to ⟨u'_i u'_j⟩. Given A6 and A8, the statistics are a function of the problem data, so a map from the *problem data* to the stress exists exactly; a map from the *mean field* alone exists only if different problem data never give the same mean field with different stresses. | the idea that a RANS model can exist at all | derived (map from problem data) under A6, A8; assumption (map from the mean field alone) | untested |
| A16 | **Locality.** The stress at x depends only on the mean field in an arbitrarily small neighbourhood of x (U and finitely many of its derivatives at x), plus fixed constants and ν. | every algebraic and every differential closure; R4 allows declared non-local inputs | assumption | untested |
| A17 | **Wall distance as an input.** The rule may use d(x), the distance to the nearest wall. It is a non-local geometric quantity, not a property of the mean flow at x; with two walls, corners or a separated layer it is a choice. | mixing length, damping functions, low-Reynolds models | assumption | untested |
| A18 | **Three-input local algebraic class.** −⟨u'v'⟩ = f(y, \|dU/dy\|, ν) in a parallel flow. By dimensional analysis (three inputs, two dimensions) this is exactly equivalent to N = F(ζ), with N = ν_t/ν = −⟨u'v'⟩/(ν dU/dy) and ζ = y² \|dU/dy\|/ν. The mixing length and its damped forms are members. **Paper result (exact):** in a symmetric pressure-driven channel, at the centre plane ζ → 0 while N stays finite and positive (⟨u'v'⟩ and dU/dy both vanish linearly there); at the wall ζ → 0 and N → 0 (A14). So F(0) would have to be both 0 and positive: no member of the class holds over the whole channel. | mixing length, Prandtl-van Driest | exact negative over the whole channel; on the wall-side branch alone it is an assumption | whole channel: fails (derived). Wall-side branch: **test T1** |
| A19 | **Gradient transport, scalar eddy viscosity.** −⟨u'_i u'_j⟩ + (2/3) k δ_ij = 2 ν_t S_ij with a scalar ν_t ≥ 0. Consequences that are exact once it is granted: the anisotropy is aligned with the strain; in parallel flow the three normal stresses are equal; ⟨u'v'⟩ = 0 wherever dU/dy = 0. | all one- and two-equation models, the reference models | assumption | untested |
| A20 | **Velocity-scale times length-scale form.** ν_t = u_s ℓ. Vacuous as a definition (any ν_t can be written so); becomes an assumption only when u_s and ℓ are specified. | mixing length, k-ℓ, k-ε | exact as definition; assumption once specified | — |
| A21 | **Thin-layer approximation.** In a slowly developing layer, ∂_x ≪ ∂_y, V ≪ U, and the mean pressure is constant across the layer. | boundary-layer and free-shear marching | derived under conditions (asymptotic, for δ/L → 0 at large Re); fails near separation and reattachment | untested on data here |
| A22 | **Inner (wall) scaling.** Near the wall, the statistics in wall units (u_τ, ν/u_τ) are functions of y⁺ alone, independent of the outer length and of Re_τ. **Paper result (exact, from A13):** the total stress in wall units at fixed y⁺ is 1 − y⁺/Re_τ in the channel, so inner scaling of the total stress fails at fixed y⁺ by y⁺/Re_τ. The assumption can hold only for statistics whose Re_τ-dependence is smaller than that. | law of the wall, wall functions, friction laws | assumption (for U⁺ and k⁺); exact negative for the total stress at O(y⁺/Re_τ) | **test T3** |
| A23 | **Outer (defect) scaling.** (U_ref − U)/u_τ and the stresses in units of u_τ² are functions of y/δ alone at large Re. | defect law, outer length laws | assumption | untested |
| A24 | **Overlap.** If A22 and A23 both hold over a common range of y as Re_τ → ∞, then y dU/dy = u_τ/κ there, with κ a number the equations do not supply. The logarithmic form is derived; κ is a constant to be counted as fitted, with its data. | log law; every wall model's κ | derived under A22, A23 and the existence of an overlap; κ is fitted | untested |
| A25 | **Universality of constants.** κ, the additive constant and every closure constant are the same in channel, pipe, Couette flow and boundary layers, and between wall and free-shear flows. | all models with one constant set; R4 | assumption | untested |
| A26 | **Reynolds-number independence at high Re.** Outer-scaled statistics and spreading rates tend to limits as Re → ∞. | free-shear spreading rates; outer length laws | assumption | untested |
| A27 | **Scale separation.** The energy-containing and dissipating scales are separated by a range that does not depend on the geometry. | cascade arguments, local isotropy, k-ε | assumption (a condition on Re, not a consequence of the equations) | untested |
| A28 | **Dissipation set by the large scales.** ε stays finite as ν → 0 at fixed large-scale data, and ε = (k^{3/2}/ℓ) × (a number the equations do not supply). | k-ε, k-ℓ, every length-from-ε model | assumption; the number is fitted | untested |
| A29 | **Local equilibrium.** Production equals dissipation at each point: P = −⟨u'v'⟩ dU/dy = ε, so the transport terms of the k equation are negligible. | algebraic models; wall functions; the log-layer argument for ℓ | assumption | **test T2** |
| A30 | **Small-scale isotropy.** ε_ij = (2/3) ε δ_ij. | Reynolds-stress models | assumption | untested |
| A31 | **Gradient transport of turbulent energy and of the stresses.** The triple-correlation flux is −(ν_t/σ) ∇k (or the stress analogue). | the diffusion term of every transport model | assumption | untested |
| A32 | **Pressure-strain as a local function of the stress and the mean gradient.** | Reynolds-stress models | assumption | untested |
| A33 | **Self-similarity of free-shear flows.** Far downstream the mean and stress profiles collapse with one velocity scale and one width δ(x). Given similarity, momentum-flux conservation (exact) fixes the power laws: δ ∝ x for jets, wakes and mixing layers in the far field. | spreading-rate rows | assumption (similarity); derived under it (power laws) | untested |
| A34 | **Forgetting of the start.** The far-field spreading rate does not depend on the inflow or initial condition. Data fact already judged (`requirements.md`): Moser, Rogers & Ewing's forced and unforced temporal wakes share Re and have similar mean shapes, yet their spreading differs by 1.75×. | spreading-rate rows with one target | assumption; a judged data fact contradicts it for the temporal wake | contradicted (judged fact, not this line's test) |
| A35 | **Stationary statistics of the data equal the model's target.** The finite-time averages in the committed files are within their stated sampling error of the long-time limit. | every target | assumption (premise for the data) | checked case by case with the files' own error bars where they exist |

## 2. The three tests (frozen before any of them is run)

Chosen because (i) each is a statement every inherited rule leans on, so its failure would change what any line may
assume, and (ii) committed DNS files answer it with a few minutes of data reduction and no solver. Rows not chosen:
A6 and A8 need runs from different initial fields or boxes (one pair of boxes exists for Couette flow, and is the next
candidate); A19 is already decided in parallel flow by any normal-stress profile and matters for momentum only in
2-D flows; A33-A34 have digitized data of limited extent.

Common rules for all three:
- Scripts in `reports/turbmom_ops/lines/cleanslate/sketches/`, run with `python -I`, reading only the committed files
  named below; output a `.log` next to the script. Nothing is fitted. Every number is **screen-grade**.
- Each profile is used on its own source grid; interpolation, where needed, is linear in y on that grid.
- **Resolution check:** every statistic is recomputed on the source grid thinned to every other point. If it moves
  by more than 2% (relative), the statistic is reported as unresolved and the verdict for that sub-test is
  *inconclusive*, not pass or fail.
- The pass and fail numbers are declared tolerances of this ledger, not physical constants.

### T1. Is there one local algebraic function on the wall side? (rows A16, A17, A18)

*Statement tested.* On the wall-side branch of each flow, N = ν_t/ν is the same function F(ζ) of ζ = y²\|dU/dy\|/ν
in every parallel wall flow, where y is the distance to the nearest wall.

*Data.*
- Plane channel Re_τ ≈ 1000 and 5200: `data/wall_budget_dns/channel_lee_moser/LM_Channel_{1000,5200}_{mean,vel_fluc}_prof.dat`
  (dU⁺/dy⁺ from the mean file column 4, u'v'⁺ from the fluctuation file column 6).
- Plane Couette Re_τ ≈ 500, 100π box: `data/couette_dns_lee_moser2018/LM_Couette_R0500_100PI_{mean,vel_fluc}_prof.txt`.
- Pipe Re_τ ≈ 1000: `data/wall_budget_dns/pipe_el_khoury/pipe_1000.dat` (−u'v'⁺ = `uzur+`, dU⁺/dy⁺ = −`dUzdr+`).

*Reduction.* In wall units N = −u'v'⁺/(dU⁺/dy⁺) and ζ = (y⁺)² dU⁺/dy⁺. The wall-side branch of a flow is the range
from the wall to the first local maximum of ζ(y); its upper end is reported (y⁺ and y/δ) per flow. Only points with
N ≥ 1 are used (turbulent stress at least the viscous stress, so that the division is not dominated by the sublayer).
Bins in ln ζ of width 0.1. In each bin holding points of at least two flows, take each flow's median N and form
R = max/min across flows. R_max is the largest R over all such bins.

*Pass:* R_max ≤ 1.25. *Fail:* R_max ≥ 2.0. Between: partial, reported with the ζ range (and the y⁺, y/δ of each flow)
where R ≤ 1.25 holds. Also reported, not graded: the largest ζ up to which all four flows agree to R ≤ 1.25.

*What each outcome would mean.* Pass: a three-input local algebraic stress exists on the wall side of these four
flows, with the outer cut-off (the first maximum of ζ) as the only non-local ingredient. Fail: on the wall side the
same local inputs give different stresses in channel, pipe and Couette flow, so the wall-side stress needs an input
outside A18 (a derivative beyond the first, a transported quantity, or a non-local one).

### T2. Does production balance dissipation point by point? (row A29)

*Statement tested.* P/ε = 1 at each point of the log and outer regions of parallel wall flows and the boundary layer.

*Data.*
- Channel Re_τ ≈ 1000 and 5200: `LM_Channel_{1000,5200}_RSTE_k_prof.dat` (production column 3; dissipation column 8,
  sign normalised to positive).
- Couette Re_τ ≈ 500, 100π box: `LM_Couette_R0500_100PI_RSTE_k_prof.txt` (production column 3, dissipation column 8).
- Pipe Re_τ ≈ 1000: `pipe_el_khoury/pipe_1000.dat`, P⁺ = `uzur+` × (−`dUzdr+`), ε⁺ = −(`D_RR+` + `D_TT+` + `D_ZZ+`)/2.
- Zero-pressure-gradient boundary layer, Re_θ ≈ 4060: `data/wall_budget_dns/zpg/bud_4060_dns_k.prof` (production
  column 4, dissipation column 5 with reversed sign; δ = δ99 of the file's grid).

A check run first: ε > 0 at every point used after sign normalisation; otherwise the file is reported unusable.

*Points.* Log region: y/δ ∈ {0.05, 0.10, 0.15, 0.20}, kept only where y⁺ ≥ 30. Outer region: y/δ ∈ {0.3, 0.4, 0.5}.
δ is the half-height (channel, Couette), the radius (pipe), δ99 (boundary layer).

*Pass (per region, graded separately):* \|P/ε − 1\| ≤ 0.10 at every point of every flow. *Fail:* \|P/ε − 1\| ≥ 0.25 at
any point. Between: partial, with the points listed.

*What each outcome would mean.* Pass in a region: a rule may set the turbulence scale from the local mean shear there
without carrying transport. Fail: at those points the energy that sets the stress arrives from elsewhere, so a purely
local energy statement is wrong there and some non-local input (transport, history, a carried quantity) is required.

### T3. Is the inner mean profile independent of the Reynolds number? (row A22)

*Statement tested.* In the plane channel, U⁺(y⁺) and k⁺(y⁺) do not depend on Re_τ for y⁺ ≤ 100.

*Data.* Channels at Re_τ ≈ 550, 950, 2000 (`data/channel_dns/hoyas_jimenez_Re{550,950,2000}.prof`, U⁺ column 3 and
u'⁺, v'⁺, w'⁺ columns 4-6, k⁺ = (u'⁺² + v'⁺² + w'⁺²)/2) and Re_τ ≈ 1000, 5200 (`LM_Channel_{1000,5200}_{mean,vel_fluc}_prof.dat`,
U⁺ column 3, k⁺ column 9). Five Reynolds numbers, two independent codes and groups.

*Points.* y⁺ ∈ {5, 10, 15, 30, 50, 100}. At each point the spread D = (max − min)/mean across the five cases.

*Pass:* U⁺: D ≤ 0.01 at y⁺ ≤ 30 and ≤ 0.02 at y⁺ = 50, 100. k⁺: D ≤ 0.03 at every point. *Fail:* U⁺: D ≥ 0.05 at any
point. k⁺: D ≥ 0.10 at any point. U⁺ and k⁺ are graded separately. Also reported, not graded: whether the spread is
monotone in Re_τ (a trend, not noise) and its size compared with the exact total-stress effect y⁺/Re_τ of row A22.

*What each outcome would mean.* Pass on U⁺: a wall boundary condition written in y⁺ alone (wall function, law of the
wall) is consistent with the data in this range. Fail on k⁺ with pass on U⁺: the mean profile is inner-scaled while
the energy is not, so any rule that takes its velocity scale from k at the wall (k⁺ fixed at the wall or in the
log layer) carries an Re_τ dependence that the mean flow does not show.

## 3. Freeze

This file is frozen at the commit that adds it. The tests above are not run until the coordinator acknowledges the
commit. Changes after the freeze are made as dated amendments below, never by editing §2.

## Amendments

1. 2026-12-12, before any test was run (coordinator GO received; scripts committed before their single run).
   T3 resolution check: the 2% thinned-grid test is applied to each case's interpolated U⁺ and k⁺ (the measured
   statistics), not to the spread D, whose relative change has no meaning when D is near zero; the thinned D is
   printed for information. T1 and T2 apply the check to R_max and to each P/ε as written. Implementation notes, no
   change of rule: the T1 "first local maximum of ζ" is the first source point whose ζ exceeds both neighbours;
   Lee-Moser uv is read from the fluctuation file (column 6, sign reversed to give −u'v'⁺); the y⁺ = 0 wall point is
   excluded before forming N.

2. 2026-12-12, outcomes of the single runs of T1-T3 (scripts at 7a7330a, unchanged; logs in `sketches/`). All
   **screen-grade**. Procedural note: the first invocation with `python -I script.py` stopped at the import of the
   shared loader (`-I` removes the script's directory from the path) before any number was computed; the same
   committed scripts were then run once each with the directory added explicitly
   (`python -I -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_path(...)"`). No thinned-grid check moved a
   statistic by more than 2% (largest 0.13%), so no sub-test is inconclusive.
   - **T1 FAIL** (A18, wall-side branch). R_max = 5.41 (thinned 5.41). The four flows agree within R ≤ 1.25 from the
     lowest common bin (ζ ≈ 66, y⁺ ≈ 14) up to ζ ≈ 300 (y⁺ ≈ 120 in every flow); beyond that they separate in the
     order of y/δ at equal ζ (at ζ ≈ 570: channel 1000 N = 61 at y/δ = 0.21, channel 5200 N = 83 at y/δ = 0.04,
     Couette N = 110 at y/δ = 0.51, pipe N = 53 at y/δ = 0.20). Reading: on the wall side, the local inputs
     (y, |dU/dy|, ν) fix the stress only below y⁺ ≈ 120; above, a further input that varies with y/δ, or with the
     flow at equal y/δ, is needed. Row A18 verdict: **tested, fails** beyond y⁺ ≈ 120 (holds to R ≤ 1.25 below it).
   - **T2 PARTIAL in both regions** (A29). Log region: max |P/ε − 1| = 0.124 (pipe 1000, y/δ = 0.05); 3 of 19 points
     beyond 0.10, none beyond 0.25; all three exceedances are at y⁺ ≈ 50-64 with P/ε ≈ 0.88-0.90. Outer region
     (0.3-0.5): max 0.178 (pipe, y/δ = 0.5, P/ε = 0.82); 4 of 15 beyond 0.10, none beyond 0.25; the sign of the
     imbalance differs by flow at y/δ = 0.5 (pipe 0.82, channel 5200 0.92, Couette 1.05, boundary layer 1.15).
     Row A29 verdict: **tested, holds to ±18% on 0.05 ≤ y/δ ≤ 0.5 in five flows, not to ±10%**; the departure in the
     outer region changes sign between flows.
   - **T3 U⁺ PASS, k⁺ FAIL** (A22). U⁺: max spread 0.57% over Re_τ 550-5200 at y⁺ ≤ 100, not monotone in Re_τ (the
     two codes interleave). k⁺: spread 19.3-52.4% at every point from y⁺ = 5 to 100, monotone increasing with Re_τ at
     every point (y⁺ = 15: 4.68 at 550 to 5.75 at 5200; y⁺ = 100: 2.84 to 4.78). Row A22 verdict: **tested; inner
     scaling holds for U⁺ to 0.6% and fails for k⁺ by 20-50%** on 5 ≤ y⁺ ≤ 100.

3. 2026-12-12, two exact rows added on paper and the second round of tests frozen (T4-T6), before any of them is
   run and before the negatives ledger is opened. Scripts are committed with this amendment; each runs once after
   the coordinator's acknowledgement.

   **New rows.**

   | # | Statement | Status |
   |---|---|---|
   | A36 | **In a fully developed parallel flow the mean profile fixes the momentum flux exactly.** From A13, −⟨u'v'⟩(y) = ν U'(0)(1 − y/h) − ν U'(y) in the channel (U'(0) and h replaced by the Couette and pipe forms of A13); in a temporally developing 1-D flow, ⟨u'v'⟩(y, t) = ∫ ∂_t U dy from the symmetry plane or free stream. So on every *realised* parallel state a map from the mean field to −⟨u'v'⟩ exists and is a non-local functional, and for steady parallel flows it uses the mean field at one time only. The content of a closure in parallel flows is therefore not whether that map exists (A15) but which mean profile the flow selects. Parallel-flow data can refute A15 for the momentum flux only through the normal stresses, which do not enter the streamwise momentum balance there. | exact |
   | A37 | **In a steady 2-D mean flow the mean velocity fixes the Reynolds stress only up to one scalar field.** With U and V known, the two mean momentum equations constrain the four unknown fields P, τ_xx, τ_yy, τ_xy (τ_zz does not enter); absorbing the isotropic part into P leaves three fields (P*, τ_xx − τ_yy, τ_xy) under two equations, so one scalar field (with its boundary data) is free. Even exact knowledge of the realised mean does not determine the stress in 2-D. A rule must choose that free field, and that choice is a statement beyond the equations. | exact |

   **T4. Does the periodic box length change the Couette statistics? (rows A8; A15 for non-momentum stresses)**
   Data: `data/couette_dns_lee_moser2018/LM_Couette_R0500_{020PI,100PI}_{mean,vel_fluc,vel_fluc_stdev,RSTE_k,RSTE_k_stdev}`.
   Quantities U⁺, u'u'⁺, v'v'⁺, w'w'⁺, −u'v'⁺, k⁺, P⁺, ε⁺ at every grid point with y⁺ ≥ 5. rel = \|a − b\|/(\|a + b\|/2);
   z = \|a − b\|/√(σ_a² + σ_b²) from the authors' standard-deviation files (none exists for U⁺).
   *Pass (A8 holds):* every quantity at every point has rel ≤ 0.02 or z ≤ 3. *Fail:* some quantity has rel > 0.10 and
   z > 5 on 5 or more consecutive grid points. Otherwise partial, with the failing quantities and heights.
   *A15 reading:* if U⁺ agrees to 2% everywhere while a normal stress or k fails, the pair is a mean-equal,
   stress-different pair for the non-momentum components (−u'v' is tied to U by A36 and cannot differ).
   Resolution check: the comparison is pointwise on one shared grid, so thinning only removes comparison points; it is
   reported for information and cannot make T4 inconclusive.

   **T5. With u_τ and h as declared non-local inputs, is the outer eddy viscosity independent of Re_τ? (rows A16
   with declared non-local inputs, A23)** Data: channels Re_τ 550, 950, 2000 (`data/channel_dns/hoyas_jimenez_Re*.prof`,
   −u'v'⁺ from column 11, sign normalised to positive) and 1000, 5200 (Lee & Moser, as T1). G = ν_t/(u_τ h) =
   N/Re_τ, with dU⁺/dy⁺ taken from the exact balance A13, dU⁺/dy⁺ = (1 − y/h) − (−u'v'⁺), so that no derivative is
   taken numerically; Re_τ from the grid (y⁺/(y/h) at the last point). Points y/h ∈ {0.2, 0.3, …, 0.8}.
   D = (max − min)/mean across the five cases. *Pass:* D ≤ 0.10 at every point. *Fail:* D ≥ 0.30 at any point.
   Resolution: every other source point; a change of more than 2% in any case's G makes T5 inconclusive.
   *Disclosure:* the T1 log printed N for Lee-Moser 1000 and 5200 at a few outer heights (for example N ≈ 76 at
   y/h ≈ 0.35 in channel 1000, i.e. G ≈ 0.076); two of the five cases are therefore partly seen. The Hoyas-Jiménez
   cases are not.

   **T6. Does the initial condition enter the self-similar state only through the growth rate? (rows A6, A34; A15
   for non-momentum stresses)** Data: `data/plane_wake_moser1998/fig5_normal_stresses.csv` (unforced and weakly
   forced temporal wakes, stresses/U0², growth rates β = 0.12 and 0.21 as tabulated in that directory's README, a
   property of the named data, not a model constant) and `data/mixing_layer_rogers_moser1994/fig14_normal_stresses.csv`
   (TBL and FTBL temporal mixing layers, stresses/ΔU², growth rates both ≈ 0.014 per that README). For each of
   u'², v'², w'²: integral I over the common digitised range (linear interpolation, 400 points). Wake:
   Q = (I_wf/0.21)/(I_unf/0.12), i.e. the stresses rescaled by the growth rate, the scaling that the momentum balance
   makes exact for −u'v' (A36). Mixing layer: Q = I_FTBL/I_TBL. *Pass:* all three Q in [0.85, 1.15]. *Fail:* any Q
   outside [0.67, 1.5]. Each flow graded separately. Resolution (digitised by eye, reading error ±0.0007 to ±0.002):
   every other digitised point; a change of any Q by more than 5% makes that flow inconclusive.
   *Meaning:* pass says that the memory of the start is carried by one number, the growth rate, which is itself fixed
   once the shear stress level is (A36), so a rule needs one extra input, not a history. Fail says that the
   self-similar state remembers its start in more than one number. *Disclosure:* the wake README states that U0²
   scaling does not collapse the stresses and that U0²β collapses −u'v'; the β-scaled normal stresses are not stated
   there, and no value of the two csv files has been looked at.

   **Rows not tested this round.** A4 (ergodicity): every committed DNS file averages over time and the homogeneous
   directions together, and no file gives the two separately, so no committed data can test it; it stays untested.
   A6 in its initial-field form for wall flows: no committed pair of runs from different initial fields.

4. 2026-12-12, before T4-T6 are run.
   - **Novelty ratings** (independent prior-art check run by the coordinator; shallow search): A18 paper negative
     **N1** (the textbook objection that a mixing length gives zero eddy viscosity at a velocity maximum, generalised
     by one step of dimensional analysis). A22 paper negative **N0** (the exact channel balance; first inner
     correction in Afzal & Yajnik 1973, Monkewitz & Nagib 2023). Both stand as ledger rows; neither is new.
   - **A15: tolerance and pairs, stated by rule** (the coordinator's request, answered from file lists and READMEs
     only). *Same mean field* means: same geometry and the same imposed Reynolds number, and the mean velocity in
     the problem's own units agrees to 2% (relative) at every point with y⁺ ≥ 5 (wall flows) or over the
     similarity profile (free shear). *Pairs compared*: every committed pair of runs of one geometry at one Reynolds
     number that differ only in artificial data (box) or in the initial field. From the data listing these are:
     (i) Lee-Moser Couette 20π / 100π (T4; mean checked from the files); (ii) Moser-Rogers-Ewing unforced /
     weakly forced wake and (iii) Rogers-Moser TBL / FTBL mixing layer (T6; the mean profiles are not committed, so
     "same mean" rests on the READMEs' statement that the mean shapes collapse, and T6's A15 reading is
     conditional on it). The strongly forced cases (GTBL, strongly forced wake) are excluded because their READMEs
     say they are not truly self-similar. No other committed pair meets the rule; parallel-flow pairs can only
     bear on the normal stresses (A36).

5. 2026-12-12, outcomes of the single runs of T4-T6 (coordinator GO 19:25 UTC; scripts at dbc2c0e, unchanged; logs in
   `sketches/`). All **screen-grade**. Verdicts follow the frozen rules.
   - **T4 PARTIAL** (A8). Couette Re_τ 501/503, 20π vs 100π box. U⁺ agrees to 0.25% everywhere; −u'v'⁺ to 0.6%;
     the normal stresses and k to 2.8% or better, all within 1.7 of the authors' combined standard deviations;
     ε to 3.4% (z ≤ 2.75). Production fails the pass rule at 25 of 113 points, all in the core (y/δ ≳ 0.8), by up to
     8.4% with z up to 6.9, i.e. beyond sampling error but below the 10% fail line: the box length changes the core
     mean shear (P⁺ = −u'v'⁺ dU⁺/dy⁺ with −u'v'⁺ equal to 0.6%) by up to about 8% while the mean velocity agrees to
     0.25%. Row A8 verdict: **tested; holds to 3% for velocity, stresses and dissipation; the core shear depends on
     the box by up to ~8% (significant)**. A15 reading: no mean-equal, stress-different pair (no normal stress
     fails).
   - **T5 FAIL by the frozen rule, but the test is defective; no verdict on A23 or A16.** D = 0.47 to 2.89. The
     failure is caused by the frozen reduction, not by the data's physics: dU⁺/dy⁺ was taken from the exact balance
     as (1 − y/h) − (−u'v'⁺), a small difference of two numbers near 1 in the outer region at high Re_τ. The log's
     information line shows it: Lee-Moser 5200 at y/h = 0.5, dU⁺/dy⁺ = 0.00115 from the file and 0.00341 from the
     balance (a factor of 3); for Lee-Moser 1000 they agree to 0.4%. A post-hoc diagnostic (not part of any frozen
     test, run after T5 to explain it) gives the residual of the total-stress balance in the Lee-Moser 5200 files
     as −2.1 × 10⁻³ τ_w, nearly uniform over 0.3 ≤ y/h ≤ 0.7, against dU⁺/dy⁺ ≈ 1 × 10⁻³ there; for Lee-Moser 1000
     it is 10⁻⁵ to 2 × 10⁻⁴. The Hoyas-Jiménez Re_τ 2000 values at y/h = 0.7-0.8 (G = 0.12, 0.30) jump in the same
     way. Lesson recorded: an exact identity used as a data reduction can be ill-conditioned; check the condition
     number (here the ratio of the balance residual to the term solved for) before freezing. Rows A16 (non-local
     inputs) and A23 stay **untested**; a corrected test (dU⁺/dy⁺ from the files or from the mean profile, with the
     balance residual reported) needs a new freeze.
   - **T6 wake FAIL; mixing layer PARTIAL** (A6, A34). Wake, after rescaling by the growth rate: Q(u'²) = 1.12,
     Q(w'²) = 0.82, Q(v'²) = 2.36 (unscaled v'² ratio 4.1); thinned within 0.5%. The weakly forced wake carries
     2.4 times the wall-normal energy that the growth rate accounts for, so its self-similar state remembers the start
     in more than one number. Mixing layer at equal growth rate: Q = 0.98 (u'²), 1.18 (v'²), 0.87 (w'²): the
     component split differs by up to 18% at the same growth rate. Rows A6/A34 verdict: **tested; the start is not
     carried by the growth rate alone in the temporal wake (v'² off by 2.4×); in the mixing layer the difference is
     within ±18%**. A15 reading, conditional on the READMEs' statement that the mean shapes collapse: the wake pair is
     a mean-shape-equal pair whose normal stresses differ after every scaling the momentum balance supplies.

6. 2026-12-12, after T4-T6. Isolation lifted by the coordinator (19:25 UTC); the negatives ledger
   `reports/turbmom_ops/discriminator/assumptions.md` (project rows #1-#60) read for the first time. Which of this
   ledger's rows the project had already tested (P = project row numbers; "—" = no project test found there):

   | This ledger | Project rows | Relation |
   |---|---|---|
   | A4, A5, A6 (initial field), A7, A30, A32, A33 | — | not tested by the project |
   | A8 (box) | #2 ("box changes it by up to 7%", Lee-Moser Couette) | consistent with T4 (core shear up to ~8%) |
   | A15, A36, A37 | requirements.md input-sufficiency facts; D39 (#18-#22) | A36/A37 are new rows here; D39's finding (no unique 2-D form of a 1-D rule) is what A37 §4 predicts for any 1-D rule |
   | A16, A18 (locality) | #14, #15, #31 | #31: channel/pipe at identical τ(η) and W differ 1.13-1.30 in N; T1 shows the same separation above y⁺ ≈ 120 (pipe below channel) |
   | A17 (wall distance) | #18-#22, #40-#44 | tested and broken in 2-D by the project (ownership); not re-tested here |
   | A19 (Boussinesq) | #8 (untested) | untested in both ledgers |
   | A22 (inner scaling) | #2 (k⁺ = 4.17 in the log layer), #7 | **T3 contradicts a fixed log-layer k⁺**: at y⁺ = 100, k⁺ = 2.84 (Re_τ 550), 3.48 (1000), 4.09 (2000), 4.78 (5200), monotone; reported to the coordinator |
   | A23, A25, A26 (outer scaling, universality) | #12, #26-#28, #31, #4, #55 | tested and broken or strained by the project; T5 here was defective |
   | A28 (ε from k and one length) | #2, #6 | partly tested by the project |
   | A29 (P = ε) | #16 (P/ε < 1 assumed below the stress peak) | T2: P/ε 0.88-0.91 at y⁺ ≈ 50-64 in four flows, consistent with #16's premise |
   | A31 (gradient transport of k) | #1 | tested and broken by the project off the log layer; not re-tested |
   | A34 (forgetting the start) | requirements.md data fact (MRE wake β 1.75×) | T6 adds that the β-scaled v'² still differs by 2.4× |

   Ledger now: 37 rows; tested by this line: A8, A18, A22, A29, A6/A34 (T1-T4, T6); defective: T5 (A16 non-local, A23).
   A37 written out for the 2-D families in [A37_two_dimensional_freedom.md](A37_two_dimensional_freedom.md) (exact,
   symbolic check `sketches/a37_check.py`).

7. 2026-12-12, two tests frozen (scripts committed with this amendment; each runs once after the coordinator's
   acknowledgement). Screen-grade.

   **T5b (A16 with declared non-local inputs u_τ, h; A23): re-freeze of the defective T5.** Identical to T5 except
   that dU⁺/dy⁺ is tabulated: Lee-Moser mean column 4; Hoyas-Jiménez column 7 (−Ω_z⁺, equal to dU⁺/dy⁺ in parallel
   flow, sign normalised to positive). The balance-derived shear is printed beside it, for information only. Same
   points, D, pass (D ≤ 0.10 everywhere) and fail (D ≥ 0.30 anywhere), and the same 2% resolution rule.
   *Disclosure:* T5's log shows the balance-derived G for all five cases. The tabulated-shear G was seen only for
   Lee-Moser 1000 and 5200 at a few heights (T1 log), and for Lee-Moser at y/h = 0.5 through T5's information line.

   **T7 (A37 §3; A19). Is the torque in a separation bubble the thin-layer torque, and does a scalar eddy viscosity
   give the normal-stress difference there?**
   - *Data:* `data/periodic_hills_parameterized_xiao2020` (29 DNS at Re_H 5600). Each case has 21 vertical columns
     at x_sep + kL/20 across the main bubble, as its README defines it, on a shared Cartesian y grid.
   - *Reduction:* columns k = 2…18. x-derivatives use three-point non-uniform differences with columns k ± 1, each
     interpolated linearly onto column k's y points. y-derivatives use centred differences.
   - *Region:* y ≥ (first fluid point + 0.05 H) and \|u'v'\| ≥ 0.1 × the column's maximum.
   - *(a) Thin-layer torque:* per case, F_N = rms(∂_xy(u'u' − v'v'))/rms(∂_yy u'v') and
     F_x = rms(∂_xx u'v')/rms(∂_yy u'v').
     - *Pass:* median over the 29 cases F_N ≤ 0.10 and F_x ≤ 0.10. In that case the bubble's torque is thin-layer
       and A37 §3's concern does not bite in these flows.
     - *Fail:* median F_N ≥ 0.30. In that case N carries a leading share of the torque, which no parallel row
       constrains.
   - *(b) Boussinesq N:* ν_t = −u'v'/(∂_yU + ∂_xV), taken at points where \|∂_yU + ∂_xV\| ≥ 0.1 × the column's
     maximum in the region. N_B = −4ν_t ∂_xU. Per case, E = rms(N_B − N)/rms(N).
     - *Pass:* median E ≤ 0.30.
     - *Fail:* median E ≥ 0.70.
   - *Resolution:* recompute with neighbours k ± 2 (columns 3…17) and every other y point. A median that changes by
     more than 20% makes that sub-test inconclusive. The 20% tolerance is declared because second derivatives are
     taken on columns about 0.2 H apart.
   - *Nothing in the Xiao columns has been looked at except their layout:* column count, x positions and the shared
     y grid of one case.

   **Wake mean profiles (T6).** Per the coordinator, "same mean shape" for the MRE pair should not rest on a README.
   Asked the coordinator whether the mean-deficit profiles (MRE fig. 4 or the source database) can be obtained
   lawfully and digitised; T6's A15 reading stays conditional until then.

8. 2026-12-12. **T7 withdrawn before it was run** (it was frozen at c75dcd6 and never acknowledged or executed; the
   script is kept, marked withdrawn). Reason: the coordinator's freeze requirements for the torque test (19:29 UTC)
   crossed with T7's freeze. They ask for (1) a stated formation of T and a resolution rule, with an integrated form
   preferred; (2) a comparison of the data's T against the T a scalar eddy viscosity implies on the same mean field,
   with ν_t from the data's own τ_xy and strain; (3) regions graded separately; (4) a statement of what a fail would and
   would not mean. T7 met (1) only pointwise, compared N rather than T, and pooled regions. T5b (amendment 7) stands
   unchanged. Perot & Moin (1996) read in full before this freeze; cited in `A37_two_dimensional_freedom.md`. Their
   notation: T = ∇²ψ₃, R_ij = ⟨u'_i u'_j⟩.

   **T7r (A37 §3; A19), replacing T7.** Script `sketches/t7r_cell_torque_hills.py`, committed with this amendment.
   Before freezing it was smoke-tested only on synthetic columns, with no committed data read.
   - *Formation (integrated, first derivatives only).* Over a cell [x_j, x_{j+2}] × [y₁, y₂]:
     - I_N = N(j+2, y₂) − N(j+2, y₁) − N(j, y₂) + N(j, y₁), with N = R₁₁ − R₂₂;
     - I_yy = ∫[R₁₂,y(x, y₂) − R₁₂,y(x, y₁)] dx (trapezoid on columns j, j+1, j+2);
     - I_xx = ∫[R₁₂,x(x_{j+2}, y) − R₁₂,x(x_j, y)] dy, with R₁₂,x centred from columns j ± 1;
     - I_T = I_N + I_yy − I_xx = ∬T dA exactly.
   - *Scalar eddy viscosity on the same mean field.* At each cell corner, ν_t = −R₁₂/(U,y + V,x) and
     N_B = −4ν_t U,x; I_NB is the corner sum of N_B. Its R₁₂ is the data's by construction, so its cell torque differs
     from the data's only by I_NB − I_N. The test therefore isolates the N-R₁₂ relation, not the level of ν_t. A cell
     enters (b) only if all four corners have \|U,y + V,x\| ≥ 0.1 × the maximum of column j+1.
   - *Data and cells.* `data/periodic_hills_parameterized_xiao2020`, 29 DNS at Re_H 5600, 21 columns over the main
     bubble. x-edges at columns j and j+2 (j = 2…16). Cells are 0.2 H tall, stacked from 0.05 H above the highest
     first fluid point of the nearby columns. A cell is kept if \|R₁₂\| at its centre is at least 0.1 × the column
     maximum.
   - *Regions*, by the sign of U at the cell centre:
     - separated shear layer (U ≥ 0);
     - recirculation (U < 0);
     - recovery: **not covered**. No committed columns lie downstream of reattachment at this spacing; the Krank
       stations are 1 H apart, Le-Moin-Kim has six stations, and the Coleman columns are about 1 Y apart. It is graded
       "not covered".
   - *Statistics* per case and region, counted only with at least 5 cells:
     - F_N = rms I_N / rms I_yy;
     - F_x = rms I_xx / rms I_yy;
     - E = rms(I_NB − I_N) / rms I_T.
     Each is graded on its median over cases.
   - *(a) Thin-layer torque.* **Pass:** median F_N ≤ 0.10 and median F_x ≤ 0.10. **Fail:** median F_N ≥ 0.30.
   - *(b) Scalar-eddy-viscosity torque.* **Pass:** median E ≤ 0.30. **Fail:** median E ≥ 0.70.
   - *Resolution.* Two variants: (x) x-derivatives from columns j ± 2; (y) every other y point. A median that moves by
     more than max(20% of itself, 0.02 absolute) under either variant makes that sub-test and region inconclusive.
     The pointwise forms are not graded.
   - *What a fail would mean, and would not.*
     - (a) fail: in these bubbles the normal-stress difference supplies 30% or more of the torque. A rule validated
       only on parallel and thin-layer rows has then not been tested on a leading part of what it puts into a
       separated flow (A36, A37). This does **not** mean that such a rule fails the separated rows: its implied N may
       happen to be right. Nor does it say anything about its shear-stress level.
     - (b) fail: even with the exact ν_t level, the scalar eddy viscosity's choice of the free scalar puts a torque
       error of 70% or more of the torque itself into the bubble. A thin-layer rule wrapped in a Boussinesq tensor
       inherits that error. A fail does **not** say what the right N-R₁₂ relation is, and does not test any rule's
       ν_t level.
     - (b) pass: the alignment choice is adequate in the bubble, so a rule's 2-D error there lies in its ν_t level.
     - (a) pass: A37 §3's concern does not bite in these flows.

9. 2026-12-12, outcomes of the single runs of T5b and T7r. The coordinator acknowledged T5b and T7r at 19:33 UTC.
   Scripts are at c75dcd6 (T5b) and 9357ab4 (T7r), unchanged; logs are in `sketches/`. All **screen-grade**. Perot &
   Moin (1996) is cited in the A37 note under the register key `PerotMoin1996`.
   - **T5b PASS** (A16 with declared non-local inputs u_τ and h; A23).
     - Across channels at Re_τ 550, 950, 1000, 2000 and 5200 (two codes), G = ν_t/(u_τ h) spreads by
       D = 5.9-9.3% at every y/h from 0.2 to 0.8. The largest spread is at y/h = 0.8.
     - G rises from about 0.06 at y/h = 0.2 to about 0.08 at 0.4-0.5, then falls to 0.064-0.070 at 0.8.
     - No resolution flag.
     - The balance-derived shear printed beside the tabulated one confirms T5's defect: Lee-Moser 5200 is off by a
       factor of 1.6-3.9, and Hoyas-Jiménez 2000 by up to 4.4 at y/h = 0.8.
     - Row A23, restricted to ν_t in the plane channel, is **tested; it holds to 9%** over Re_τ 550-5200 at
       0.2 ≤ y/h ≤ 0.8. With T1, this gives one picture: below y⁺ ≈ 120 the stress is a local function of
       (y, |dU/dy|, ν); above, ν_t scales with u_τ h and is a function of y/h. At y/h ≈ 0.2 the two descriptions
       overlap only at low Re_τ. Read across flows, T1 already shows that the outer function differs between channel,
       pipe and Couette at equal y/δ, so the outer function is not universal across geometries.
   - **T7r(a) thin-layer torque.**
     - Recirculation: **FAIL.** Median F_N = 0.78 and F_x = 0.26 over 21 cases; resolution changes are 0.2% and 16%,
       both within tolerance.
     - U ≥ 0 region: PARTIAL by the frozen rule, with median F_N = 0.21 and F_x = 0.04 over 29 cases (changes 0.7%,
       5%). **This region is not the separated shear layer alone.** A post-hoc diagnostic (`sketches/diag_t7r_mask.log`,
       not part of the test) shows that the |R₁₂| ≥ 0.1 × column-maximum criterion keeps about half the points of the
       upper half of the channel. Those points lie in the core and the upper-wall boundary layer, which is thin-layer,
       so the U ≥ 0 statistic mixes that layer with the separated shear layer.
     - So in the recirculation the normal-stress difference carries a torque of about 0.8 times the shear term's.
       In the U ≥ 0 part of the flow taken as a whole it carries about 0.2 times. The separated shear layer on its own
       is **not graded**.
   - **T7r(b) scalar-eddy-viscosity torque: NOT EVALUATED.** The log prints "inconclusive (resolution)", but the
     cause is different: the frozen corner mask admitted 0-1 cells per case. The diagnostic shows why. The column
     maximum of \|U,y + V,x\| sits in the upper-wall boundary layer (for example U,y = −18.3 at y − y₀ = 3.02 in case
     alph10-9-3036, against U,y ≈ 1.2 at the R₁₂ peak), so 10% of it excludes the whole bubble. This is a design
     error in the frozen mask, of the same kind as T5's: a normalisation anchored to the wrong part of the flow. Rows
     A19 and A37 §3(b) stay **untested**.
   - Lesson for the line: before freezing, find where every max- or column-based normaliser actually sits in the data
     layout (structure only, not values).

10. 2026-12-12, **T7s frozen** (A37 §3; A19), a re-freeze of T7r after amendment 9. The script is
    `sketches/t7s_cell_torque_lower_layer.py`. Before freezing it was smoke-tested on synthetic columns only. There
    are two changes and one addition; everything else is as T7r.
    - *Lower layer.* Cells must lie between 0.05 H above the highest first fluid point of the nearby columns and
      y_top. Here y_top is the first height above column j+1's lower-half \|R₁₂\| peak where \|R₁₂\| falls below
      0.1 × that peak. A cell is kept if \|R₁₂\| at its centre is at least 0.1 × the lower-half peak. This removes
      the core and the upper-wall layer.
    - *Mask for (b).* All four corners need \|U,y + V,x\| ≥ 0.1 × \|U,y + V,x\| at column j+1's lower-half R₁₂
      peak, i.e. the shear layer's own strain.
    - *Added, ungraded:* the median over cases of rms(I_TB)/rms(I_T) and of corr(I_TB, I_T), per region, where
      I_TB = I_T − I_N + I_NB.
    - *Statistics and thresholds* are unchanged.
      - (a) pass: median F_N ≤ 0.10 and median F_x ≤ 0.10. Fail: median F_N ≥ 0.30.
      - (b) pass: median E ≤ 0.30. Fail: median E ≥ 0.70. If fewer than 5 cases have at least 5 valid cells,
        (b) is "not evaluated".
      - Resolution: the T7r rule.
      - Regions: separated shear layer (U ≥ 0, within the lower layer); recirculation (U < 0); recovery not covered.
    - *Disclosure.* The T7r log showed per-case F_N and F_x for the recirculation and for the mixed U ≥ 0 region.
      T7s(a) for the recirculation is therefore close to a re-grade of a seen number; the lower-layer cut barely
      touches the U < 0 cells. T7s(a) for the separated shear layer and the whole of T7s(b) have not been seen.

11. 2026-12-12. **T7s (ff14ab7) withdrawn without being run.** The coordinator did not acknowledge it: it crossed with
    the coordinator's three conditions and failed the second, because it cut and kept cells by \|R₁₂\|, the quantity
    under test, which biases F_N downward by construction. The script is kept, unrun. Two defective tests in a row
    (T5, T7r(b)) are taken as the signal to slow down: one freeze, validated on manufactured fields first.

    **T7u (A37 §3; A19), SEMI-BLIND.** Before this freeze the following had been seen: the data layout; the
    mean-velocity structure of four cases (`sketches/struct_t7u_mean.log`: the lower-layer maximum of the mean strain
    sits inside the shear layer, above U = 0); and the T7r statistics, including the recirculation F_N = 0.78.
    Script: `sketches/t7u_cell_torque.py`.
    - *Formation:* as T7r (cell integrals, first derivatives only, in Perot & Moin's notation), with two changes.
      I_yy uses Simpson's rule on the three non-uniform columns, and x-derivatives use the three-point non-uniform
      formula. Both changes came out of the synthetic check below.
    - *Region (mean velocity and geometry only):* the lower layer of column j+1 runs from its first fluid point
      + 0.05 H up to y_Um. y_Um is the height of the maximum of U over [first fluid point + 0.05 H, first fluid
      point + half the column height]. Cells are 0.2 H tall, stacked while y₂ ≤ y_Um, and every one is kept. They are
      split by the sign of U at the cell centre into separated shear layer (U ≥ 0) and recirculation (U < 0).
      Recovery is not covered.
    - *Mask for (b):* all four corners need \|U,y + V,x\| ≥ 0.1 × the maximum of \|U,y + V,x\| over column j+1's
      lower layer (the mean strain).
    - *Statistics, thresholds and resolution rule:* as T7r and T7s.
      - (a) pass: median F_N ≤ 0.10 and median F_x ≤ 0.10. Fail: median F_N ≥ 0.30.
      - (b) pass: median E ≤ 0.30. Fail: median E ≥ 0.70. If fewer than 5 cases have at least 5 valid cells, (b)
        is "not evaluated".
      - Ungraded lines: rms(I_TB)/rms(I_T) and corr(I_TB, I_T).
      - Resolution: s = 2, and every other y point; a change of more than max(20%, 0.02) makes the sub-test
        inconclusive.
    - *Precondition, built into the script:* T7u runs only if `t7u_synthetic_check.log` ends in "SYNTHETIC CHECK:
      PASS".

    **Synthetic validation** (`sketches/t7u_synthetic_check.py` and `.log`, part of this freeze).
    - *Fields.* Manufactured on the 29 cases' real column layouts (x positions and y grids only):
      - mean flow from a stream function, so continuity holds exactly;
      - shear-layer sharpness a = 3 and a = 8 (\|U_y\| up to about 8, like the steep α = 0.5 hills);
      - field 1: an exact scalar eddy viscosity;
      - field 2: the same, plus an imposed normal-stress difference D.
      Reference values are the exact cell integrals of the analytic fields.
    - *History, kept in the repository.*
      - v1 FAILED at a = 8 (`t7u_synthetic_check_v1_FAIL.log`): the trapezoid I_yy biased F_N by +5.4%. Fixed with
        Simpson's rule.
      - v2 FAILED at a = 8 (`_v2_FAIL.log`). F_x was 12-14% low, the O(Δx²) limit on a sharp tilted layer with
        columns 0.21 H apart. E on field 2 could not be resolved because the imposed D was at the method's own noise
        floor. Fixed by the three-point non-uniform derivative and by sizing D so that E_ref is about 0.5-0.8, near
        the grading lines.
      - **Tolerance change for the coordinator to accept or reject:** the F_x tolerance went from max(10%, 0.01) to
        **max(15%, 0.02 absolute)**, because F_x is graded only against 0.10. All other tolerances are unchanged.
    - *v3 PASSES every check:*
      - F_N within 0.6% of reference.
      - F_x 5-14% low.
      - E on the exact eddy-viscosity field 0.012-0.038, against ≤ 0.05.
      - E on the imposed field within 7.4% of reference.
      - Torque ratio on field 1: 0.973-0.996.
    - *Known biases of the method, stated before the run:*
      - F_x reads low by up to about 14% in sharp layers, a bias toward passing (a).
      - E has a floor of about 0.04 on an exact Boussinesq field, so E ≤ 0.05 cannot be resolved.
      - In sharp layers, an imposed E is recovered to within 7.4%, in the measured cases from below.
    - *What a fail means:* as stated for T7r in amendment 8.

12. 2026-12-12, outcome of the single run of T7u. Coordinator GO at 19:40 UTC. The F_x tolerance change was accepted,
    with a near-line rule added: a graded F_x median within 15% of a line, or an E median within 8% of one, is
    reported as inconclusive. Script at d61cc14, unchanged; log `sketches/t7u_cell_torque.log`. All **screen-grade
    and semi-blind**. The verdicts below apply the frozen rules and then the near-line rule.
    - **T7u(a), recirculation: FAIL.**
      - Median F_N = 0.723 and F_x = 0.199 over 29 cases. Resolution variants: F_N 0.723 / 0.723; F_x 0.175 / 0.202.
      - Neither F_x nor F_N is near a line.
      - In the reversed-flow region, the normal-stress-difference torque is about 0.7 times the ∂_yy R₁₂ torque,
        whatever the region rule (T7r gave 0.78).
      - The cases split by geometry. The steep α = 0.5 hills give F_N 0.14-0.35 in their small recirculation cells,
        the gentler hills 0.49-1.14.
    - **T7u(a), separated shear layer (U ≥ 0, lower layer): PARTIAL.**
      - Median F_N = 0.205 and F_x = 0.045 over 29 cases. Variants: F_N 0.205 / 0.208, F_x 0.048 / 0.045. Not near
        a line.
      - Here too the cases split by geometry. Most give F_N 0.15-0.29; the long steep α = 0.5 hills give 0.38-0.85.
    - **T7u(b), separated shear layer: INCONCLUSIVE (resolution)**, by the frozen rule.
      - Median E = 0.224, but the x-variant gives 0.286, a change of 0.062 against the allowed 0.045. The 0.286 is
        also within 8% of the 0.30 pass line.
      - Every variant is below the pass line.
      - Ungraded: median rms(I_TB)/rms(I_T) = 1.05 and corr(I_TB, I_T) = 0.97. With ν_t taken from the data, the
        scalar eddy viscosity reproduces the shear-layer torque to about 20-30% in rms.
    - **T7u(b), recirculation: INCONCLUSIVE (resolution)**, by the frozen rule.
      - Median E = 2.56; variants 4.35 (x) and 2.86 (y). Only 21 cases have enough valid cells.
      - **Every variant lies at least 3.6 times above the 0.70 fail line.**
      - Ungraded: rms(I_TB)/rms(I_T) = 2.37 and corr = 0.36. A pointwise scalar ν_t taken from the data gives a
        reversed-flow torque more than twice the true one and weakly correlated with it.
      - Caution: in the recirculation ν_t = −R₁₂/(U,y + V,x) divides by a weaker strain, so E there combines the
        misalignment that A19 asserts away with the ill-conditioning of that division. The test does not separate
        the two.
    - **Recovery: not covered.**
    - **Reading** (screen-grade, for the ledger, not a law).
      - Rows A37 §3 and A19 are **tested in the recirculation and contradicted** there. The torque carried by the
        normal-stress difference is of the same order as the shear term's. A scalar eddy viscosity, even at the
        data's own ν_t level, does not reproduce that torque; resolution is not settled, but every variant is far
        beyond the fail line.
      - In the separated shear layer, N carries about 20% (most hills) to 85% (long steep hills) of the shear term,
        and the Boussinesq choice tracks the torque to about 20-30%.
      - So the part of a 2-D closure that no parallel or thin-layer row can test (A36, A37) is a leading-order part
        of the reversed-flow region in these 29 flows.

13. 2026-12-12. **T6b frozen (SEMI-BLIND).** It tests the premise behind T6's A15 reading: that the unforced and
    weakly forced MRE wakes share a mean shape. The test uses the mean-deficit profiles the coordinator digitised from
    TAM 829 fig. 4 (`data/plane_wake_moser1998/fig4_mean_deficit.csv`, on main). The coordinator had already reported
    a maximum difference of 1.8% of the peak deficit, so the outcome is largely known.
    - *Statistic:* M is the maximum over weakly forced stations of \|ΔdU/U0\|, with the unforced profile
      interpolated, over the common range only, in units of the peak deficit.
    - *Tolerance:* the amendment-4 tolerance. **Pass:** M ≤ 0.02. **Fail:** M ≥ 0.05.
    - *Resolution:* every other unforced point; a change of more than 0.005 makes it inconclusive.
    - *Reported:* the reading uncertainty and the README's unreadable gap (y/b 0.75-1.20 for the dashed line).
    - *If it passes,* T6's wake pair becomes a committed-data instance of A15 failing for the normal stresses: the same
      mean shape within 2%, but v'² differing by 2.4 times after growth-rate scaling. That reading is limited to the
      stations compared.

14. 2026-12-12, outcome of the single run of T6b. Coordinator GO at 19:47 UTC, with two wording conditions. Script at
    3644faf, unchanged; log `sketches/t6b_wake_mean_premise.log`. Screen-grade and semi-blind.
    - **T6b PASS by the frozen rule.** M = 0.0181 of the peak deficit, at y/b = 0.70; the combined reading uncertainty
      there is 0.021. rms over 19 stations is 0.0101. The thinned grid gives the same M.
    - **Wording condition 1.** The 0.02 pass line sits at about the reading uncertainty of a difference (1-1.5% per
      curve). The pass means **no difference resolved by the digitisation**, not "equal to 2%".
    - **Wording condition 2.** The compared stations are y/b 0.05-0.70 and 1.25-1.45; the outer flank 0.75-1.20 is
      unreadable for the dashed curve and **is not compared**. The largest difference found is at the last inner
      station, 0.70. The unforced/strongly forced pair has its largest difference at the same height. So the region
      where the weak pair would most likely differ is exactly the one not compared.
    - **Consequence for T6's A15 reading.** Over the compared stations, the unforced and weakly forced wakes show no
      mean-shape difference resolvable at about 2%. Their β-scaled v'² differs by 2.4 times (T6). This is a
      committed-data instance, limited to those stations and to the digitisation's resolution, of a mean shape that
      does not fix the normal stresses (A15 for non-momentum components). The momentum flux −u'v' collapses under
      the growth-rate scaling, as A36 requires (README, fig. 6d).

15. 2026-12-12. **T8 frozen (A33: self-similarity of free-shear stress profiles).** Script
    `sketches/t8_mixing_layer_similarity.py`.
    - *Blindness:* only the file structure has been seen (stations, point counts, columns). No value has been looked
      at by this line.
    - *Data:* Mehta (1991), AGARD SHL02. Mixing layers at r = 0.5, 0.6, 0.7 are graded. r = 0.8 and 0.9 are
      reported but ungraded, because per the README the paper calls only r ≤ 0.7 self-similar.
    - *Stations:* x = 111-267 cm, the paper's linear-growth range.
    - *Quantities:* u'², v'² and \|u'v'\| over Uo², against ζ. For each:
      - D is the spread of the peak, taken as the maximum of a 5-point running mean, across the five stations;
      - S is the largest station rms departure from the mean profile on \|ζ\| ≤ 1, in units of the mean peak.
    - **Pass:** every graded D and S ≤ 0.10. **Fail:** any graded D ≥ 0.25.
    - *Resolution:* a 3-point running mean; a change of more than 0.02 absolute makes it inconclusive.
    - *Meaning:*
      - Pass: A33 holds for the stresses of this flow in this range, in one facility.
      - Fail: the stresses had not reached one similarity form over the stations in which the spreading rate is
        measured. Spreading-rate targets would then rest on a state the profiles have not reached.
      - Neither outcome tests other free-shear flows.
    - *No synthetic check:* T8 takes no derivatives, only running means, interpolation and peaks.

16. 2026-12-12, outcome of the single run of T8 (coordinator GO 19:49 UTC; script at 520c7ab, unchanged; log
    `sketches/t8_mixing_layer_similarity.log`). Screen-grade.
    - **T8 INCONCLUSIVE (resolution), by the frozen rule.** At r = 0.7 the peak spread D changes by 0.024 for u'², 0.032
      for v'² and 0.023 for \|u'v'\| when the running mean goes from 5 to 3 points. The allowed change is 0.02.
    - Graded values with the 5-point mean (3-point in brackets):

      | r | quantity | D | S |
      |---|---|---|---|
      | 0.5 | u'², v'², \|u'v'\| | 0.060, 0.067, 0.077 (0.043, 0.072, 0.082) | 0.033-0.053 |
      | 0.6 | u'², v'², \|u'v'\| | 0.099, 0.136, 0.165 (0.100, 0.121, 0.166) | 0.027-0.060 |
      | 0.7 | u'², v'², \|u'v'\| | 0.141, 0.141, 0.170 (0.111, 0.109, 0.147) | 0.049-0.071 |

      - Under either smoothing, no graded D reaches the 0.25 fail line and every graded S is ≤ 0.071.
      - **No peak is monotone in x at any r.** The station-to-station spread looks like scatter, not a drift toward a
        different state.
      - At r = 0.5 every graded value is within the pass lines under both smoothings.
    - **Ungraded, r = 0.8 and 0.9.** D is 0.25-1.0 and S 0.12-0.56. The first station of the range (x = 111 cm)
      carries peaks 1.3-2 times the later ones, consistent with the splitter-plate wake that the README names.
    - **Measurement scatter (the coordinator's request).** No committed file (README, data headers, or the AGARD
      source text) states the paper's uncertainty for the stresses, so D and S cannot be read against a quoted
      scatter. That gap is recorded as open. The obtainable comparison is the r = 0.5 case, where the paper calls
      the flow self-similar and D is 0.04-0.08: the station-to-station scatter of this facility is at least that
      large. That reading is post hoc and is not graded.
    - **Row A33.** For the mixing layer at r = 0.5-0.7, the stress profiles collapse in shape to S ≤ 0.07. Their peaks
      scatter by 4-17% between stations with no trend. Not graded beyond "inconclusive".

17. 2026-12-12. **T9 frozen (A30: small-scale isotropy of the dissipation tensor).** Script
    `sketches/t9_dissipation_isotropy.py`.
    - *Blindness:* blind to values. Only file structure was looked at (headers, column names, READMEs; loader shapes
      checked).
    - *Statement in testable form:* local isotropy needs the dissipation anisotropy to be small compared with the
      stress anisotropy.
      - d_ij = ε_ij/(2ε) − δ_ij/3 and b_ij = ⟨u_i u_j⟩/(2k) − δ_ij/3, with ε = ε_kk/2.
      - The statistic is ρ = \|d_ij\|/\|b_ij\|, which is sign-free.
    - *Data:*
      - Channel at Re_τ 550, 950 and 2000 (Hoyas & Jiménez). Component 12: ε from the k budget, ε₁₂ from the u'v'
        budget, b₁₂ from uv'⁺ and the rms values.
      - ZPG boundary layer at Re_θ 4000 and 6500 (Sillero et al.). Components 11, 22 and 33: ε_αα is −column 7
        ("Dissip") of each diagonal budget, and ε is half their sum. b_αα comes from the rms columns of the 28-column
        profile file. Each quantity is used on its own grid.
    - *Graded points:* y/δ ∈ {0.1, 0.2, 0.3, 0.5}, kept where y⁺ ≥ 30. *Ungraded:* y⁺ = 5 and 15.
    - **Pass:** every ρ ≤ 0.20. **Fail:** any ρ ≥ 0.60.
    - *Resolution:* every other source point; a change of more than 0.02 absolute makes it inconclusive.
    - *Structure check printed first:* each dissipation column must be one-signed over the graded range.
    - *Meaning:*
      - Pass: an isotropic dissipation tensor is consistent with these wall flows away from the wall. A rule may then
        close ε_ij by ε alone there.
      - Fail: the small scales carry anisotropy comparable to the large ones, so ε_ij needs its own anisotropy
        closure, and A27 (scale separation) is also strained at these Reynolds numbers.
    - *Conventions assumed:* the budget dissipation terms are ε_ij = 2ν⟨∂_k u_i ∂_k u_j⟩ with the same factor in the
      k budget (Hoyas & Jiménez and Sillero conventions), and ρ is sign-free. A factor-2 error in ε₁₂ would show up
      as a uniform factor in the channel ρ.
    - *No synthetic check:* T9 takes no derivatives.

18. 2026-12-12, outcome of the single run of T9. Coordinator GO at 19:55 UTC. Script at 721dd09, unchanged; log
    `sketches/t9_dissipation_isotropy.log`. Screen-grade.
    - **T9 PARTIAL** (A30).
      - In the graded region (y⁺ ≥ 30, y/δ 0.1-0.5), ρ = \|d\|/\|b\| runs from 0.014 to 0.373.
      - No point reaches the 0.60 fail line; many exceed the 0.20 pass line.
      - The thinned grid changes ρ by at most 0.002.
      - Every dissipation column is one-signed.
      - By component:
        - channel 12: 0.17-0.37;
        - ZPG 11: 0.15-0.30;
        - ZPG 22: 0.19-0.31;
        - ZPG 33: 0.01-0.37, smallest near the wall and largest at y/δ = 0.5, where b₃₃ itself is small.
      - Ungraded near the wall: at y⁺ = 5, ρ ≈ 1.0-1.5, so the dissipation is as anisotropic as the stresses. At
        y⁺ = 15, ρ = 0.04-0.05 for channel 12 and 0.81-0.88 for the ZPG diagonals.
    - **Reynolds-number trend at fixed y/δ** (the coordinator's item 1; local isotropy is a high-Re statement).
      - Channel 12, from Re_τ 550 to 950 to 2000:

        | y/δ | 550 | 950 | 2000 |
        |---|---|---|---|
        | 0.2 | 0.36 | 0.30 | 0.21 |
        | 0.3 | 0.33 | 0.27 | 0.18 |
        | 0.5 | 0.32 | 0.25 | 0.17 |

        At y/δ = 0.1 the trend is not monotone (0.33, 0.37, 0.30).
      - ZPG, from Re_θ 4000 to 6500:
        - 11 and 22 fall at y/δ 0.1-0.2 (for example 22: 0.31 → 0.22), are flat at 0.3, and are flat or slightly up
          at 0.5;
        - 33 is mixed (0.22 → 0.37 at y/δ 0.5).
      - Reading: in the channel the dissipation becomes more isotropic relative to the stresses as Re rises, as the
        high-Re statement expects. **The Partial at these Reynolds numbers does not refute the high-Re limit.** The
        boundary layer shows the same trend only in the inner part of its outer region.
    - **Normalisation check** (the coordinator's item 2; post-hoc diagnostic, `sketches/diag_t9_normalisation.py`
      and `.log`, not part of the frozen test).
      - The committed files hold no same-run k budget for the Sillero diagonals. Half the sum of the three Sillero
        "Dissip" columns at Re_θ 4000 is therefore compared with the k-budget ε of a different DNS (Schlatter & Örlü,
        Re_θ 4060) at the same y/δ99. The ratio is 0.92-0.95. There is no factor-2 convention error; the 5-8% gap is
        between codes, Reynolds numbers and δ99 definitions.
      - The Hoyas-Jiménez k-budget dissipation (Re_τ 950) agrees with Lee-Moser Re_τ 1000 to 0.5-3.3%.
      - **The factor convention of the channel ε₁₂ (u'v' budget) cannot be verified from committed data.** The
        channel ρ therefore carries that assumption. The physically expected pattern (ρ ≈ 1.5 at y⁺ = 5, small at
        y⁺ = 15) is consistent with it but does not prove it.

19. 2026-12-12. **T10 frozen (A32: pressure-strain as a local function of the stress and the mean gradient).** Script
    `sketches/t10_pressure_strain_locality.py`.
    - *Blindness:* blind to values. Only file structure and loader shapes were looked at.
    - *Class tested:* Π₁₂/ε = G(b₁₁, b₂₂, b₁₂, η), with η = Sk/ε and G any function. No form is assumed and no
      constant is fitted.
    - *Method:* a counterexample hunt. Two states whose four inputs agree within 5% (relative) should have the same
      Π₁₂/ε.
    - *Data:* channels at Re_τ 550, 950 and 2000 (Hoyas & Jiménez .prof, .bal.kbal and .bal.uv; p-strain is
      column 5).
      - S = P/(−uv) from the k-budget production.
      - b_ij and π = Π₁₂/ε carry the files' signs; ε = \|dissip\|.
    - *Points:* graded y⁺ ≥ 30, y/h ≤ 0.8, \|π\| ≥ 0.05. Reported ungraded: y⁺ ≥ 5.
    - *Pairs:* a pair counts only if it joins different Re_τ, or the same Re_τ with y⁺ differing by a factor of at
      least 2.
    - *Statistic:* δ = \|π₁ − π₂\|/mean\|π\| per pair. M is the maximum of δ.
    - **Pass:** at least 10 matched pairs and M ≤ 0.20. **Fail:** at least 3 pairs with δ ≥ 0.50. Fewer than 10
      pairs: **not evaluated**. Otherwise partial.
    - *Resolution:* the thinned grid must give the same verdict, otherwise inconclusive.
    - *Meaning and limits:*
      - Pass: no counterexample in channel states away from the wall. That is weak support for locality, within one
        flow family whose log and outer states are nearly self-similar.
      - Fail: matched local states with different pressure-strain, i.e. pressure-strain depends on something
        non-local (wall echo, outer geometry).
      - Only the shear component is tested. No boundary-layer data are used: the ZPG p-strain of component 12 is not
        committed.

20. 2026-12-12, outcome of the single run of T10. Coordinator GO at 19:57 UTC. Script at f09978d, unchanged; log
    `sketches/t10_pressure_strain_locality.log`. Screen-grade.
    - **T10 PASS** (A32, graded region y⁺ ≥ 30). There are 61 matched pairs; the largest difference is M = 0.167,
      below 0.20, and no pair reaches δ ≥ 0.5. The thinned grid gives the same verdict.
    - *Ungraded, y⁺ ≥ 5:* PARTIAL. There are 92 pairs and M = 0.203, set by buffer-layer pairs at y⁺ ≈ 6-11.
    - **Reach of the hunt** (the coordinator's request; post-hoc diagnostic `sketches/diag_t10_pairs.py` and `.log`,
      using the frozen pairing function unchanged).
      - All 61 graded pairs join **different Reynolds numbers**: 44 pairs Re_τ 550 with 950, and 17 pairs 950 with
        2000. None joins two heights within one Re_τ.
      - The pairs span y⁺ 32-797 and y/h 0.036-0.49. The y⁺ ratio within a pair reaches 5.2.
      - Points per y/h bin: [0, 0.05): 4; [0.05, 0.1): 13; [0.1, 0.2): 18; [0.2, 0.4): 52; [0.4, 0.8): 35.
      - So the hunt matched states across Reynolds number at different y⁺, mostly in the outer log and outer region.
        It did not only match neighbouring log-layer points. It never matched points within one flow at different
        heights, because inside one channel the local state changes with height faster than the 5% box allows.
    - **A trend under the pass.** The largest-δ pairs are systematic, not random. At matched inputs the
      higher-Re_τ, higher-y⁺ member has the larger Π₁₂/ε (1.37-1.38 against 1.17). The inputs of that member also
      sit at the edge of the box: b₁₁ is about 5% higher and η about 4% higher. Whether this is the gradient of G
      across the 5% box or a non-local effect is not separated. A tighter box would decide it, but it would find
      fewer pairs.
    - **Data convention** (the coordinator's request). The Hoyas-Jiménez u'v' budget lists "p-strain" and "p-diff"
      as separate columns, so the pressure-velocity term is split into pressure-strain and pressure diffusion. T10
      used **p-strain alone** (column 5). The header defines only t-diff explicitly; the split is read from the
      column names.
    - **Row A32:** tested and holds in the form tested, within 20%, for the shear component of channel states at
      y⁺ ≥ 30 across Re_τ 550-2000. Support is weak: one flow family, one component.

21. 2026-12-12. The torque_score review fixes were accepted and merged by the coordinator as carried fact 37; the tool
    is offered to the lines as a pre-solve check. **T11 frozen (A28: dissipation set by the large scales,
    independent of ν).** Script `sketches/t11_dissipation_outer_scaling.py`.
    - *Values partly seen:* T2 and the T9 diagnostic printed ε⁺ at a few heights for some of these channels. The
      outer-scaled spread across Re_τ has not been computed.
    - *Consequence tested:* if ε is set by the large scales, then in the plane channel G_ε = εh/u_τ³ = ε⁺Re_τ is a
      function of y/h alone.
    - *Data:* channels at Re_τ 550, 950 and 2000 (Hoyas & Jiménez k budget) and 1000 and 5200 (Lee & Moser).
    - *Points:* y/h ∈ {0.2, 0.3, 0.4, 0.5, 0.6, 0.8}. D is the spread across the five channels.
    - **Pass:** D ≤ 0.10 everywhere. **Fail:** D ≥ 0.30 anywhere.
    - *Ungraded:* the Re trend, and C = εh/k^{3/2}, which mixes in T3's k scaling.
    - *Resolution:* the 2% thinned-grid rule.
    - *Meaning:*
      - Pass: the outer dissipation is ν-independent at these Re_τ. This supports the large-scale setting of ε that
        k-ε and k-ℓ rules assume, but only the outer-scaled form of it.
      - Fail: ε in the outer region still depends on Re_τ over 550-5200. Then a fixed constant in ε = C k^{3/2}/ℓ with
        an outer ℓ cannot hold across this range.

22. 2026-12-12, outcome of the single run of T11. Coordinator GO at 20:04 UTC. Script at d82a545, unchanged; log
    `sketches/t11_dissipation_outer_scaling.log`. Screen-grade.
    - **T11 PASS** (A28, outer-scaled form).
      - At y/h 0.2-0.8, G_ε = εh/u_τ³ spreads by D = 1.7-8.3% across Re_τ 547-5186. The spread grows with y/h.
      - The values are not monotone in Re: the two codes interleave.
      - No resolution flag.
    - **How much of D the production accounts for** (the coordinator's point; post-hoc diagnostic
      `sketches/diag_t11_production.py` and `.log`). G_ε = G_P/(P/ε), with G_P = Ph/u_τ³.
      - y/h = 0.2: D(G_ε) = 1.7%, while D(G_P) = 11.3% and D(P/ε) = 10.6%. Their logs correlate at +0.99, so the
        variation in production is almost exactly cancelled by P/ε. **There the dissipation collapses across Re_τ
        better than the production does.** So this part of the pass is **not** implied by the production scaling plus
        T2; it is a property of ε itself.
      - y/h 0.4-0.6: D(G_ε) 4.7-6.1%, D(G_P) 4.4-4.8% and D(P/ε) 5.3-5.9%, with correlations +0.44 to +0.69. The two
        cannot be separated there, so the pass is largely implied by the outer scaling of production, as the
        coordinator said.
      - y/h = 0.8: D(G_ε) 8.3%, D(G_P) 7.1%, D(P/ε) 11.6%. Here P/ε is only 0.40-0.45, so ε is mostly supplied by
        transport.
    - **Ungraded, the k-based form.** C = εh/k^{3/2} falls steadily with Re_τ at every y/h:
      - y/h 0.2: 2.24 → 1.71 (−24%);
      - y/h 0.5: 1.40 → 1.15 (−18%);
      - y/h 0.8: 1.48 → 1.21 (−18%).

      ε is outer-scaled but k is not (T3's growth of k⁺ reaches the outer region). So the form ε = C k^{3/2}/ℓ, with ℓ
      an outer length fixed in units of h and one constant C, drifts by about 18-24% over Re_τ 550-5200. This is a
      printed but ungraded number. A frozen test would have to be declared before it counts.
    - **Row A28:** tested. In the outer-scaled form ε = u_τ³/h × f(y/h) it **holds to 8%** over Re_τ 550-5200. In the
      k-based form with an outer length it **drifts by 18-24%** (ungraded).

23. 2026-12-12. **T12 frozen (A21: the thin-layer approximation).** Script `sketches/t12_thin_layer.py`, with the
    synthetic check `sketches/t12_synthetic_check.py` and its log.
    - *Blindness:* blind to values. Only the layout of the Coleman columns was looked at: 121 stations at
      Δx ≈ 0.05 Y, a shared y grid, and P present in cases B and C.
    - *Equation and terms.* The steady 2-D mean x-momentum equation is
      U U_x + V U_y = −P_x + ∂_y(νU_y − R₁₂) − ∂_x R₁₁ + νU_xx.
      The thin-layer form keeps U U_x + V U_y = −dP_e/dx + ∂_y(νU_y − R₁₂) and drops two terms:
      - (i) ∂_x R₁₁;
      - (ii) the change of the pressure gradient across the layer, P_x(y) − P_x(δ). The y-momentum equation ties this
        to R₂₂ and to streamline curvature.

      νU_xx is reported, ungraded.
    - *Ratios*, per station over 0 < y ≤ δ₉₉.₅(x):
      - F1 = rms ∂_x R₁₁ / rms ∂_y(νU_y − R₁₂);
      - F2 = rms(P_x(y) − P_x(δ)) / rms ∂_y(νU_y − R₁₂).
    - *Geometry.* The Coleman flow is a flat plate: separation is forced by suction and blowing on the top boundary.
      **No wall curvature or slope enters.** The hills are not used here; their columns start at separation and carry
      no P.
    - *Regions*, by the surface C_f of each case: upstream of the first downward zero, the bubble (to the last upward
      zero), and recovery.
    - *Cases:* B and C are graded. Case A has no P, so it gets F1 only, ungraded.
    - *Grade*, per region and case, on the medians over stations:
      - **PASS:** F1 ≤ 0.10 and F2 ≤ 0.10.
      - **FAIL:** either ≥ 0.30.
      - A median within 8% of a line counts as NEAR.
      - The base grid, the x-variant (stations ±2) and the y-variant (every other point) must agree on the grade.
      - The region's verdict is the weaker of the two cases.
    - *Synthetic check* (committed before it was run).
      - Manufactured fields on case C's layout, against exact derivatives. They PASS in all three regions: F1 and F2
        within 0.2% of reference.
      - v1 crashed because of a sign error in the manufactured C_f, which left no bubble stations; it is kept as
        `t12_synthetic_check_v1_CRASH.log`.
      - The manufactured layer is smoother than a real separated layer. Resolution on real data is checked by the
        grade-agreement rule, not by the synthetic check.
    - *Meaning:*
      - Pass in a region: thin-layer marching is consistent with the data there.
      - Fail upstream: the adverse-gradient layer just before separation already violates the thin-layer form at a
        level a marched solver cannot absorb.
      - Fail in the bubble or recovery: expected, and this measures by how much.

24. 2026-12-12, outcome of the single run of T12. Coordinator GO at 20:08 UTC. Script at fdbf31b, unchanged; log
    `sketches/t12_thin_layer.log`. Screen-grade.
    - **T12 FAIL in all three regions**, by the frozen rule, for both graded cases (B, C). Base, x and y variants
      agree everywhere.

      | Region | Case B: F1, F2 | Case C: F1, F2 |
      |---|---|---|
      | upstream | 0.18, 0.42 | 0.16, 0.47 |
      | bubble | 0.22, 0.33 | 0.26, 0.37 |
      | recovery | 0.16, 1.12 | 0.17, 1.30 |

      - Case A, F1 only and ungraded: 0.065 upstream, 0.87 in the bubble, 0.060 in recovery.
      - νU_xx is negligible: at most 0.0014 of the retained term.
    - **How the layer edge is found** (the coordinator's point 1). δ₉₉.₅ is taken from the surface file. It is the
      99.5% thickness of the *generalised* velocity, the integral of the vorticity from the wall (Coleman et al. 2018,
      eq. 3.1, per the source README). It is not a thickness on U, which is not uniform above the layer under the
      transpiration profile.
      - **F2 is very sensitive to this edge** (post-hoc diagnostic `sketches/diag_t12_upstream.py` and `.log`). With
        the reference edge and rms layer at 0.5, 0.8, 1.0 and 1.2 δ, upstream F2 is 0.02-0.03, 0.16-0.24, 0.42-0.47
        and 0.63-0.67. F1 changes much less: 0.10-0.12, 0.16-0.17, 0.16-0.18 and 0.16-0.18.
      - The across-layer change of P_x therefore sits in the outer part of the layer, where the retained term
        ∂_y(νU_y − R₁₂) goes to zero.
      - Only about 11-15% of that change (median 0.15 in B, 0.11 in C) is what the thin-layer y-momentum, P + R₂₂ =
        const, would give. The rest comes from the mean-flow (streamline-curvature) terms. These are set by a pressure
        field that the top-boundary transpiration imposes at a distance Y of order 4-10 δ.
    - **Upstream region on its own** (the coordinator's point 2). The verdict there is FAIL by the rule, but it has
      to be read with the profile along x (diagnostic b):
      - Far upstream (x ≈ −3.9) the thin-layer form holds: F1 ≈ 0.08 and F2 ≈ 0.01 in both cases.
      - Both ratios grow steadily toward separation. F1 reaches 0.33-0.39 and F2 0.8-1.1 in the last 1-1.5 Y before
        separation.
      - The median over the upstream stations is dominated by that approach region.
      - So the upstream fail is **not** a failure of the method on a near-equilibrium layer. The method passes it
        (x ≈ −3.9) and fails it progressively as the layer approaches separation.
      - Part of the F2 excess is specific to this configuration: an imposed outer pressure field with a length scale
        of a few δ.
      - F1 (∂_x R₁₁ against the stress gradient), which does not depend on the edge, exceeds 0.30 over the last
        about 1 Y. That is a physical departure from the thin-layer form before separation.
    - **Row A21:** tested. The thin-layer x-momentum form holds far upstream (F1 ≈ 0.08, F2 ≈ 0.01). It degrades
      steadily through the adverse-gradient approach to separation, where ∂_x R₁₁ reaches about 0.3-0.4 of the
      retained stress gradient. It fails in the bubble and recovery. F2 is edge-dependent and is partly set by the
      transpiration geometry.

25. 2026-12-12. **T13 frozen (A28 in its k-based form, ε = C k^{3/2}/ℓ with ℓ a fixed fraction of the outer length
    and one C).** Script `sketches/t13_k_based_dissipation.py`.
    - *Blindness:* **SEMI-BLIND** for the channel, because T11 printed C = εh/k^{3/2} (ungraded, −18% to −24% over
      Re_τ 550-5200). **BLIND** for the pipe: only loader shapes and the Re_τ values from the grids were seen.
    - *Statistic:* C = εh/k^{3/2} at y/h ∈ {0.2, 0.3, 0.4, 0.5, 0.6, 0.8}. D is the spread across Reynolds numbers
      within each geometry.
    - *Data:*
      - Channel: Re_τ 550, 950 and 2000 (Hoyas & Jiménez) and 1000 and 5200 (Lee & Moser).
      - Pipe: Re_τ 360, 550 and 1000 (El Khoury et al.). Re_τ 180 is reported, ungraded.
      - Couette: not graded. Only Re_τ ≈ 500 has ε committed directly. Pirozzoli's Couette ε would have to be
        reconstructed from digitised production excess, which is not done here.
    - **Pass:** D ≤ 0.10 everywhere in a geometry. **Fail:** D ≥ 0.20 anywhere in it.
    - *Ungraded:* the slope d ln C/d ln Re_τ at each point.
    - *Resolution:* the 2% thinned-grid rule.
    - *Meaning:*
      - Fail: a k-length closure whose length is a fixed fraction of h needs a Reynolds-dependent constant over this
        range, because k carries Re-dependence that ε does not (T3, T11).
      - Pass in the pipe but not in the channel would point to a geometry difference.

26. 2026-12-12, outcome of the single run of T13. Coordinator GO at 20:10 UTC. Script at e7bde78, unchanged; log
    `sketches/t13_k_based_dissipation.log`. Screen-grade.
    - **T13 channel FAIL** (semi-blind). Over Re_τ 547-5186, D = 0.195-0.268 at every y/h, and C = εh/k^{3/2} falls
      monotonically at every height. The slope d ln C/d ln Re_τ is −0.088 to −0.121.
      - *Code-to-code floor* (the coordinator's request). At the nearest pair of Reynolds numbers, HJ 950 against
        LM 1000, the two codes' C differ by 4.2-4.6% at every y/h: for example 2.088 against 2.003 at y/h 0.2, and
        1.336 against 1.278 at 0.5. The 7% Reynolds-number difference accounts for about 0.7% of that.
      - So the code floor is about 3.5-4%, against a drift of 20-27%. The drift is far above it.
    - **T13 pipe PASS** (blind). Over Re_τ 361-999, **a range under a factor of three**, D = 0.022-0.097.
      - The pass is marginal where it matters. At y/h 0.2-0.3 the pipe's slope (−0.093 to −0.096) is the same as the
        channel's (−0.10 to −0.12), and D = 0.096-0.097 sits on the 0.10 line only because the range is short.
        Extrapolated at that slope to the channel's range, it would be about 0.2.
      - At y/h 0.5-0.8 the pipe's slope is −0.005 to −0.045, smaller than the channel's (about −0.09). That is a
        possible geometry difference in the outer core, not established by three Reynolds numbers.
      - Re_τ 181, ungraded, breaks the trend (C at y/h 0.2 is 2.33, below Re_τ 361's 2.55), as low Re can.
    - **Couette:** not graded, since only one Reynolds number has ε committed.
    - **Row A28, k-based form:** tested. In the channel, ε = C k^{3/2}/ℓ with ℓ ∝ h and one C **fails**: C drifts by
      20-27% over Re_τ 550-5200, at about −0.1 per e-fold of Re_τ, while the outer-scaled ε alone holds to 8% (T11).
      The pipe shows the same slope near the wall-side outer layer over its shorter range. The drift is carried by k,
      which keeps growing with Re_τ (T3), not by ε.

27. 2026-12-12. **T14 frozen (A7: statistical symmetry; with A35, the convergence of the averages).** Script
    `sketches/t14_duct_diagonal_symmetry.py`.
    - *Blindness:* blind to values. Only the npz keys and shapes were seen.
    - *Data:* the square-duct quadrant maps at Re_τ 150, 227, 519 and 1055 (Pirozzoli et al. 2018). Per the README
      they are folded by the authors onto one quadrant "using the duct symmetries".
    - *What is tested:* the diagonal reflection y ↔ z. Under it, U(y, z) = U(z, y), V(y, z) = W(z, y) and
      uv(y, z) = uw(z, y). The ratios are:
      - a_U, the maximum U asymmetry over max U;
      - a_S, the secondary-flow asymmetry over max \|V, W\|. This is the stringent one, since the secondary flow is
        1-2% of bulk;
      - a_uv, the uv/uw asymmetry over max \|uv\|.
    - **NOT TESTABLE** if a_U < 1e-10 in every case, meaning the files are also folded over the diagonal.
    - **Pass:** a_U ≤ 0.005, a_S ≤ 0.10 and a_uv ≤ 0.05 in every case.
    - **Fail:** a_U ≥ 0.015, a_S ≥ 0.30 or a_uv ≥ 0.15 in any case.
    - *Reported:* rms values, and the result without the outermost row and column. No resolution variant: the
      comparison is pointwise on one grid.
    - *Meaning:*
      - Pass: the averaged statistics carry the diagonal symmetry to the stated level.
      - Fail: either the symmetry is broken in the mean (A7), or the averages are not converged at the level of the
        secondary flow (A35). The test does not separate the two; a drop of the asymmetry with Re would point to
        averaging.

28. 2026-12-12, outcome of the single run of T14. Coordinator GO at 20:11 UTC. Script at 37fbd5f, unchanged; log
    `sketches/t14_duct_diagonal_symmetry.log`. Screen-grade.
    - **T14 FAIL by the frozen rule.** It is triggered by a single statistic, a_uv = 0.157 at Re_τ 150, against a
      fail line of 0.15. The files are not diagonal-folded: a_U ≫ 1e-10, so the test applies.

      | Re_τ | a_U (max / rms) | a_S (max / rms) | a_uv (max) |
      |---|---|---|---|
      | 150 | 0.0118 / 0.0043 | 0.254 / 0.068 | 0.157 |
      | 227 | 0.0065 / 0.0020 | 0.093 / 0.029 | 0.078 |
      | 519 | 0.0024 / 0.0008 | 0.049 / 0.016 | 0.030 |
      | 1055 | 0.0143 / 0.0064 | not available | not available |

      At Re_τ 1055 the secondary-flow and uv columns are not available, as the README says.
    - **Where the maxima sit** (post-hoc diagnostic `sketches/diag_t14_locations.py` and `.log`, the coordinator's
      request).
      - At Re_τ 150, 227 and 1055 every maximum is in the **near-wall** zone (within 0.2 h of one wall), away from
        the corner. At Re_τ 519 the S maximum is in the core.
      - The **corner** zone has the smallest asymmetry: rms a_U 0.0005-0.0014, rms a_S 0.007-0.014.
      - Zone rms values are 3-10 times below the maxima. At Re_τ 150 they are near-wall 0.054/0.080/0.042 (U/S/uv),
        bisector 0.035/0.057/0.041 and core 0.036/0.066/0.040; the U values there are ×0.1.
      - So the poorly resolved corner is **not** where the asymmetry is. It is spread along the walls and through
        the core.
    - **What the data say about averaging and the fold.** The source README reads: "Statistics averaged in time and
      along the duct, and folded onto the lower-left quadrant (−1 < y/h, z/h < 0) using the duct symmetries." It
      gives no averaging time, and it does not say whether the diagonal was used in the fold. The data show it was
      not. The paper was not read.
    - **Reading.** The asymmetry falls by a factor of 5-10 from Re_τ 150 to 519 (a_U 0.0118 → 0.0024, a_S
      0.25 → 0.05), then rises at 1055 (a_U 0.014). A broken mean symmetry (A7) would not change like that with Re.
      Unconverged averages (A35) would, with a different averaging effort per case. The frozen test cannot separate
      the two, so the FAIL is recorded as a fail of "**A7 or A35** at the level of the secondary flow". On this
      evidence, finite averaging is the more likely of the two.
    - **What it means for use of these data:** the duct secondary flow, which is only 1-2% of bulk, is uncertain to
      about 5-25% (maximum) or 2-7% (rms) of its own size at Re_τ ≤ 519, as judged by its diagonal asymmetry. Any rule
      scored on the square-duct secondary flow should carry that band.

29. 2026-12-12. **T15 frozen (A24: does an overlap layer with y dU/dy = u_τ/κ exist? A25: is its level universal?).**
    Script `sketches/t15_overlap_layer.py`, with the synthetic check `sketches/t15_synthetic_check.py` and its log.
    - *Blindness:* blind to the Ξ values. Only column layouts were seen.
    - *Indicator:* Ξ = y⁺ dU⁺/dy⁺. If a plateau exists, 1/κ is its level, and κ is a number **fitted** to the data
      named here, not taken from the literature.
    - *Data* (Re_τ ≥ 2000 only):
      - channel, Lee & Moser 5200, tabulated dU⁺/dy⁺;
      - channel, Hoyas & Jiménez 2000, −Ω_z⁺;
      - ZPG boundary layer, Sillero Re_θ 6500 (Re_τ ≈ 2000), `dumdy`;
      - pipe, Pirozzoli Re_τ 6008. This file has U⁺ only, so Ξ comes from a three-point non-uniform derivative.
    - *Window:* 30 ≤ y⁺ and y/δ ≤ 0.25. The plateau is the widest contiguous range whose Ξ spread is ≤ 5% (±2.5%).
    - **A24, per flow:** PASS if the plateau spans a ratio y₂/y₁ ≥ 3 (half a decade); FAIL if the ratio is < 1.5. The
      verdict is over all four flows.
    - **A25:** compares the plateau levels of the flows that pass A24. PASS if their spread is ≤ 3%; FAIL if it is
      ≥ 8%; NOT EVALUATED if fewer than two flows pass A24.
    - *Resolution:* every other source point; the grades must not change.
    - *Synthetic check* (committed before it was run): PASS. On the pipe grid, the numerical Ξ of a manufactured
      log-plus-wake profile is within 0.37% of exact. The plateau finder agrees with a brute-force search.
    - *Meaning:*
      - A24 fail: there is no half-decade overlap at Re_τ ≈ 2000-6000 in these flows, so the log law used as a rule's
        wall constraint (L1 of requirements.md) is a statement about a range the data do not show at this tolerance.
      - A25 fail: the overlap constant differs between flows, so one κ cannot serve channel, pipe and boundary layer.

30. 2026-12-12, outcome of the single run of T15. Coordinator GO at 20:14 UTC. Script at 4cf7df4, unchanged; log
    `sketches/t15_overlap_layer.log`. Screen-grade. The thinned grid gives the same grades.
    - **A24 PARTIAL.** Per flow, with the post-hoc details from `sketches/diag_t15_plateaus.py` and `.log`:

      | Flow | Plateau y⁺ | Plateau y/δ | Ratio | Level Ξ (1/Ξ) | Spread; rms | Grade |
      |---|---|---|---|---|---|---|
      | channel LM, Re_τ 5200 | 194-1050 | 0.037-0.202 | 5.41 | 2.603 (0.384) | 0.050; 0.010 | PASS |
      | pipe Pirozzoli, Re_τ 6008 | 204-736 | 0.034-0.123 | 3.62 | 2.760 (0.362) | 0.050; 0.012 | PASS |
      | channel HJ, Re_τ 2000 | 51-123 | 0.026-0.061 | 2.40 | 2.349 (0.426) | 0.049; 0.016 | PARTIAL |
      | ZPG Sillero, Re_θ 6500 | 53-127 | 0.027-0.064 | 2.40 | 2.324 (0.430) | 0.048; 0.015 | PARTIAL |

      A half-decade plateau within ±2.5% exists at Re_τ ≈ 5000-6000. At Re_τ ≈ 2000 the plateau spans only a factor
      of 2.4, and it sits lower (y⁺ 50-125, y/δ < 0.065).
    - **A25 PARTIAL.** The two passing flows' levels differ by 5.9%: 2.603 in the channel against 2.760 in the pipe,
      i.e. 1/Ξ = 0.384 against 0.362. That is between the 3% pass line and the 8% fail line.
      - As the coordinator noted, a plateau defined by a 5% spread fixes its level only to about ±2.5%. The 3% pass
        line therefore sits at the resolution of the plateau definition, and a pass could not have been told from
        noise. The 5.9% difference is about twice that resolution.
      - The flows that only partly pass at Re_τ ≈ 2000 sit 10-16% above the higher-Re levels (1/Ξ 0.43), but over a
        lower y⁺ range.
    - **Ungraded: slope of Ξ against y/δ** (the coordinator's request; the published alternative to a plateau is
      Ξ = 1/κ + c·y/δ). Ξ rises with y/δ in every flow:

      | Flow | c over the T15 window | intercept | c over y/δ 0.05-0.25 | intercept |
      |---|---|---|---|---|
      | channel LM 5200 | +0.96 | 2.48 | +0.51 | 2.55 |
      | pipe | +1.95 | 2.59 | +1.77 | 2.62 |
      | channel HJ 2000 | +1.52 | 2.40 | +1.79 | 2.36 |
      | ZPG | +3.84 | 2.24 | +4.95 | 2.05 |

      With a linear term, the channel and pipe intercepts come within 2-6% of each other (1/intercept 0.38-0.40).
      The ZPG layer's slope is 2.5-10 times larger, with a lower intercept. So the "κ" one reads depends on whether a
      plateau or a linear term is assumed. That is a modelling choice the data at these Re_τ do not settle.
    - **Rows A24, A25:** tested.
      - A24 holds over half a decade only at Re_τ ≳ 5000. In the outer part of the window Ξ has a measurable linear
        rise in y/δ in all four flows.
      - A25: channel and pipe overlap levels differ by about 6% as plateaus, about 2-6% with a linear term. The ZPG
        layer differs more, in slope and in intercept. One κ for all wall flows holds only to about 5-10% on these
        data.
      - κ values here are **fitted** to the named data.

