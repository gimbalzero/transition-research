# The 1-D benchmark (B1D): specification

**Status: the 108 wall-bounded rows are FROZEN WITH LIMITS, 2026-12-21** (`../judge/b1d_spec_draft4_gate.md`; limits in
section 13). Free shear (F7) and transitional roughness are not frozen (section 11). No model has been scored.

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
  self-similar**.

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
| | Couette-Poiseuille, four data sets | 18 | Re_τ or u_τ on each wall | ready |
| F3 rotation, curvature | spanwise-rotating channel | 12 | Re_τ on each wall | ready |
| | axially rotating pipe | 5 | λ | ready |
| | curved channel | 10 | C_f on each wall | ready |
| F4 transpiration | injection/suction channel | 2 | C_f on each wall | ready |
| F5 roughness | fully rough pipe and channel | 7 | λ (5), ΔU⁺ (2) | ready |
| | transitionally rough channel | none yet | ΔU⁺ | data in the repository; rows to be made |
| F6 supersonic | channel | 4 | C_f | ready |
| | pipe | 3 | C_f | ready |
| F7 free shear | plane jet, round jet, plane wake, round wake, mixing layer (r = 0, 0.6, 0.9) | none yet | spreading rate S | data in the repository; rows to be made |
| F8 accelerating layer | sink flow | 6 | Re_θ (3), H (3) | ready |

"Ready" means the rows exist in [`rows.json`](rows.json) (108 rows, 82 distinct cases, rebuilt by
`tools/b1d_rows.py --check`) and are frozen with their bands. It does not mean that any model has been scored.

**Reported, never scored:** homogeneous shear, strain and rotation, and isotropic decay (ordinary differential
equations in time).

**The name.** Until F7 and transitional roughness have rows, results are labelled "wall-bounded 1-D". Known classes with
no data here (heated, stratified, Ekman, oscillating, Taylor-Couette) are listed with every result.

## 4. The scored number
1. Solve the rule's own 1-D equations for the row's case, driven by the input the row gives (Re_τ, flow rate or wall
   speed).
2. Solve on n and 2n points. They must agree within min(0.1%, w/5), or min(0.1% of |centre|, w/5) for absolute bands.
   If they do not, keep doubling, up to n = 25600.
3. The finest value is the score. A tenfold tighter iteration tolerance must change it by less than a tenth of that
   limit.

4. **Which solution.** Symmetric flows are solved on the half domain with symmetry. Every case is solved from two starts:
   ν_t = min(0.41 u_τ d, 0.09 u_τ L), and ten times that. Here d is the distance to the nearest wall, u_τ is that wall's
   value in the reference data, and L is the half gap, the pipe radius, the open-channel depth, or the layer thickness
   for the sink flow. For two-equation models k = u_τ²/0.3 where that ν_t is above ν, falling as d² to the wall, and
   ω = k/ν_t.
   - A solution is **laminar** if its largest ν_t/ν anywhere is below 1. It is not the answer to a turbulent row.
   - Both starts turbulent and equal within the limit of step 2: that value is scored.
   - Both turbulent and different, or one turbulent and one laminar: "not unique". Both values are printed.
   - Both laminar: "laminar".
   - Either start fails step 2 or 3, or fails to converge: "unconverged", whatever the other start gives.

### Settings that decide a verdict
- **Rotation (rotating channel, rotating pipe).** One rule for every model: the equations are written in the frame in
  which the walls are at rest, and vorticity and strain rate are those of the velocity in that frame. The Coriolis force
  enters the mean momentum only. Models built on strain rate alone do not depend on this choice; S-A and SST do. Their
  inertial-frame vorticity result is printed beside the score and never scored.
- **Curved channel.** One-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from
  the missing cells as well as from the rule. This is printed with the row.
- **Sink flow.** Solved in similarity variables with boundary-layer (shear-only) production. A non-zero free-stream k or
  ω cannot be self-similar there, because the model makes both decay while similarity needs them to grow. For k-ω and SST
  the ambient values are therefore taken to zero, not to the values of design section 6: the solve is repeated with
  k outside the layer reduced tenfold each time and ω outside held at 10 U_e/L (L is the distance to the sink), so
  that μ_t/μ outside falls with k. This is repeated until Re_θ and H stop changing within the limit of step 2. If they do
  not settle within eight reductions, the row is "cannot run". The domain ends at three times the thickness at which
  U = 0.99 U_e, and doubling it must change nothing beyond the same limit. S-A keeps ν̃ = 3ν, which is self-similar.
- **Roughness function ΔU⁺.** Smooth U⁺ minus rough U⁺ at the same Re_τ and the same height, averaged over
  0.2 ≤ y/H ≤ 0.3. **The reference is measured the same way**: smooth DNS (the channel rows' files, interpolated in
  log Re_τ) minus the rough DNS. For the rough DNS the height is measured from the zero-plane, y − d with d = 0.092 H; a
  model's wall is at its zero-plane. The model's smooth and rough runs both use half-height H and the row's Re_τ. (Taking
  H − d for the rough run would move ΔU⁺ by 0.05 to 0.07, by the judge's estimate; it is not done.) The authors' own number is a shift from ln(y⁺)/0.4 + 5.2 at a single height and is
  recorded in the row's note.
- **Supersonic flows.** As in the source simulations: ideal gas with γ = 1.4; isothermal wall; uniform pressure across the
  layer; Sutherland viscosity with S/T_w = 0.41 (fits the viscosity printed in the source files within 0.1% at Mach 1.5
  and 0.5% at Mach 3); Pr = 0.72 for the channel and 0.71 for the pipe, as each source states; a
  uniform force per unit volume (the source's total stress is linear in y). For both flows, with h the half-height or the
  pipe radius: Re_b = 2ρ_b u_b h/μ_w, C_f = 2τ_w/(ρ_b u_b²), M_b = u_b/c_w, ρ_b and u_b being the bulk density and the
  mass-weighted bulk velocity. Models: Pr_t = 0.90; k and ω (or ε) equations in conservative
  variable-density form; S-A with the local ν = μ/ρ; no compressibility corrections.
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
    the same.)
  - **c. The source against itself, w_c**, below.
  - **The floor** of design section 4.1 is used only when neither a nor b exists.
  - **Partial uncertainties.** A figure that covers only statistical sampling leaves out grid, box size and calibration.
    The band is then the largest of it, b, c and the floor.
  - A band wider than 25% of its centre is flagged. A band narrower than 0.2% is printed with a warning, because the
    solver check is 0.1%.
  - Today a sets 6 bands, a partial figure 2, b 16, c 4 and the floor 80.
  - Superpipe: the row's paper gives U⁺ ±0.57% (p. 142) and the 2005 paper gives λ ±1.1% (p. 434), neither with a level.
    Both are therefore doubled, to 2.2% on λ.
- **Every centre is checked against its own data** by a second route wherever the data allow
  (`validation/turbmom_b1d_targets.py`).
- **A source against itself (w_c).** For a row, w_c is the largest difference between its centre and any value the source's
  own other numbers imply for it, over **all** the routes that script prints for the row. Where it exceeds the other parts, it
  sets the band. A reference cannot be sharper than it is consistent with itself. Today this sets four bands:

| Row | w_c | Route that sets it |
|---|---|---|
| Couette-Poiseuille KKH CP2, fixed wall | 0.9% | force balance with the other wall |
| Couette-Poiseuille KKH CP2, moving wall | 8.4% | force balance with the other wall |
| Couette-Poiseuille KKH CP3, moving wall | 15.4% | force balance with the other wall |
| Supersonic channel, Mach 3 | 2.3% | total stress of the profile, which implies a wall stress 2.3% higher |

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
| cannot run | the rule has no defined form for this flow | fail |
| not run | nobody has run it yet | no score is reported for its family |

- **Printed beside every score:** rows passed at w/2, w and 2w; signed error per row; and the profile errors of design
  section 4.2, which are not scored.

## 6. The score
- Flow score: share of its rows passed. Family score: mean of its flows. Headline: mean of the families.
- A family enters the headline only when all of its rows have been run for every column shown. F5 enters on its seven
  fully rough rows and is labelled "fully rough only" until transitional roughness has rows.
- Every table prints rows passed as well, because a mean of families hides how many rows stand behind it.

## 7. Reference models
S-A with f_t2; k-ω 2006 with its stress limiter and TMR's k-production limiter (the "klim" form); SST 1994 with
vorticity production. The equations,
constants and ambient values are those of design section 6. Rotation and curvature corrections are printed as side
columns on F3 only. Each model uses its own published roughness condition on F5.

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
- **Not blind.** Our code had touched the data of 106 of the 108 rows before the benchmark existed. Every table says so.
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
- **Effect of scoring in 1-D, stated in advance.** It turns k-ω rows from fail (unsettled mesh) to a real verdict. The
  spectral values put at least 7 of them inside the band. This helps a reference model, not our rule.
- **Not comparable** with scores from SU2 or from benchmark v7.
- **Fitted rows.** Rows on data a rule's constants were fitted to are marked and counted apart, for every column.
- **Blind test.** `vault/heldout1` stays sealed. It is opened once, for a frozen rule, on the owner's decision.
- Our rule is scored once, with its constants frozen, after the three reference columns are in.

## 10. When is 1-D checked off?
"Checked off" has one meaning, and it needs every flow in section 3, free shear and transitional roughness included:
- **The benchmark** is checked off when every flow has rows, every row has a verified status for the three reference
  models, and the judge has passed the result.
- **Our rule** is checked off in 1-D when it passes every row of that full set. The rule meant is the frozen set
  `principle-c1`, or a later frozen set named before it is scored. Otherwise each failing row is listed with the
  assumption it points to, and that list starts the next 1-D derivation.
- Results on the present 108 rows are interim, are labelled "wall-bounded 1-D", and check nothing off.
- Our rule is run only when the owner says so. The owner also decides when to move to 2-D.

## 11. Open before the freeze
1. **Free-shear rows (F7).** Definitions, sources and bands for the seven similarity cases.
2. **Transitional-roughness rows (F5).**
3. **Bands: closed for the 108 rows** (rule in section 5, judged in `../judge/b1d_spec_draft4_gate.md`). Still wanted:
   primary papers that could not be obtained (listed in [`bands_notes.md`](bands_notes.md)); their rows stand on the floor.
4. **Range of Wilcox's roughness condition.** It is stated up to k_s⁺ of about 400; the Nikuradse rows go to about 3000.
   The k-ω result there is an extrapolation and is labelled so.
5. **How well each centre is checked.** Only the first line is a check of the scored number by another route:

| Check | Rows |
|---|---|
| second route to the scored number | 65: pipe 6, Superpipe 6, open channel 6, KKH 6, CPQS 5, rotating channel 12, curved channel 10, injection 2, supersonic 7, rough pipe 5 (the paper's own fitted law) |
| identity between columns of one file | 5: rotating pipe (the judge also integrated the profiles: within 0.005%) |
| wall slope only, which does not test the scored number | 11: channel 5, Couette 6 |
| read against a different definition | 2: rough channel ΔU⁺ |
| none; the source gives one number | 25: annulus 12, Corenflos 5, Cheng 2, sink flow 6 |

   The last three lines stand on the transcription alone and are marked so in every table. The open channel row at Re_τ 994
   and the supersonic channel centres are themselves profile integrals; for the supersonic ones the second route is the total
   stress.

## 12. Targets corrected on 2026-12-21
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

## 13. Limits of the freeze
Every table of results on these rows repeats the ones that apply.
- 80 of the 108 bands are the chosen floor, not a measured uncertainty.
- Neither the rows nor the bands were set blind (section 9).
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both
  only if its fixed wall lands between 0 and +0.91%.
- Superpipe 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_τ 3009 and 6010: 0.3% is probably too tight, because independent simulations of this flow at lower
  Re_τ differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly (section 11 item 5).
- Results may be called "converged 1-D scores on the wall-bounded 1-D rows". They say nothing yet about free shear or
  transitional roughness, and are not comparable with SU2 or v7 scores.
