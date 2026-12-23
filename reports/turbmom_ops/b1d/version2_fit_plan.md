# Version 2: calibration plan on the ω frame

**Status:** plan for the judge (GATE), 2026-12-23. **Nothing fitted, nothing solved.** Written before T-ID has been run on real data. Algebra and row counts: [script](../../../validation/turbmom_v2_fit_plan.py), `.log` beside it.
Not used: sizes of errors on scored rows, scores files, injection/suction data. *Seen:* the direction of misses on scored rows that stands in the pages named by the task ([direction](version2_direction.md)). No choice below is argued from it.

## 0. The plan in short

1. **What it is.** SSG/LRR-ω with **one** set of pressure constants for every flow instead of a blend of two. The equations are published; ours is one set from declared simple flows, frozen. Novelty N0.
2. **The broken assumption it repairs:** version 1's stress is set by the local length alone, so nothing is carried across the layer and rotation doesn't act.
3. **Up to eight numbers are fitted, in three steps that don't feed back:** five pressure constants (homogeneous shear, T-ID); at most one scale constant (homogeneous shear); two wall constants (channel and pipe friction). Three follow by algebra. The rest is held as published.
4. **It can't be a full pass.** Six transitional rough rows have no form, and the five free-shear rows have no finished solver.
5. **It may be no better than the published model.** Section 9 says when, and has a check that costs fourteen solves and comes before any scoring.

## 1. Why the wall constants must be refitted at all

By algebra, at constant stress and P = ε (c = −uv/k there):

    κ² = (β − α C_μ) c³ / (σ C_μ²)

- With the published near-wall numbers c = 0.305 and κ = 0.4195, as the solver gives. **κ goes as c^1.5:** a change of c by 0.01 moves κ by 5%. T-ID sets c. So its set can't be put under the published wall constants: friction at every Reynolds number would move.
- The published pair doesn't share one κ either: its outer constants alone give 0.453, its near-wall ones 0.4195.
- C_μ isn't a constant of its own (rescale ω). Only α, β/C_μ, σC_μ, D and the numbers inside the blending count. C_μ = 0.09 is kept as a unit.

## 2. Every constant

| Constant | Published near wall / outer | Where the published value comes from | In version 2 | Why |
|---|---|---|---|---|
| g1, g1\*, g3\*, g4, g5 (pressure) | 3.60, 0, 0, 1.94, 1.16 / 3.40, 1.80, 1.30, 1.25, 0.40 | LRR with c2 = 0.52, recalibrated to a boundary layer's log law / SSG | **fitted, step A,** one set everywhere | the list's own shear flows set them (T-ID) |
| 0.8 in front of k S | 0.8 / 0.8 | exact for isotropic turbulence under sudden strain | exact | - |
| quadratic slow term | 0 / 4.2 | SSG | **0** | left out in T-ID before any number; a fit with it has no verdict there |
| β | 0.075 / 0.0828 | decay; n = C_μ/β = 1.20 / 1.09 | held | measured decay exponents scatter by more than these two differ (*from memory; to be checked with a source before the freeze*) |
| α outer | 0.44 | converted from an ε equation | **fitted or held, step B** | sets P/ε of growing shear, 2.09 as published |
| α near wall | 0.5556 | log slope | **from κ, step C** | formula of section 1 |
| σ near wall | 0.5 | log law, near-wall profile | **fitted, step C** | with κ given it moves the additive constant |
| κ | 0.4195, a result | - | **fitted, step C** | stands for α near wall; not an extra number |
| σ outer | 0.856 | converted from an ε equation | **derived** | makes the outer set's κ equal the near-wall one: σ = (β − αC_μ)c³/(κ²C_μ²) |
| σ_d outer | 1.712 | twice σ outer, by the conversion | **derived,** 2σ | same conversion; 0 near the wall as published |
| D near wall / outer | 0.0675 / 0.22 | recalibrated to the boundary layer's log law with c2 / typical value, first source not traced | **held** | the judge's condition. *Weak point:* 0.0675 was tuned together with a c2 that step A replaces |
| blending: 500, 4, 4th power | same | Menter | held | nothing on the list fixes them |
| wall value of ω | 6ν/(βd²) | exact solution of its own equation | derived | - |
| Pr_t | 0.9 | published | held, supersonic rows only | nothing on the list fixes it |
| B_s | - | Nikuradse, defines k_s | **imported,** 8.5 | SPEC section 9, first exception |

**Count:** fitted 8 at most (5 + 1 + 2), imported 1, held 8 (β twice, D twice, three in the blending, Pr_t; α outer too if step B holds it), derived 3 (α near wall, σ outer, σ_d). C_μ is a unit. The registry entry with these labels is part of the freeze.

## 3. Order, flows and objectives

| Step | Fits | Flows of the SPEC list | Objective |
|---|---|---|---|
| **A** | g1, g1\*, g3\*, g4, g5 | homogeneous shear without rotation; the channel's log layer as T-ID uses it | T-ID's own fit, as gated. Nothing is refitted here: the best point of its main run is taken |
| **B** | α outer, β outer held | the same shear runs, those with measured histories of ε/k and P/k | the change of ln(ε/k) along each run against ∫(α P/k − (β/C_μ) ε/k) dt. T-ID's times and weights by paper, and its fitted trend in 1/Re_λ |
| **C** | κ, σ near wall | plane channel Re_τ 934, 2004, 4179; pipe Re_τ 1132, 1972, 3027, 6008, 12055; six Superpipe points | friction, below |
| **D** | nothing | decay; channel 186, 547; pipe 496 | printed |

**Why this order.** A and B hold no wall and no model of ε beyond what is measured, so they can't be bent to make friction right. C takes their result as given. **No step is repeated after a later one.**

**Rule for step B.** If the 95% interval of the fitted P/ε contains the published 2.09, or the answer changes when the trend is taken as 1/Re_λ², α outer stays 0.44: the data can't tell. Otherwise the fitted value is taken.

**Step C, objective.** For each flow r = ln(U_b⁺ model/source), or ½ ln λ for the Superpipe (with the sign turned), over w, the row's half-band by rule 8 ([bands.md](bands.md); for λ, half of it):

    J = mean of (r/w)² over the channels + the same over the DNS pipes + the same over the Superpipe

- *Three groups of weight one,* because errors within one source go together. One group doesn't win by having more points.
- *Only Re_τ of 900 and above.* κ and the additive constant are high-Reynolds-number numbers, and y⁺ 100 then lies below y/h 0.11, the same cut as for Q1. The three lower points are not in J, but their rows count as calibration rows (section 6).
- *Not in J:* profiles, centre-line velocity, Q1, Q2, any rate of rotation, curvature, moving walls.
- *Uncertainty of κ and σ:* each group is shifted by its own w, linearly from the final Jacobian, and the three effects are added in quadrature. Printed, never used to choose.
- *Not used:* the boundary layer (list, but no 1-D form), the round wake (list, but it needs the free-shear solver, unfinished for this model).

## 4. Numbers for running the fit

| Item | Fixed |
|---|---|
| Solver | `src/turbmom/b1d_ssglrr.py`, constants through an option; option off is bit-identical (test) |
| Variables | κ and σ; α follows. Bounds κ 0.36 to 0.44, σ 0.3 to 1.0 |
| Optimiser | least squares, steps of 10⁻³, stop at 10⁻⁶ relative change |
| Starts of the fit | (0.40, 0.5), (0.38, 0.7), (0.42, 0.4). They must agree within 0.1% in both numbers |
| Starts of each solve | SPEC's two (normal and ten times ν_t) at the final point; the first one during the fit |
| Grids | fit on 400 cells. Final point on 800 and 1600: U_b⁺ within 0.1% (SPEC). If 400 differs from 1600 by more than 0.05% on any point, the fit is repeated on 800, once |
| Second code | `b1d_ssglrr_second.py` at the final point, all 14, within 0.1% |
| Rounding | κ, σ and every fitted constant to four digits; J is evaluated again with the rounded set, and that set is frozen |
| Running | `tools/run_resumable.sh`, each finished solve saved; a resume shown bit-identical |
| Row guard | `tools/b1d_row_guard.py` around every solve. Declared in advance: rows 0 to 16 (channel, pipe), 17 to 22 (open channel) and 28 (annulus, radius ratio 0.99). Any other hit stops the run |

## 5. Stop rules

The page's author can't lift any of them. A stop is reported as a result, and the broken assumption is named first.

| # | Stops when | Then |
|---|---|---|
| S1 | T-ID says MISFIT | section 7 |
| S2 | the pressure set has no steady shear state at P = ε with positive normal stresses | step A's form is broken |
| S3 | a fitted number ends on a bound, or the three starts disagree | no fit; no wider bounds |
| S4 | smallest over largest singular value of the Jacobian (in units of w) below 0.01 | σ near wall stays 0.5, κ alone is fitted; once |
| S5 | at the final point: a laminar or second solution, a pair above 0.1%, the second code off by more than 0.1%, a negative normal stress | no freeze |
| S6 | J/3 above 1, or any of the 14 beyond 2w | the frame can't carry channel and pipe friction with one κ and one additive constant. **No third wall constant is added** |
| S7 | after the freeze | nothing is refitted, whatever a row or a check shows |

One fit per step. A repeat is allowed only for a fault shown without looking at J.

## 6. What counts as calibration

For this law an open channel is half a channel (no surface term), and an annulus of radius ratio 0.99 is a channel to within 1%.

| Rows (of the 115) | Number | Label |
|---|---|---|
| channel, pipe | 17 | calibration, the three below Re_τ 900 included |
| open channel | 6 | calibration: twins. Two lie within 2% of a fitted channel; the others are on the same friction curve, so **all six** are counted |
| annulus 0.99, both walls | 2 | calibration: twin |
| rough walls | 13 | calibration (B_s); six of them "cannot run" |
| **calibration** | **38** | |
| outside the list | 77 | 72 wall-bounded and 5 free shear (no finished solver) |

- The headline is "passes outside the list, of 77", beside the total. Two injection rows stay closed.
- *Stricter than the rule of 2%, on purpose.* The judge may loosen it for the open channel at the highest Reynolds number, which lies beyond the fitted channels.
- If the rough-wall form doesn't join (section 8), its 13 rows are "cannot run" and are not calibration rows.
- **Register:** every parameter set tried counts once per flow it is solved on. Upper limit written in before the run: 3 starts × 10 steps × 3 sets × 14 flows = 1260. That is a fit on the calibration list, so I propose a line of its own beside M. **For the judge.**

## 7. What each outcome of T-ID does to this plan

| T-ID | Pressure constants | Step C | Rotation and curvature rows (27) |
|---|---|---|---|
| **MISFIT** | none | not run | **The plan stops.** One set can't follow plain shear. No runs are dropped, the published set isn't put in its place, no quadratic term is added by this page. A judged derivation names the broken assumption |
| **FIXED** | T-ID's best set | as written | **predictions** from flows without rotation |
| **OPEN, not counted** | T-ID's best set; the open constant is *not* chosen by hand | as written | predictions, with a warning: the two ends of the open interval, the others refitted by T-ID, are carried through step C and run on the off-row points of section 9. Their spread is printed as the prediction's uncertainty. The frozen set doesn't change |
| **OPEN, counted** | T-ROT is run, once. *One set fits:* its joint set | as written | **calibrated on rotating homogeneous shear;** counted apart, never called predictions |
| | *No single set fits* | not run | the coordinator's stop: class-limit report |
| | *T-ROT undecided* | **not run without a ruling** | the exception can't be used, and the list is known to leave rotation open. My proposal: go on as "not counted", if the judge agrees |
| **UNDECIDED** (depends on the trend) | the best set with 1/Re_λ | as written | as "not counted"; both trends' sets are carried through as the spread |

In every case a chosen "best point" of an open constant is weakly set. **An open constant is not a prediction of its value.**

## 8. Fully rough walls: how the form joins

**What exists:** D90 revision 2, for version 1's length: the fluid keeps the wall's speed up to a height δ, and above it the smooth law is unchanged at the true distance from the zero plane. Open for the judge; revision 1 is sound with limits.

**On the ω frame it needs its own derivation,** because the stresses and ω must be given at δ. The form that follows from the same definition:

- U₀⁺, R₀⁺, ω₀⁺ are the law's own smooth profiles at constant stress. δ⁺ solves U₀⁺(δ⁺) = ln(k_s⁺)/κ + B₀ − 8.5, with B₀ the law's own additive constant.
- The domain starts at y = δ, with U the wall's speed and R = R₀⁺(δ⁺)u_τ², ω = ω₀⁺(δ⁺)u_τ²/ν. The distance in the blending counts from the zero plane.
- At constant stress U_r = U₀(y) − U₀(δ) exactly, so k_s means what it is defined to mean. δ = 0 gives the smooth wall.
- No constant beside B_s. *Known before:* taking roughness wall values from the smooth solution at a distance is Aupoix's method.

**Owed before the freeze:** the derivation as an entry of its own, two codes, its own gate. **If that isn't done, version 2 goes without it** and the 13 rows are "cannot run". It never delays or changes steps A to C. In a small channel the form loses a term of order δ/h, as in D90s.3.

## 9. What would make it no better than the published model

Plainly:
1. **If T-ID's set lies between LRR and SSG,** step C mostly restores the same κ and additive constant. Then version 2 is the published model with other digits.
2. **The parts that decide flows other than plain ones are the published ones:** ω equation, blending, diffusion, no wall term in the pressure.
3. **Plain friction can't show an improvement.** The 23 plain rows are calibration rows.
4. **Its declared misses are shared:** the slope at y⁺ 60 to 100, and no effect of rotation on a contraction (exact for a law of this kind).
5. **If a pressure constant is open,** the response to rotation is partly fitting noise.

**Check before scoring.** Version 2 and published SSG/LRR-ω are solved on seven off-row points. No data are involved.

| Flow | Point | Nearest row, largest difference of an input |
|---|---|---|
| Couette | Re_c 7000 | 30% |
| rotating channel | Re_b 15000, Ro 0.3 and 1.0 | 53%, 50% |
| rotating pipe | Re_b 60000, N 0.5 and 1.0 | 55%, 55% |
| curved channel | Re_b 40000, r_c/H 8 | 54% |
| annulus | radius ratio 0.35, R_b 12000 | more than 100% |

**Rule:** if the friction differs by less than 2% on every wall of all seven, version 2 repeats a scored model. It is then reported as such and the coordinator decides whether a scoring is worth it. My guess at the odds of that: 15%.

## 10. What stays a prediction, and what is frozen before scoring

**Never fitted, chosen or checked before the scoring:** moving walls (Couette, Couette-Poiseuille, 22 rows), annulus (10), curvature (10), spanwise rotation (12), axial rotation (5; both rotation groups unless T-ROT is used), supersonic (7), sink flow (6).

Written into the freeze commit, with numbers from the frozen set:

| # | Prediction | How it is got | Fails if |
|---|---|---|---|
| F1 | friction at channel Re_τ 186, 547 and pipe 496 | solve; calibration flows, but not in J | outside the row's band: the wall layer doesn't carry down to low Reynolds number |
| F2 | centre-line minus bulk velocity, channel 4179 and pipe 12055 | solve | off by more than 0.2 u_τ: the outer part is wrong though friction is right |
| F3 | b₁₁, b₂₂, −uv/k in the log layer | algebra | off the simulation's by more than T-ID's error for a paper |
| F4 | window of rotation in which homogeneous shear grows; cancelled share in the rotating pipe | algebra from step A | compared with HOM12, HOM14, HOM27, reported, no verdict (T-ID's page) |
| F5 | the seven points of section 9, for both models | solve | no data: this freezes the *sign* of the difference from the published model for each flow |
| F6 | **in words, per family:** which way friction moves from the published model on the rotation, curvature and moving-wall rows | from F5's signs | the scored rows move the other way in more than a quarter of a family |
| F7 | open channel equals half a channel to 0.1% | exact for this law | a coding fault |
| F8 | Q1 and Q2 at channel 1000, 2000, 5186 | solve | **declared miss.** I expect Q1 above 2.46 and Q2 at or above 0. Printed beside every score |

- No row is solved for these except the calibration rows F1 and F2 name.
- *No size is predicted for the scored families yet.* That needs the frozen set. A prediction for the rows it is meant to repair is an entry condition (SPEC section 9): F5 and F6 are my proposal for it, since a row may not be solved before it is scored.
- **My odds today:** T-ID allows step C 50%; step C passes S6 65% given that; more rows passed outside the list than the published model 35% given both; full pass 0.

## 11. For the judge

1. **D near wall held at 0.0675** although its partner c2 changes. Holding it obeys condition 3 of your ruling in its first reading; its purpose, the log law, is taken over by σ. Fitting it as well would make three wall constants for two measured numbers.
2. **Step B** changes the outer scale equation, which T-ID doesn't force. Is it within the decision, or must α outer be held?
3. **σ outer derived** from equal κ. The published pair breaks this by 8%. It adds an assumption: one κ in both parts.
4. Does step C's choice of Re_τ ≥ 900 need a different ground?
5. The count of a calibration fit in the register, and all six open-channel rows as twins.
6. T-ROT undecided: section 7.
7. F5 and F6 as the prediction that SPEC asks for.

## 12. Assumed, not checked

- κ by the formula is the law's asymptote. At finite Reynolds number the local slope is not κ (the shift and ln(y)/y terms of [v2_inner_length](v2_inner_length.md)), so the fitted κ may differ from a measured one. It is a constant of the law.
- That κ and σ near wall can be told apart by friction (S4 tests it).
- One pressure set near a wall means the wall's own effect on the pressure is left out, as in the published model.
- The pressure constants come from Re_λ of 10 to 85, carried to walls by an assumed trend.
- The solver runs stably with any set T-ID returns: not tried.
- Sources to open before the freeze: measured decay exponents; where 0.22 comes from.
