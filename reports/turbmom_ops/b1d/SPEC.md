# The 1-D benchmark (B1D): specification

**Status: all 117 scored rows are FROZEN WITH LIMITS** (second edition, 2026-12-22, section 12; the first edition, 119 rows,
is kept in [`edition1/`](edition1/)): 106 wall-bounded rows
(`../judge/b1d_spec_draft4_gate.md`), 5 free-shear rows and 6 transitional-roughness rows
(`../judge/b1d_f7_f5t_gate.md`; one input corrected and four wordings and five solver details settled, and two sink-flow bands and four sink-flow centres amended, after the freeze, section 12). The limits are in section 13. Run 1 (S-A and k-ω 2006) was scored under the first
edition.

This page is the whole 1-D benchmark. Nothing about 2-D or 3-D is needed
to run it, and no 2-D or 3-D result can change a score in it. It governs; `../benchmark_1d_design.md` keeps
the history, the reasons and the judge's answers. For the 1-D set this page replaces design sections 4.3, 7, 9, A1.1,
A1.3, A2.1-A2.4, 19 (N1) and 20. It keeps section 4.1 for the choice of centres and for the
floors only (with the Re_τ and u_τ floors of A1.2: 0.5% for simulations, 1% for experiments), and sections 4.2, 5 and 6, and section 19 N2, except where it says otherwise below. The parked 2-D and 3-D work is in
[`../parked_2d_3d/README.md`](../parked_2d_3d/README.md).

## 1. Purpose
Decide whether a turbulence rule is complete in 1-D. If it is not, name the flows it misses, so that the derivation can
be corrected in 1-D before anything is scaled up (owner, 2026-12-21).

## 2. What counts as 1-D
A flow belongs here only if its mean equations, with the rule's own equations, reduce **exactly** to ordinary
differential equations in one coordinate:
- fully developed flow between or inside walls, in y or r;
- an exactly self-similar layer, in the similarity coordinate, **with free-stream values that are themselves
  self-similar**. Free shear layers are solved as exact solutions of the thin-shear-layer equations at infinite Reynolds
  number, wakes also in the small-deficit limit. S is measured in flows that keep the dropped terms. In the sources' own
  stresses the normal-stress term changes S by about 12% in the round jet and 17% in the plane jet.

A flow that must be marched in x is 2-D, however thin the layer. This puts the zero- and adverse-pressure-gradient
boundary layers, the plane wall jet and the jet in co-flow in the 2-D set.

## 3. Flows

| Family | Flow | Rows | Scored quantity | State |
|---|---|---|---|---|
| F1 pressure-driven | channel | 5 | U_b⁺ | ready |
| | pipe | 12 | U_b⁺ (6), λ (6) | ready |
| | open channel | 6 | U_b⁺ | ready |
| | annulus | 12 | C_f on each wall | ready |
| F2 shear-driven | plane Couette | 6 | C_f | ready |
| | Couette-Poiseuille, four data sets | 16 | Re_τ or u_τ on each wall | ready |
| F3 rotation, curvature | spanwise-rotating channel | 12 | Re_τ on each wall | ready |
| | axially rotating pipe | 5 | λ | ready |
| | curved channel | 10 | C_f on each wall | ready |
| F4 transpiration | injection/suction channel | 2 | C_f on each wall | ready |
| F5 roughness | fully rough pipe and channel | 7 | λ (5), ΔU⁺ (2) | ready |
| | transitionally rough channel, a flow of its own | 6 | ΔU⁺ | ready |
| F6 supersonic | channel | 4 | C_f | ready |
| | pipe | 3 | C_f | ready |
| F7 free shear | plane jet | 1 | spreading rate S | ready |
| | round jet | 1 | S | ready |
| | plane wake | 1 | S | ready, flagged |
| | mixing layer (r = 0 and 0.6) | 2 | S | ready |
| F8 accelerating layer | sink flow | 6 | Re_θ (3), H (3) | ready |

"Ready" means the rows exist and are frozen with their bands: 106 rows, 81 distinct cases, in [`rows.json`](rows.json)
(which also holds the two set-aside rows, marked not scored)
(rebuilt by `tools/b1d_rows.py --check`), and the 5 free-shear and 6 transitional rows in
[`rows_f7_f5t.json`](rows_f7_f5t.json) (`tools/b1d_rows_f7_f5t.py --check`; evidence in [`rows_f7_f5t.md`](rows_f7_f5t.md)). It does not mean that any model has been scored.

**Reported, never scored:** round wake (a departure from design 4.1), mixing layer r = 0.9, homogeneous shear, strain and rotation, and isotropic decay (ordinary differential
equations in time).

**Set aside** (second edition). A case is reported, not scored, when it contradicts independent sources beyond the limits
left by a to c, and its source's own data violate, by more than those limits, a relation that is exact for that flow. All
walls of the case go together. Its error is still printed. Its source sets no part b for other sources.
- **Corenflos Couette-type flow, both walls.** The exact relation: equal wall stresses need Re_q 4950, the table has 4800.
  It contradicts the Couette rows by 24 to 26%, and no source-based limit covers that; fixed-wall points at y⁺ 11 to 57
  need u_τ 11 to 16% higher, and no single value fits the moving wall. At the fixed wall only, the two points nearest the
  wall also lie above U⁺ = y⁺ (by 11.7 and 9.2%); that depends on the probe's position and is not a ground by itself.

**The name.** A table that leaves out F7 or transitional roughness is labelled "wall-bounded 1-D". Known classes with
no data here (heated, stratified, Ekman, oscillating, Taylor-Couette) are listed with every result.

## 4. The scored number
1. Solve the rule's own 1-D equations for the row's case, driven by the input the row gives (Re_τ, flow rate or wall
   speed).
2. Solve on n and 2n intervals. They must agree within min(0.1%, w/5), or min(0.1% of |centre|, w/5) for absolute bands.
   If they do not, keep doubling. The finest grid is 25600 intervals, and the starting grid must reach it by doubling.
   An iteration that fails on a coarser grid does not end the sequence: keep doubling up to the finest grid.
3. The finest value is the score. A tenfold tighter iteration tolerance must change it by less than a tenth of that
   limit.
   The solve then goes on to at least 3200 intervals whatever the pair says. Each grid's value is printed, and the row gets the
   label "finer grid failed" or "finer grid moved more than the limit" where that happens. The label does not change the status.
   *Check solves* are the tighter tolerance and, where a flow has them, level 0, the ambient levels and the domain solves. If
   one **fails to iterate**, that grid gives no accepted pair, and the whole procedure for that start, from level 0 or the
   first ambient value, is repeated on the next grid. If only the tighter solve failed, the grid's ordinary value may still
   be the coarse half of the next pair. For ΔU⁺ the smooth and rough solves move on together. A doubled domain has twice the
   intervals and may exceed 25600; the grid it checks may not. The start is "unconverged" only if no grid up to 25600 passes.
   Every failed check solve is printed with the row. If a check solve converges and moves the value: tighter tolerance or
   sink domain, "unconverged"; ambient level or free-shear domain, the rules of that flow below.
   *Machine faults* (disk, memory, a killed process, an unreadable saved file) are never a status of the model. The solve is
   repeated with the same source and settings, and the fault and the repeat are logged. Until then the row is "not run:
   machine fault".
   *Held.* The correction is the "newton" measure of `validation/turbmom_b1d_solver_residual.py`, with its scales,
   taken with central differences. It is
   taken over every converged solve of the accepted grids, their check solves and the finer grids; side solves do not count.
   A wall row above 1e-5 is **held**, whatever its status: no score is reported for its family, and it is named, with the
   correction, above the published tables. The judge gets the record without value, centre, band or error. "Accept" if, for
   every flagged solve, adding the full correction once changes the row's quantity by less than a tenth of the step-2 limit;
   the status worked out from the record then stands. Otherwise "unconverged". The ruling is filed with the record's hash
   before any comparison is shown. Nothing is solved again.

4. **Which solution.** Symmetric flows are solved on the half domain with symmetry. Every case is solved from two starts:
   ν_t = min(0.41 u_τ d, 0.09 u_τ L), and ten times that. Here d is the distance to the nearest wall, u_τ is that wall's
   value in the reference data, and L is the half gap, the pipe radius, the open-channel depth, or the layer thickness
   for the sink flow. For two-equation models k = u_τ²/0.3 where that ν_t is above ν, falling as d² to the wall, and
   ω = k/ν_t.
   - Free shear layers use the starts and the laminar test given under "Free shear" below instead.
   - A solution is **laminar** if its largest ν_t/ν anywhere is below 1. It is not the answer to a turbulent row. For a model that transports the Reynolds stresses ν_t is k/ω here (laminar if the largest k/(ων) is below 1 everywhere); the largest |shear stress|/(ν |mean strain|) is printed beside, and a turbulent row where that is below 1 is named "turbulent, shear stress below viscous". Algebraic stress models are not covered by this sentence.
   - Both starts turbulent and equal within the limit of step 2: the finest-grid value of the first start, at the
     ordinary tolerance, is scored.
   - Both turbulent and different, or one turbulent and one laminar: "not unique". Both values are printed.
   - Both laminar: "laminar".
   - Either start fails step 2 or 3, or has no accepted grid up to 25600: "unconverged", whatever the other start gives.
   - Each row is judged on its own quantity with its own limit, so two rows of one case (two walls, or Re_θ and H) may have
     different statuses. The sink flow's ambient and domain tests still use both Re_θ and H.

### Settings that decide a verdict
- **Rotation (rotating channel, rotating pipe).** One rule for every model: the equations are written in the frame in
  which the walls are at rest, and vorticity and strain rate are those of the velocity in that frame. The Coriolis force
  enters the mean momentum of every model. A model whose stress is an eddy viscosity times the strain rate gets nothing
  more. Every model that gives the normal stresses separately also uses the exact Coriolis terms in its stress equations,
  or in those its algebraic relation is derived from, and the absolute vorticity wherever vorticity appears. This is not
  optional. Models built on strain rate alone do not depend on this choice; S-A and SST do. Their
  inertial-frame vorticity result is printed beside the score and never scored.
- **Curved channel.** One-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from
  the missing cells as well as from the rule. This is printed with the row. U_b in Re_b and C_f is the r-weighted mean,
  ∫U r dr/(r_c H), which the reference's own data hold at 1; the plain gap mean is up to 0.2% lower. The result with the plain
  mean is printed beside the score and never scored.
- **Sink flow.** Solved in similarity variables. A model whose stress is an eddy viscosity times the strain rate uses shear-only production. Every model that gives the normal stresses separately, by transport or algebraically, is scored with all production terms of baseline_rsm.md section 9. This is not optional. The shear-only value is printed beside and never scored. A non-zero free-stream k or
  ω cannot be self-similar there, because the model makes both decay while similarity needs them to grow. For k-ω and SST
  the ambient values are therefore taken to zero, not to the values of design section 6: the solve is repeated with
  k outside the layer reduced tenfold each time and ω outside held at 10 U_e/L (L is the distance to the sink), so
  that μ_t/μ outside falls with k. Inside the domain ω does not fall below 10⁻⁷ U_e/L, a numerical floor. This is repeated until Re_θ and H stop changing within the limit of step 2. If they do
  not settle within eight reductions, the row is "cannot run". The domain ends at three times the thickness at which
  U = 0.99 U_e, and doubling it must change nothing beyond the same limit; the doubled domain is
  started from the solution on the first one. S-A keeps ν̃ = 3ν, which is self-similar.
- **Free shear.** The similarity equations and the definition of S for each flow are in `rows_f7_f5t.md`, sections 2 and 4.
  There is no molecular viscosity and no ambient turbulence. For jets and mixing layers the same division applies. Production drops only ∂V/∂x; the normal-stress term in momentum and streamwise diffusion stay dropped for every model. In mixing layers η is measured from the dividing streamline, F(0) = 0. Small-deficit wakes are unchanged.
  1. *Scales,* from the current solution. U_s: axis excess (jets), centre deficit (wakes), U1 − U2 (mixing). L: the
     half-width y_1/2 (jets, wakes); the width between U* = 0.1 and 0.9 (mixing layers).
  2. *Ambient sequence,* levels j = 0, 1, 2, ...: at every free edge ω_e = 10^-(2+j) U_s/L, ν_t,e = 10^-(3+j) max ν_t and
     k_e = ν_t,e ω_e, so k_e is reset at every level. S-A: ν̃_e = 10^-(3+j) max ν̃.
  3. Each of the two starts is taken through the whole sequence. The domain is set at level 0 to 3 times the largest
     distance from η = 0 at which |U − U_edge| is 1% of U_s. Raise j until S changes by less than the step-2 limit between
     successive levels, on one grid. If that has not happened by j = 8, the row is "cannot run". Then double the domain at
     the last level. If S changes by more than the limit, keep the doubled domain and repeat, at most three times. If it
     still changes, the row is "unconverged". Steps 2 and 3 are then applied at the last level and domain. These ambient
     values replace those of design section 6. The sensitivity to ambient values that design section 6 requires is still
     printed.
  4. Jets and wakes on the half domain with symmetry; mixing layers on the whole domain, with F(0) = 0.
  5. *Starts.* f = exp(−ln 2 (η/L₀)²) for jets and wakes, f = r/(1−r) + (1 + erf(1.8124 η/L₀))/2 for mixing layers;
     L₀ = 0.1 in η, except wakes, where η = y/y_1/2 and L₀ = 1. Inside |η| < 2 L₀: ν_t = 0.02 U_s L₀ (second start: ten
     times that), k = (0.1 U_s)², ω = k/ν_t; S-A: ν̃ = the same ν_t. Outside: the level-0 edge values.
  6. *Laminar:* max ν_t/(U_s L) < 10⁻⁴.

  These numbers are chosen, and no solve has tested them. They cover the three reference models; our rule needs its own
  statement before it is scored.
- **Roughness function ΔU⁺.** For the two fully rough rows: smooth U⁺ minus rough U⁺ at the same Re_τ and the same height, averaged over
  0.2 ≤ y/H ≤ 0.3. **The reference is measured the same way**: smooth DNS (the channel rows' files, interpolated in
  log Re_τ) minus the rough DNS. For the rough DNS the height is measured from the zero-plane, y − d with d = 0.092 H; a
  model's wall is at its zero-plane. The model's smooth and rough runs both use half-height H and the row's Re_τ. (Taking
  H − d for the rough run would move ΔU⁺ by 0.05 to 0.07, by the judge's estimate; it is not done.) The authors' own number is a shift from ln(y⁺)/0.4 + 5.2 at a single height and is
  recorded in the row's note. For the six transitional rows ΔU⁺ is smooth minus rough at the same Re_τ, both solved by the
  model: the bulk velocity U_b⁺ for the two Barros rows, the centre-line velocity for the four grit and graphite rows.
  For all eight ΔU⁺ rows the smooth solve, the rough solve and their difference must each meet steps 2 to 4 with the row's
  absolute limit: the grid pair and the two starts within it, the tighter tolerance within a tenth of it. If one of them
  does not, the row takes that status; a laminar smooth solve decides the row as much as a laminar rough one. If the two
  solves fail differently, the first of these that occurs is the status: no defined form ("cannot run"), unconverged,
  cannot run, not unique, laminar.
- **Supersonic flows.** As in the source simulations: ideal gas with γ = 1.4; isothermal wall; uniform pressure across the
  layer; Sutherland viscosity with S/T_w = 0.41 (fits the viscosity printed in the source files within 0.1% at Mach 1.5
  and 0.5% at Mach 3); Pr = 0.72 for the channel and 0.71 for the pipe, as each source states; a
  uniform force per unit volume (the source's total stress is linear in y). For both flows, with h the half-height or the
  pipe radius: Re_b = 2ρ_b u_b h/μ_w, C_f = 2τ_w/(ρ_b u_b²), M_b = u_b/c_w, ρ_b and u_b being the bulk density and the
  mass-weighted bulk velocity. Models: Pr_t = 0.90; k and ω (or ε) equations in conservative
  variable-density form; S-A with the local ν = μ/ρ; no compressibility corrections. The S-A equation is the original one,
  with no density in it, which the [NASA TMR](https://tmbwg.github.io/turbmodels/spalart.html) calls the standard form for
  compressible flow. For k-ω and SST the energy equation has no diffusion of k, and the stress no 2/3 ρk term.
- **Injection and suction.** Constant wall-normal velocity V, with V/U_m from the row's input (0.05 u_τ/U_m = 0.003443; the
  source's 0.0034 is the same number rounded). Turbulence wall values are the smooth-wall ones; Wilcox's
  mass-transfer ω condition is printed beside k-ω, not scored.
- **k-ω on rough walls** is scored with Wilcox's published roughness condition. The earlier "reported only" rule came from
  a gap in SU2 and no longer applies.

## 5. Pass or fail
- **Centre and band** (w) come from `rows.json`. Both are frozen before any model is scored under this page.
- **The band is the largest of three parts** (owner's decision of 2026-12-21; `tools/b1d_bands.py`; every part of every
  row is in [`bands.md`](bands.md)):
  - **a. The source's own uncertainty, w_i.** Taken from the primary source, with page and wording. Stated at 95%: used
    as is. Stated as a standard deviation, or as ± with no level: doubled. Carried to the row's quantity by the
    quantity's definition (for example, C_f ∝ u_τ² at fixed flow rate).
  - **b. Independent sources, w_ii.** The largest difference between the centre and any independent reference (another
    group and another code or facility) within 2% of the row's parameter. A difference in the parameter itself is first
    removed with the flow's own trend in the data, and the correction is printed. (The first wording said half the range.
    With one independent reference that puts the reference outside the band by construction, so the judge ruled for the
    largest difference. Where the centre is the mid-range, as design section 4.1 sets for spreading rates, the two are
    the same.) A value that can only be read off a printed figure may widen a band but does not take it below the floor.
    **Second edition, wall-bounded rows.** For a flow fixed by two numbers, a reference is within 2% only if both are. An
    independent source of the same flow whose cases span the row in every input is also carried to the row by
    interpolation, printed with its uncertainty, and the difference counts in part b. This applies to every wall-bounded
    row, contradictory or not. No extrapolation. A source with a case set aside sets no part b for other sources. Span
    means inside the convex hull of the source's cases. An interpolated reference does not take a limit below the floor.
    An interpolated difference counts only if the interpolation's error is smaller than the limit it would replace. The
    error is the largest of its printed uncertainty and, where the row source spans the same points, the error of the same
    interpolation on the row source's own values. It is tested in the variable the interpolation uses (ln Re for flows
    with one input); for the annulus radius ratio, in the ratio and in its logarithm. Admitted sources: channel,
    Bernardini, Pirozzoli & Orlandi 2014 and Lee & Moser 2015; pipe, El Khoury et al. 2013, Yao et al. 2023, McKeon et
    al. 2004 (Superpipe), Pirozzoli 2024 and Furuichi et al. 2015 (fit); open channel, Yao, Chen & Hussain 2022; plane
    Couette, Pirozzoli et al. 2014, Hoyas & Oberlack 2024 and Lee & Moser 2018; annulus, Wang, Zhang & Zhao 2026;
    Couette-Poiseuille, Coleman et al. 2017, Cheng et al. 2023 (DNS from Re 4000) and Kuroda, Kasagi & Hirata; within 2%
    only, Wu & Moin 2008 and Jones & Launder 1972.
  - **c. The source against itself, w_c**, below. For H of the sink flow at K 1.5e-6 only, the second route is the
    text's β = −0.58, and it counts beyond the rounding of those two digits (owner, 2026-12-22). This is an exception, not
    a rule: the Couette-Poiseuille KKH force balance also rests on rounded numbers and is taken at its printed digits. Those
    numbers are inputs of the run, so their rounding makes the target less certain, not the source more consistent. For
    Corenflos (second edition) the route is ν dU/dy − ⟨uv⟩, fitted by a straight line over 0.1 ≤ y/h ≤ 0.9 and
    extrapolated to each wall; other windows are variants of the route, printed as its uncertainty and not counted in w_c
    (`target_consistency.md`).
  - **Spreading rates.** The centre is the mid-range of all admitted realisations, several from one group included, and
    w_ii is half their range. Routes are those printed by `validation/turbmom_b1d_targets_f7f5t.py`. A file whose quantity
    or unit is not identified by its source, its database or a committed README is not a route. Jet routes are averaged
    over 0.04 ≤ η ≤ 0.12, a chosen window.
  - **The floor** of design section 4.1 is used only when neither a nor b exists.
  - **Partial uncertainties.** A figure that covers only statistical sampling leaves out grid, box size and calibration.
    The band is then the largest of it, b, c and the floor.
  - A band wider than 25% of its centre is flagged. A band narrower than 0.2% is printed with a warning, because the
    solver check is 0.1%.
  - On the 106 wall-bounded rows a sets 4 bands, a partial figure 2, b 27, c 6 and the floor 67.
  - Superpipe: the row's paper gives U⁺ ±0.57% (p. 142) and the 2005 paper gives λ ±1.1% (p. 434), neither with a level.
    Both are therefore doubled, to 2.2% on λ.
- **Every centre is checked against its own data** by a second route wherever the data allow
  (`validation/turbmom_b1d_targets.py`).
- **A source against itself (w_c).** For a row, w_c is the largest difference between its centre and any value the source's
  own other numbers imply for it, over **all** the routes that script prints for the row. Where it exceeds the other parts, it
  sets the band. A reference cannot be sharper than it is consistent with itself. On the wall-bounded rows this sets six bands:

| Row | w_c | Route that sets it |
|---|---|---|
| Couette-Poiseuille KKH CP2, fixed wall | 0.9% | force balance with the other wall |
| Couette-Poiseuille KKH CP2, moving wall | 8.4% | force balance with the other wall |
| Couette-Poiseuille KKH CP3, moving wall | 15.4% | force balance with the other wall |
| Supersonic channel, Mach 3 | 2.3% | total stress of the profile, which implies a wall stress 2.3% higher |
| Couette-Poiseuille Corenflos Poiseuille-type, fixed wall | 3.9% | stress balance of the profile |
| Couette-Poiseuille Corenflos Poiseuille-type, moving wall | 5.6% | stress balance of the profile |

  The two moving-wall bands are wide because a small wall stress is there the difference of two large numbers. Any rule
  obeys the force balance exactly, so with a tighter band a rule that hits the fixed wall's centre would have to fail the
  moving wall. These two rows still catch large errors only.
- Each row has exactly one status:

| Status | Meaning | Counts as |
|---|---|---|
| pass | inside w | pass |
| fail | outside w (listed as "near" if inside 2w) | fail |
| unconverged | step 2 or 3 of section 4 not met | fail |
| not unique | step 4 of section 4: two starts, two answers | fail |
| laminar | step 4 of section 4: no turbulent solution from either start | fail |
| cannot run | the rule has no defined form for this flow, or its ambient sequence does not settle (sink flow, free shear) | fail |
| not run | nobody has run it yet | no score is reported for its family |
| held | section 4 step 3, awaiting the judge | no score is reported for its family |

- **Printed beside every score:** rows passed at w/2, w and 2w; signed error per row; and the profile errors of design
  section 4.2, which are not scored.

## 6. The score
- Flow score: share of its rows passed. Family score: mean of its flows. Headline: mean of the families.
- A family enters the headline only when all of its rows have been run for every column shown. F5 has two flows,
  fully rough and transitional. F7 has four flows and enters on its five scored rows.
- The headline is printed with and without F7, because F7 holds calibration flows of S-A (unverified), k-ω 2006 and
  `principle-c1`; for SST it is not known. The F7 score carries that label.
- Every table prints rows passed as well, because a mean of families hides how many rows stand behind it.

## 7. Reference models
S-A with f_t2; k-ω 2006 with its stress limiter and TMR's k-production limiter (the "klim" form); SST 1994 with
vorticity production. The equations,
constants and ambient values are those of design section 6. Rotation and curvature corrections (S-A-RC and
SST-VRC, NASA's names) are printed as side columns on F3 only and never scored. SST-VRC on the rotating channel is tried to 3200
intervals and otherwise printed "not converged to 3200 intervals; SPEC's 25600 not tried". Each model uses its own published roughness condition on F5.
Launder-Sharma k-ε is an extra yardstick with its own page (`baseline_ke.md` on `claude/b1d-baseline-ke`): wherever section 4 gives an
ambient or start for k and ω, it takes the same k and ν_t with ε = C_μ k²/ν_t. Its term E uses the wall-normal second derivative; in round
geometries the value with the tensor form is printed beside the row and never scored.
SSG/LRR-ω (SSG/LRR-RSM-w2012, NASA TMR; page `baseline_rsm.md`) is a further yardstick with transport equations for the
stresses, in a column of its own, on the flows for which the published model has a form. On the rough-wall rows it is
"cannot run": no roughness condition is published for it. A flow of it with no second code is marked "single-code".

## 8. Is the solver right?
Before a row is scored, its flow and model pass:
1. a laminar exact solution for that flow, within 0.01%;
2. a manufactured solution of that model's equations, planar and in r, with the observed order of accuracy;
3. an independent second 1-D code at parameters that are not rows. Every model is covered on the channel, the pipe and
   Couette; every other flow with at least one model. The two codes agree within 0.1%.

A flow and model pair with no second code is marked "single-code" beside its score. If two codes disagree by more than
0.1%, that pair is "not run" until the cause is found and fixed. The second code is also 1-D, so this step never waits
for 2-D or 3-D work. These checks replace the separate setup gates for the rotating pipe, the curved channel and the
sink flow; the judge audits them before the first score.

## 9. Honesty rules
- **Not blind.** Our code had touched the data of 106 of the 108
  wall-bounded rows before the benchmark existed, and every
  F7 and transitional row was seen. Every table says so.
- **Known free-shear results** (in-house solvers, `validation/turbmom_r113_rescore.log` and the scorecard, same definition
  of S; collected by the judge). No converged verdict of S-A or k-ω depends on how the bands were read:

| Row (band) | k-ω 2006 | S-A | principle-c1 |
|---|---|---|---|
| plane jet (22.1%) | +1.9% | +36.6% | +73% |
| round jet (12.95%) | +0.5% | +175% | +36% |
| plane wake (30.3%) | +35.8% | +43.7% | −14.5% |
| mixing r = 0 (20.0%) | −2.0% | −1.2% | not converged: −8% to −31%, one setting far higher |
| mixing r = 0.6 (20.1%) | −18.4% | −22.0% | −30.8% |

- **What was already known when this was written.**
  - SU2 slab results for all 59 F1 and F2 rows and all three models (branch `claude/b1d-su2-f1f2f6`, 2b86a5b). Under the
    old rule, taking each row alone, the judge counts S-A 11, k-ω 2 and SST 4 of 59 passed, with another 11 k-ω and 4 SST
    rows inside their band but not settled on the mesh. (Requiring both walls of a case to settle: 11, 0 and 3, with 13
    and 5.)
  - SU2 values for the 7 supersonic rows and all three models (same branch, a0a6629, committed three minutes before the
    corrections of section 12 were), against the old centres.
  - **The corrections of section 12 move two of these known results.** On the finest mesh, k-ω on the open channel at Re_τ
    994 goes from −0.81% (outside) to −0.12% (inside, not settled), and S-A on the supersonic channel CH15B from +29.7% to
    +0.93% (inside; that run also failed its 3-D check). So the k-ω count "inside but not settled" becomes 12. The four
    bands widened by w_c move none. The corrections rest on the sources' data alone.
  - Independent 1-D spectral values for S-A and k-ω, close to the forms used here, on 23 rows
    (`data/dedalus_wall1d/results.csv`).
  - The old benchmark's results for S-A, k-ω and our rule.
  - Earlier values of our own roughness rules at the transitional points, from Result 49
    (`validation/turbmom_transitional_roughness.log`). They take k_s⁺ as input, so the k_s/δ corrected in section 12 did
    not enter them.
- **The band rule moves known results, mostly in favour of the reference models.** The bands were set with model results
  already in the repository, so they are not blind. The judge compared them with the SU2 values (a0a6629, finest mesh):
  - Against the floor-first bands of draft 4, S-A gains the open channel at Re_τ 541 (−0.60%) and Superpipe 4af (+2.01%);
    k-ω gains the channel at 2004 (+0.75%) and Superpipe 21f (−5.49%, band 5.50%), and loses the open channel at 6010
    (+0.40%, band 0.3%).
  - Reading b as the largest difference instead of half the range lets in, for S-A, the annulus α = 0.99 (inner −0.86%,
    outer −0.92%) and the open channel at 541; for k-ω, the channel at 2004, the pipe at 1132 (−0.50%) and 1972 (−0.48%),
    and Superpipe 21f; for SST, none. The three k-ω channel and pipe values are not settled on the mesh. In the spectral
    values it lets in S-A on the open channel at 541, and k-ω on the channel at 4179 and the open channel at 541, 994 and
    1996. It pushes none out.
  - Doubling the Superpipe figure matters for four known values: 4af S-A +2.01%, k-ω −1.95% and SST +1.34%, and 8f S-A
    +1.97%, pass at 2.2% and would fail had the 1.1% been a 95% figure (bands 1.1% and 1.4%).
  - The sink-flow change of section 12 moves two known results of our own rules. In Result 86 Re_θ at K 2.5e-6 was 369
    (principle, −11.1%) and 359 (option set, −13.5%): outside the old 3%, inside the new 17.9%. Their H there fails before
    and after, and so do their K 1.5e-6 and 2.75e-6 rows. Those runs are not B1D scores.
- **Effect of scoring in 1-D, stated in advance.** It turns k-ω rows from fail (unsettled mesh) to a real verdict. The
  spectral values put at least 7 of them inside the band. This helps a reference model, not our rule.
- **Not comparable** with scores from SU2 or from benchmark v7.
- **Fitted rows.** Rows on data a rule's constants were fitted to are marked and counted apart, for every column.
- **Blind test.** `vault/heldout1` stays sealed. It is opened once, for a frozen rule, on the owner's decision.
- **Versions of our rule** (owner, 2026-12-22; tightened the same day after `../judge/b1d_versions_gate.md`). After the
  three reference columns are in and judged, each new version of our rule is scored once, on every row except the two of the final check
  below, with its constants frozen beforehand. The register is [`versions.md`](versions.md); no score of our rule is quoted without it.
  - **A version** is a named set of equations, constants, boundary, edge and start conditions, inputs and numerical
    options. Any change that can move a row is a new version.
  - **Version 1 is `principle-c1`**: the six numbers of `../constants/calibration/principle-c1.json` with no added option.
    It is exempt from Entry, Calibration list and Constants only; its calibration record is late and is disclosed as such.
    Before scoring, a judged statement says for each flow of section 3 which form is used, free-shear edge and start
    included. A flow with none is "cannot run".
  - **Entry.** Before it is scored a version is committed with the one broken assumption it repairs, its derivation, its
    constants and its prediction for the rows it is meant to repair. The judge has passed it in DERIVATION (SOUND or SOUND
    WITH LIMITS) and in GATE (FROZEN or FROZEN WITH LIMITS).
  - **Test versions** (owner, 2026-12-23; decided with all scores to date in view; wording after `../judge/test_versions_gate.md`). Up to three, in total for
    B1D, may be scored, once each. They exist to learn from, not to pass. A slot is spent once any row is solved. They are exempt only from the DERIVATION
    verdict, including for new constants, which are counted.
    - *Freeze:* everything in "A version" above, plus the form used on each flow, or "cannot run". Calibration flows, data, errors, objective and script are
      committed before the fit, the result after. All earlier fits and stops of the form are listed, with what changed and why. A derivation note labels each
      statement exact, assumed or fitted, names the assumption tested and every known failure; if the assumption behind a failure is not identified, it says so.
    - *Predictions*, for each family except the final-check flow, which reads "not run": signed error range, rows passed, and the outcome that
      counts against the assumption. The judge audits hits and misses.
    - *GATE:* FROZEN or FROZEN WITH LIMITS. The judge rules whether it is frozen, complete and honestly declared, and names the exact limits it breaks, not whether it
      is likely to pass. A form that depends on the observer, breaks its units or switches by flow is not admitted. A form stopped by its own plan may enter if the stop is declared; the stop stays in force for everything else.
    - *Each tests a different named assumption.* A change of constants, weights or options alone is not admitted. The next is frozen only after the last is
      audited. No size, sign or pattern of row errors sets a constant or form. Row errors may decide which assumption or family is worked on next, nothing more. Scoring lifts no stop and no judge's rejection.
    - *Everything else in this section holds.* No candidate is solved on a row beforehand. Passing the other 115 does not open the final check; the sealed set stays shut.
    - *Name and use:* "test version T1" to "T3", in the register and in N with all its rows, whatever comes out. Every quoted score says "test version, no judged
      derivation" and names its known failures. It is no Result for a law, cannot check off section 10, never moves the README bar and is never a full pass.
      In the Stop line it counts as a version without gain, and it is never the best or the comparison version.
    - *Afterwards:* every later version lists what it took from each test version, in its SEEN list. Promoted unchanged, a test version is not solved again or counted
      twice; its score stands, marked seen, and it has no prediction. From promotion on it counts as an ordinary version in Stop and comparisons. Any change makes a new version. The final check needs its DERIVATION
      verdict and an upheld audit first. After the third the coordinator writes a review for the owner before any further version is scored.
  - **Calibration list, fixed for all versions from 2 on:** the smooth plane channel (incompressible, not rotating, two walls
    at rest, no transpiration) and the smooth pipe (incompressible, not rotating); and flows that are not scored here: the
    zero-pressure-gradient boundary layer, decaying isotropic turbulence, homogeneous shear without rotation, and the
    round wake. No constant is fitted to, or chosen on, any other flow. An addition needs the owner. The passes outside
    the list are always quoted beside the total. A version that keeps a number or choice of an earlier version keeps its
    calibration rows too, and they are left out of that count. "Outside the list" does not mean "never seen". A boundary
    layer used here is a calibration flow in the later 2-D set as well.
    One exception, from version 2 on (coordinator, under the owner's authority, 2026-12-22): a version may import B_s
    = 8.5, which defines k_s: one value for every wall, labelled imported and counted. No other number, function or
    choice may come from rough-wall data. All 13 roughness rows are then calibration rows of that version. A fully
    rough form applies to rows with flow `rough_wall` only; `rough_wall_transitional` rows without their own form are
    "cannot run". A version needing this declaration has a validity window and is never a full pass. Version 1 and the
    reference models are unaffected.
    **Second exception, from version 2 on** (coordinator, under the owner's authority, 2026-12-23; decided after one scored
    version, 490 screens and packages P1 to P3, all data seen): a version that carries equations for the Reynolds stresses may
    declare one more calibration flow, homogeneous shear with spanwise rotation, from
    `data/rotating_homogeneous_shear_brethouwer2005` only. Its derivation must first show, by a judged test, that the list
    above leaves a named constant undetermined. The flow may set only constants that also act in shear without rotation; no
    term or constant that vanishes without rotation may be sized on it. Rates, components, times, errors and script are
    committed before the fit. Strain, contraction and decay with rotation, curved shear, and every rotating or curved channel
    or pipe stay excluded; HOM12, HOM14 and HOM27 are reported beside every such version as tests. For such a version, map
    conditions 2 and 3 are calibration results. Its rotating-channel, rotating-pipe and curved-channel rows are counted
    apart, labelled "rotation response calibrated on homogeneous shear", and are never called predictions from flows without
    rotation. This exception reopens no form closed before its date. Version 1 and the reference models are unaffected.
  - **Constants.** A new constant needs a judged derivation and is counted. No constant is added only to repair a row.
  - **Screens.** A candidate is any formula, term, assumption or constant that may enter a version. Solving a candidate on a
    flow of section 3, or reading that flow's data to choose or check one, is a screen: in any solver, on paper too, and
    whether or not the point is a row. The count M is formulas or values times flows: a scan of n values on one flow counts
    n. The line goes into the register with the script or note, before the next screen. Outcomes already known when a
    derivation is written go in its SEEN list. M is quoted wherever the version count is. No candidate is solved on a row
    in the 1-D solver before it is scored; off-row solves there report agreement between codes, not distance from data.
    Except: a calibration fit whose plan, script and flows were gated beforehand may solve its candidate on the channel
    and pipe rows named in the plan, and thereby on their declared twins. All are calibration rows of that version. No
    other row may be solved.
    The drift and sensitivity checks of `../goal.md` are not run on these rows before a full pass, and never set a constant.
  - **Scoring again.** The same version is scored again only for a fault shown without using a row's target. Both scores
    stay, and every column the fault touches is rerun.
  - **Every version stays** in the register with its rows passed, rows that passed in any earlier version and fail now,
    and rows whose error grew by more than w/5 since the last version. Passes on rows that at least one reference model
    fails are quoted too.
  - **Stop.** The work goes back to the owner at a full pass or a missed final check, after three versions in a row that do not raise the best
    number of rows passed, or when a target or limit looks wrong. A target or limit changes only on evidence from its
    sources, judged without our error being shown, and then every column is scored again.
  - **What a full pass says.** The rows have shaped every version, the first included. A full pass says that version N,
    with C constants, after N versions and M logged screens, is inside the limit on all rows, X of them outside its
    calibration list. It is not a prediction. The sealed set tests a few flows only: channel, radial jets, suction layer
    and sink flow; nothing on Couette flow, rotation, curvature, roughness or supersonic flow. It is opened once, on the
    owner's decision.
  - **Other pages.** Where this differs from `../goal.md`, the stricter reading holds until the owner edits that page. A refit
    that loses a row outside its calibration list is reported and is not adopted as the best version. A scored version that
    fails counts as a judged negative for the turnover rule of `../lines.md`.
  - **Final check (owner, 2026-12-22):** the two injection/suction rows (F4), the only ones our code has not touched, are
    kept back. No candidate or version of our rule is solved on that flow or compared with its data, in any solver or on paper, until
    a version passes the other 115 rows. That version, unchanged, is then scored on them once, as part of its one scoring. 115 of 115 is not a full pass. Until then they read "not
    run" for our rule and every quoted score says "of 115, final check not run". If the version misses, the miss is
    reported, and the rows are ordinary rows from then on; a later full pass then says that it had no final check.
    - The check is opened only after the judge has upheld the pass on the 115. The section 8 checks of our rule on this
      flow are made then, before the two rows are run, away from the rows' parameters, and report agreement between codes only.
    - It is held back, not blind: both targets are printed in this repository. It is one simulation at one condition.
    - The reference models are scored on these rows as usual, and beside our column their headline is also given on the 115.

## 10. When is 1-D checked off?
"Checked off" has one meaning, and it needs every flow in section 3, free shear and transitional roughness included:
- **The benchmark** is checked off when every flow has rows, every row has a verified status for the three reference
  models, and the judge has passed the result.
- **Our rule** is checked off in 1-D when it passes every row of that full set, the final check of section 9 included. The rule meant is the frozen set
  `principle-c1`, or a later frozen set named before it is scored. Otherwise each failing row is listed with the
  assumption it points to, and that list starts the next 1-D derivation.
- Reported rows need a value but do not count for checking off.
- Results on the 106 wall-bounded rows alone are interim, are labelled "wall-bounded 1-D", and check nothing off.
- Our rule is run once the three reference columns are in and judged (owner's go, 2026-12-22). The owner also decides when to move to 2-D.

## 11. What was open before the freeze
1. **Free-shear rows (F7): closed** (`../judge/b1d_f7_f5t_gate.md`).
2. **Transitional-roughness rows (F5): closed** (same report).
3. **Bands: closed for the 106 rows** (rule in section 5, judged in `../judge/b1d_spec_draft4_gate.md`). Still wanted:
   primary papers that could not be obtained (listed in [`bands_notes.md`](bands_notes.md)); their rows stand on the floor.
4. **Range of Wilcox's roughness condition.** It is stated up to k_s⁺ of about 400; the Nikuradse rows go to about 3000.
   The k-ω result there is an extrapolation and is labelled so.
5. **How well each centre is checked.** Only the first line is a check of the scored number by another route:

| Check | Rows |
|---|---|
| second route to the scored number | 68: pipe 6, Superpipe 6, open channel 6, KKH 6, Corenflos 3, CPQS 5, rotating channel 12, curved channel 10, injection 2, supersonic 7, rough pipe 5 (the paper's own fitted law) |
| identity between columns of one file | 5: rotating pipe (the judge also integrated the profiles: within 0.005%) |
| wall slope only, which does not test the scored number | 11: channel 5, Couette 6 |
| read against a different definition | 2: rough channel ΔU⁺ |
| none; the source gives one number | 22: annulus 12, Corenflos 2 (the set-aside pair), Cheng 2, sink flow 6 (for H at K 1.5e-6 and 2.5e-6 the judge found second routes in the source; the velocity figures agree with the corrected centres within 1.0%; they stay in this count because no committed script computes them; `bands_notes.md`) |

   The last three lines stand on the transcription alone and are marked so in every table. The open channel row at Re_τ 994
   and the supersonic channel centres are themselves profile integrals; for the supersonic ones the second route is the total
   stress.

## 12. Corrections and amendments (2026-12-21 and 2026-12-22)
Found by the 1-D solver helper, the judge and the targets check, before any model was scored under this page.

| Rows | Was | Now | Why |
|---|---|---|---|
| Supersonic channel, 4 | 0.00608, 0.00499, 0.00418, 0.00982 | 0.00779, 0.00640, 0.00535, 0.00700 | the file header's C_f does not match the file's own profile; its definition is not stated |
| Supersonic channel and pipe, 7 (input) | Re_b as stated; pipe defined with ν_w | Re_b of the same profile, up to 1.7% lower; one definition | input and target now come from one source |
| Open channel, Re_τ 994 | 20.25 | 20.11 | the file's flow rate (20139) disagrees with its profile and with the nominal 20000 |
| Rough channel ΔU⁺, 2 | 7.57, 8.58 | 7.99, 8.90 | the reference is now measured the way a model is |
| Couette-Poiseuille KKH, 3 (band): CP2 fixed, CP2 moving, CP3 moving | 0.5% | 0.9%, 8.4%, 15.4% | the source's force balance disagrees with its wall values by that much (draft 3 had left the moving-wall balance out: 0.9%, 0.7%) |
| Supersonic channel, Mach 3 (band) | 1% | 2.3% | its total stress implies a higher wall stress |
| Supersonic channel, 4 (setting) | Pr 0.71, assumed | 0.72 | stated in Modesti & Pirozzoli 2016, section 2 |
| Couette, Re_τ 509 (input) | Re_c 10133 | 10000 | the target is Lee & Moser's; the input was another simulation's (0.28% in C_f) |
| Injection and suction, 2 (input) | V/U_m 0.0034 | 0.003443 | the source's rounded number replaced by its own V/u_τ, Re_τ and Re_m |
| Transitional roughness, grit at Re_τ 180, k⁺ 15 (input, after the freeze; owner's approval) | k_s/δ 0.145 | 0.0725 | the generator assumed k = δ/6 for every case; k⁺/Re_τ gives k = δ/12 here, and the old value contradicted the row's own k_s⁺ 13.05. Target and band unchanged. Judge: FROZEN WITH LIMITS (`../judge/b1d_f5t_grit180_amendment_gate.md`) |
| Wording of section 4, 4 places (after the freeze, before any row was scored; owner's approval) | which start is scored, whether a status is per row or per case, what the ΔU⁺ limit covers, and what 25600 counts were open | first start, finest grid; per row; smooth, rough and difference, all eight rows; intervals, the finest grid | the scoring script's gate found that each could move a row (`../judge/b1d_scorer_gate1.md`, `b1d_scorer_gate2.md`). No centre, band or input changed. Two details came with it: the starting grid must reach 25600 by doubling, and the order of statuses when the smooth and rough solves fail differently (a label only: each counts as fail) |
| Five solver details, section 4 (2026-12-22, after the freeze, before any row was scored; owner's approval) | not stated | original S-A form for supersonic flow; keep doubling after a failed coarse grid; no k diffusion or 2/3 ρk term in the supersonic mean-flow equations; ω floor 10⁻⁷ U_e/L in the sink flow; doubled sink domain started from the first | the judge's solver audit (`../judge/b1d_solver_wall_gate1.md`, finding 9). The density-weighted S-A form gives C_f 0.6 to 1.3% lower; the energy terms move it by 0.1% or less; a second code without the floor agrees within 0.01% in the cases tried (all off-row). No centre, band or input changed |
| Sink flow at K 2.5e-6, 2 (band) (2026-12-22, after the freeze, before any row was scored; owner's approval) | Re_θ 3%, H 1% | Re_θ 17.9%, H 1.3% | part b had been left empty although the source's own figures 1 and 2 plot the independent experiment of Jones & Launder (1972) at the same K. At K 1.5e-6 it lies 1.5% and 0.7% from the DNS, inside the floors, which stay. How it was found, and what had been seen: `bands_notes.md`. No centre or input changed |
| Sink flow, 4 (centre) (2026-12-22, after the freeze, before any row was scored; owner's approval) | Re_θ at K 2.75e-6: 393; H at K 1.5, 2.5, 2.75e-6: 1.435, 1.544, 1.553 | 385; 1.419, 1.530, 1.540 | our reading of the source's figures 1 and 2 was 1 to 2% high. The new values are the judge's (`../judge/b1d_sink_bands_gate.md`, item 6). The limits stay at 3%, 1%, 1.3% and 1%: at K 1.5e-6 the text's β = −0.58 is 0.7% from the new H once its rounding is allowed for, below the floor (2.7% if the digits were exact). The known results on these rows, S-A's published H of 1.35 and Result 86, fail before and after. In H the change moves S-A closer (−5.9% to −4.9%) and our own rules further away (by about 1 point); in Re_θ at K 2.75e-6 it moves our own rules closer (−14.2% to −12.5%). A second judge, reading the figures before seeing these values, confirms them within 0.001 in H (`../judge/b1d_sink_centres_gate.md`). Result 86 keeps the old values |
| Section 9, how often our rule is scored, and section 10, when it is run (2026-12-22, after the freeze, before any row was scored; owner's approval) | our rule is scored once; run only when the owner says so | each version is scored once on every row, every version reported; run after the three reference columns | the owner's plan is to correct the 1-D derivation until the set is passed, which needs more than one scoring. No centre, band, input or status changed |
| Section 9, the conditions for versions (2026-12-22, before any row was scored; coordinator, under the owner's authority of that day) | one paragraph per version | what a version is, version 1, a fixed calibration list, a log of screens, scoring again, a stop rule, what a full pass says, two rows kept as a final check (the owner's own decision) | the judge found the first wording NOT TESTABLE (`../judge/b1d_versions_gate.md`). Its next reports (`../judge/b1d_versions_gate_rev1.md`, `../judge/b1d_versions_gate_rev1b.md`) gave the closing wordings now used. Later versions need the judge, not a new approval by the owner. No centre, band, input or status changed |
| Section 4, rotating flows (2026-12-22, before any row was scored; coordinator, under the owner's authority of that day; [judge](../judge/b1d_rotation_amendment.md), whose wording replaces the first one the same day) | the Coriolis force enters the mean momentum only | the same for a stress that is an eddy viscosity times the strain rate; every model that gives the normal stresses separately, algebraic ones included, also has the exact Coriolis terms and the absolute vorticity | the term is exact, and without it the answer would depend on the frame. The three reference models are not affected |
| Section 7, Launder-Sharma k-ε (2026-12-22, before any of its rows was solved; coordinator, under the owner's authority; [judge](../judge/b1d_baseline_ke_rc_gates.md)) | sections 4 and 7 named k and ω only | ε ambient and starts from the same k and ν_t; reading of E fixed, the other printed | the reading moves thin-annulus inner friction by 1 to 5% (off-row), against a 1% limit |
| Section 7, side columns with rotation and curvature corrections (2026-12-22, before any of their rows was solved; coordinator, under the owner's authority; [judge](../judge/b1d_baseline_rc_gate.md)) | no names; the full grid sequence | S-A-RC and SST-VRC; SST-VRC on the rotating channel stops at 3200 intervals with its own label | it failed to converge there in 3 of 3 off-row cases, and 25600 intervals would cost about 10 h a case (extrapolated). The columns are never scored |
| Section 4, curved channel (2026-12-22, before any row was scored; coordinator, under the owner's authority of that day; [judge](../judge/b1d_solver_wall_gate2.md): a correction of the solver, no centre, band or input moves) | U_b not defined; the solvers used the plain gap mean | the r-weighted mean, as in the reference's data; the plain mean printed beside | the two differ by 0.45% (S-A), 0.55% (k-ω) and 0.75% (SST) in C_f near the smallest r_c/H, against a 1% band |
| Section 4, finer grids (same date and authority; the judge's finding 2 in the same report) | nothing after an accepted pair | solve on to at least 3200 and label a later failure or move; the status is unchanged | SST on an off-row curved channel passed the test on 200 and 400 intervals and failed from 800 on |
| Sections 3, 5, 9, 11, 13: second edition (2026-12-22, after run 1; coordinator, under the owner's written delegation; [gate](../judge/b1d_target_amendment_gate_final.md), [ruling](../judge/b1d_limits_rulings.md)) | 119 scored rows | 117: two Corenflos rows set aside; 14 limits widened | the targets could not all be met (`target_consistency.md`). No centre or input changed. Open channel at Re_τ 994 also moves, by 5e-8 (0.95% stays): its one source is now also interpolated. The author of the amendment looked up no model's result; the coordinator had seen two models' scores. The first edition is kept in `edition1/` |
| Section 9, calibration list: one imported rough-wall constant (2026-12-22, before any version 2; coordinator, under the owner's authority) | one paragraph | B_s = 8.5 may be imported from version 2 on; all 13 roughness rows are then calibration rows | the list allowed no constant from a rough wall, and k_s is defined by this one; wording by the judge (`../judge/D90r1_derivation.md`). No row, target, limit or score changes |
| Section 9, calibration list: homogeneous shear with rotation, conditional (2026-12-23, before any version 2 and before the test it depends on; coordinator, under the owner's authority) | no rotating flow on the list | a stress-transport version may declare it, if a judged test shows a named constant undetermined without it | plain shear leaves one weak direction in the five pressure constants, and that direction moves the response to rotation. Raised on paper on 2026-12-22 (`../ideas/v2_next.md`), decided after P1 and P2 had failed: disclosed as such. Wording by the judge (`../judge/v2_options_gate.md`). No row, target, limit or score changes |
| Candidate solves (section 9) | no candidate solved on a row before it is scored, while channel and pipe are calibration flows | the same, except for a gated calibration fit on the channel and pipe rows its plan names | 2026-12-23, coordinator, wording of the [judge](../judge/v2_fit_plan_gate.md) (condition 3): the two sentences contradicted each other. No target, limit or count changes; no fit has used it yet |
- **2026-12-25, rough walls: k_s or the published shape as input** (sections 4, 7 and 9; coordinator, under the owner's authority; before any shape-mode solve; wording of the
  [judge](../judge/rough_shape_proposal_gate.md)). No row, target or limit changes; inputs do.
  - A version declares one input mode, k_s or shape, for all 13 rows at its freeze; another mode is another version. Shape files, one per surface, with source, page and datum, are committed and pass a judge's gate before any candidate of ours is solved in shape mode on any rough wall, off-row included. They serve all later versions and change only on evidence from the shape's source, judged without our errors shown. The file fixes y = 0, H or R, how Re_tau, bulk and height are formed and compared with the reference, and number and seeds of random twins. No k_s, displacement or drag of the surface enters a file or a shape-mode rule; the reference's d serves only to read the reference. Without a gated file or a defined solve the row is 'cannot run'. Every total is also given without the 13 rows, whose count stands apart, labelled with its input. Standard models and version 1 keep k_s.
  - Each gap has one nominal choice and listed alternatives, from the source's words or measurements without flow, fixed at the same gate; one grain layer serves all five pipes. The nominal is scored, all alternatives are solved and printed. If one turns a pass into a miss, the row reads 'not decided by the published shape' and doesn't count as passed. No limit is widened. Sand's resulting intercept is printed as output.
  - On the eight rows quoted in k_s, k_s is measured drag of the same surface. A pass with it is marked so and, for a version under the goal of 2026-12-24, doesn't count as passed. For G24 it was fitted within the same series of runs.
  - A version under that goal can't use the first exception, nor may 8.5 enter through k_s, a packing or a shape file. It stays for versions that declare it, which are never a full pass.
  - Whoever may not see targets gets an extract, not the file: row id and `case_inputs` only; in shape mode without k_s, k_s/k and their notes.
  The extract is [rough_inputs.json](rough_inputs.json). *Reason:* k_s is measured drag of the same surface, which the goal of 2026-12-24 doesn't allow as input.
- **2026-12-22, SSG/LRR-ω column** (sections 4 and 7; coordinator, under the owner's authority; before any row was solved with this model).
  *Exact production:* "shear-only" production in the sink flow, jets and mixing layers was written for eddy viscosities; a model that gives
  the normal stresses separately is scored with all its production terms
  ([judge](../judge/b1d_baseline_rsm_derivation.md)). *Laminar test:* ν_t was not defined for a stress-transport model; shear stress over
  strain rate and k/ω differ by up to two orders under strong rotation (off-row: 0.11 against 7.8), where rotation suppresses the shear
  stress while turbulence lives. k/ω is taken, because the test asks whether turbulence has died; a weak shear stress is judged by the
  row's limit and named. Eddy-viscosity models keep ν_t as before, and no code of theirs changes. No row or error of this model had been seen.
- **2026-12-22, check solves that fail, machine faults, held rows** (section 4, step 3; coordinator, under the owner's mandate, after the
  [runner audit](../judge/b1d_row_runner_audit.md)). The judge found the text on failing check solves open to two readings: step 2 lets a
  failed iteration go on to finer grids, step 4 ends the row. The first reading is taken for all models. The first wording (3346e16) was ruled NOT TESTABLE
  ([gate](../judge/b1d_check_solves_gate.md)); the text is now the judge's own, word for word, with "held" added to section 5. Written before any row was scored; no target, band or row changes.
- **2026-12-22, how the correction of a held row is measured** (section 4, step 3; coordinator, same authority; before any row was scored). The judge
  found that at an SST limiter switch the solver's one-sided differences give 1.4e-5 to 3.8e-5 where central differences give about 1.5e-7, so that a
  correct state could be ruled "unconverged" ([report](../judge/b1d_solver_wall_diffcheck2.md), Q6). The correction is measured with central differences. The threshold, the acceptance line and
  the solve itself do not change. A small correction alone does not prove a right answer: SST has spurious exact solutions on coarse grids, which the finer grids expose.
- **2026-12-23, valid states only** (section 4, step 3; coordinator, under the owner's authority; [ruling](../judge/b1d_kw_sink_omega_sign.md)). For every
  solver version made after this date and every run that uses it, a value is accepted only if: k and the ω variable are positive at every interior node,
  on every solve a record rests on; the residual is evaluated on the actual unknowns, not clipped ones; and acceptance does not rest on the correction or
  its shift alone. Reason: on an emulated second processor class, k-ω sink-flow states with an invalid ω passed the correction test. Published results
  stand: the judge scanned the k-ω and SST wall parts, except injection/suction. Runs already sealed get a check of the signs before they are opened.
  No row, target, limit or status changes.

**Test versions (2026-12-23).** Section 9 gained "Test versions": up to three declared, imperfect versions may be scored, once each. Decided by the owner with all scores to
date in view, after T-ID had ended in MISFIT and the plan built on it was stopped. It changes no target, limit or row.

## 13. Limits of the freeze
Every table of results on these rows repeats the ones that apply.
- 67 of the 106 bands are the chosen floor, not a measured uncertainty.
- Second edition. Annulus outer wall at radius ratio 0.111 (±4.97%) and Corenflos Poiseuille-type moving wall (±5.63%)
  catch only errors above about 5%.
- Contradictions that remain between sources: Corenflos intermediate fixed wall (4.7 limits) and Poiseuille-type fixed
  wall (1.4) against KKH, both sides scored, by a comparison that assumes a Reynolds trend; annulus inner wall at radius
  ratio 0.1 against Wang et al. (5.6% against a 1% limit; Wang is not scored). The Couette rows are recorded contradictory
  (1.11 to 1.81 limits), though one smooth curve, not listed beforehand, meets all six (0.82). The rotating-pipe source at
  N 0 is marginal (1.08) against the joint pipe law and agrees with the pipe row at the same Re_b (0.10). **A full pass
  is not claimed to be possible.**
- Limits not confirmed: curved channel convex R 3, 10, 20 and 40.5 and rotating pipe N 4 (their profiles do not close the
  momentum balance; cause not established); supersonic CH15A (an independent simulation differs by 3.1%); rough pipe r/k
  30.6 and 60 (scatter of the source's own points). Rough pipe r/k 15 is not on this list: its scatter was mostly misread
  values in our file (the farthest point is -1.8% on the scan, not -4.3%; two readings agree, `nikuradse_second_reading.md`).
- Known data errors, rows unchanged (coordinator, 2026-12-22). (a) Rough pipe r/k 15: the scan prints log Re 6.008 where
  the row uses 6.006 (Re 0.46% low, lambda unchanged). (b) Rough pipe r/k 126, **a declared exception to the selection
  rule** (the largest-Re fully rough point of each r/k): the rule picks log Re 5.987, a point missing from our file, with
  lambda 0.46% lower. The row keeps 5.970, a correct reading whose columns agree; the printed k_s+ of the 5.987 line
  contradicts its other columns. A verdict on r/k 126 that a 0.46% lower centre would flip is reported as undecided.
- Every count of passed rows published for the second edition stands beside the same count under the first edition.
- **Text at the top of every table of results on these rows** (second edition). The scorer's file is unchanged, and where
  it prints 69 of 108 floor limits and 25 centres with no second route, this text holds instead and stands directly above
  the tables:

  > Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
  > 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
  > confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
  > 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.
- Neither the rows nor the bands were set blind (section 9).
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both
  only if its fixed wall lands between 0 and +0.91%.
- Sink flow, Re_θ at K 2.5e-6 (±17.9%): catches large errors only, and the evidence for the width lies on the low side
  only. A pass there does not show accuracy.
- Sink flow, the three H rows and Re_θ at K 2.75e-6: the centres are read off small printed figures (±0.005 in H, ±4 in
  Re_θ), a third of the 1% H band.
- Superpipe 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_τ 3009 and 6010: 0.3% is probably too tight, because independent simulations of this flow at lower
  Re_τ differ from this source by 0.5 to 1.2%.
- 20 of the 106 scored centres have no second route and 13 more are checked only indirectly (section 11 item 5, which
  counts all 108 rows of `rows.json`).
- Results may be called "converged 1-D scores on the wall-bounded 1-D rows". They are not
  comparable with SU2 or v7 scores.
- **Free shear.** A pass means "inside the scatter of measured spreading rates", not accuracy and not prediction: these are
  calibration flows. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the
  jet averaging window were not set blind.
- **Transitional roughness.** The rows test the shape of the transition for a given k_s, not drag from geometry. The two
  Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The
  graphite row at Re_τ 90 also tests the smooth channel near relaminarisation. k_s/δ is 0.145 to 0.222 on three rows.
  **Limits not confirmed: all six transitional rows.** Each row's k_s is an input whose uncertainty no source states, and the limit does not contain it. For grit, one group gives about 1.0 and 0.87 S_z from the same simulations, mainly because the matching line differs. On the source's own curve that is about 0.3 to 0.45 in ΔU⁺, as large as the limit (0.3). For graphite and Barros no second value exists. A pass or a miss on these rows is quoted with this sentence, and a miss by less than 0.45 on a grit row is not evidence against a model's transition. Status and count are unchanged. This holds for every model.
- **Calibration labels** of the 108 rows and of F7 follow different standards (S-A is "source not read" on the first and
  "unverified" on the second; the 108 have no principle-c1 label). They are reconciled before any count is compared
  across families.
- **Annulus limits, checked again from the sources (2026-12-23, [judge](../judge/annulus_limits_audit.md)): upheld with limits, none changed.** Nine of the twelve are the 1% floor, which is
  the rule's value and not a measured accuracy. Two things weren't disclosed before. (1) Zhao, Wang & Lyu (arXiv:2601.04590), by the same group as Wang, was left out of the source list without a
  reason given; with it the inner wall at radius ratio 0.5 would have about 1.56% in place of 1%, and no other limit would change. It isn't admitted: our errors on these rows are known to us, so
  the choice would not be blind, and it would loosen a limit. (2) On the inner wall at 0.111 that group doesn't agree with itself (Wang +5.6%, Zhao +1.1 to +2.6% from the row's source), so the 1% there is
  doubtful. The spread of plain-channel simulations, about 2.8% between the lowest and Lee & Moser, isn't admissible evidence on an annulus limit under section 5.
- **Two more annulus sources at radius ratio 0.1, disclosed and not admitted (2026-12-23), for the reason given above for Zhao.** Inner over outer wall stress: Boersma & Breugem 2011, Table 2, 1.65 and 1.58 at
  U_b H/ν about 4170 and 6270 (Reynolds numbers inferred; no uncertainty stated); Bagheri, thesis, University of Manitoba, Table 3.2, 1.53 at about 4470 (1.56 from the zero of stress; rounding about 2%).
  With Wang's 1.61 and 1.59, three groups span about 8%.
