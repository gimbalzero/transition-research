# The 1-D benchmark (B1D): specification

**Status: draft 2 for the judge, 2026-12-21** (answers `../judge/b1d_amendment3_gate.md`, NOT FROZEN). This page is the whole 1-D benchmark. Nothing about 2-D or 3-D is needed
to run it, and no 2-D or 3-D result can change a score in it. Once frozen it governs; `../benchmark_1d_design.md` keeps
the history, the reasons and the judge's answers. For the 1-D set this page replaces design sections 4.3, 7, 9, A1.1,
A1.3, A2.1-A2.4, 19 (N1) and 20. It keeps sections 4.1, 4.2, 5 and 6, except where it says otherwise below. The parked 2-D and 3-D work is in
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
`tools/b1d_rows.py --check`) and were frozen with limits by the judge. It does not mean that any model has been scored.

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

4. **Which solution.** Symmetric flows are solved on the half domain with symmetry. The solve starts from a turbulent
   state (ν_t⁺ = 0.41 y⁺, capped at 0.09 Re_τ). It is repeated from a second start with ten times that ν_t. A solution
   with ν_t = 0 everywhere is not a turbulent solution and is discarded. If the two starts give values further apart than
   the limit in step 2, the row is "not unique" and both values are printed.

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
  μ_t/μ outside the layer reduced tenfold until Re_θ and H stop changing within the limit of step 2. If they do not
  settle, the row is "cannot run". S-A keeps ν̃ = 3ν, which is self-similar.
- **Roughness function ΔU⁺.** The model's own smooth-channel U⁺ minus its rough-channel U⁺, at the same Re_τ and the same
  y/H, averaged over 0.2 ≤ y/H ≤ 0.3. The value against the authors' line ln(y⁺)/0.4 + 5.2 is printed beside it, not
  scored. Reason: the row tests roughness; the smooth log law is already tested by F1.
- **Supersonic flows.** As in the source simulations: ideal gas with γ = 1.4; isothermal wall; uniform pressure across the
  layer; Sutherland viscosity with S/T_w = 0.41 (fits the viscosity
  printed in all eight source files within 0.3%); Pr = 0.71; a uniform force per unit volume (the source's total stress is
  linear in y); Re_b and M_b as defined in `rows.json`. Models: Pr_t = 0.90; k and ω (or ε) equations in conservative
  variable-density form; S-A with the local ν = μ/ρ; no compressibility corrections.
- **Injection and suction.** Constant wall-normal velocity V. Turbulence wall values are the smooth-wall ones; Wilcox's
  mass-transfer ω condition is printed beside k-ω, not scored.
- **k-ω on rough walls** is scored with Wilcox's published roughness condition. The earlier "reported only" rule came from
  a gap in SU2 and no longer applies.

## 5. Pass or fail
- **Centre and band** (w) come from `rows.json`, by the rule of design section 4.1. They are fixed before any model is
  scored.
- Each row has exactly one status:

| Status | Meaning | Counts as |
|---|---|---|
| pass | inside w | pass |
| fail | outside w (listed as "near" if inside 2w) | fail |
| unconverged | step 2 or 3 of section 4 not met | fail |
| not unique | step 4 of section 4: two starts, two answers | fail |
| cannot run | the rule has no defined form for this flow | fail |
| not run | nobody has run it yet | no score is reported for its family |

- **Printed beside every score:** rows passed at w/2, w and 2w; signed error per row; and the profile errors of design
  section 4.2, which are not scored.

## 6. The score
- Flow score: share of its rows passed. Family score: mean of its flows. Headline: mean of the families.
- A family enters the headline only when all of its rows have been run for every column shown.
- Every table prints rows passed as well, because a mean of families hides how many rows stand behind it.

## 7. Reference models
S-A with f_t2; k-ω 2006 with the stress limiter in the klim form; SST 1994 with vorticity production. The equations,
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
    old rule the judge counts S-A 11, k-ω 0 and SST 3 of 59 passed; another 13 k-ω and 5 SST rows sit inside their band
    but were not settled on the mesh.
  - Supersonic SU2 values, seen by the coordinator in the helper's session and not committed.
  - Independent 1-D spectral values for S-A and k-ω, close to the forms used here, on 23 rows
    (`data/dedalus_wall1d/results.csv`).
  - The old benchmark's results for S-A, k-ω and our rule.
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
3. **Bands.** All 108 are floors we chose; 92 primary papers were not read for a stated uncertainty. Whether to replace
   the floors by the sources' own uncertainties is the owner's decision, and it is settled before any reference model is
   scored, so that no band can be moved after seeing a score.
4. **The four supersonic channel targets are wrong and must be replaced.** `rows.json` takes C_f from the header of each
   source file. The friction computed from the same file's profile, 2τ_w/(ρ_b u_b²), is 1.28 times the header value for
   CH15A, CH15B and CH15C and 0.71 times for CH3. The three pipe headers agree with their profiles within 0.1%, so the
   two flows are now graded on different definitions. The channel header's definition is unknown (paper not read).
   Proposed centres, on the pipe's definition: 0.00779, 0.00640, 0.00535 and 0.00700. Found by the 1-D solver helper
   and recomputed by the coordinator on 2026-12-21. **No supersonic channel row may be scored until this is fixed in
   `tools/b1d_rows.py` and judged.**
5. **Range of Wilcox's roughness condition.** It is stated up to k_s⁺ of about 400; the Nikuradse rows go to about 3000.
   The k-ω result there is an extrapolation and is labelled so.
