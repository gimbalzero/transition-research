# Version 2: calibration plan on the ω frame

**2026-12-23, 09:32 UTC: Stopped by T-ID's MISFIT (provisional until its audit); reopened only if the audit overturns it or a judged successor uses it.**

**Status:** [gate](../judge/v2_fit_plan_gate.md) on 9eb26b53: **GO WITH CONDITIONS.** Conditions 1, 2 and 4 to 13 are in, in the judge's words, on 2026-12-23 from 09:30 UTC, **before I had read T-ID's result.** Condition 3 is entered in SPEC by the coordinator.
**Step C stays closed** until the runner of condition 14 (section 4) has passed a short gate; it is not built. Scoring stays closed until a DERIVATION report and the freeze gate exist. **Nothing fitted, nothing solved.** First written before T-ID was run on real data. Algebra and row counts: [script](../../../validation/turbmom_v2_fit_plan.py), `.log` beside it.
Not used: sizes of errors on scored rows, scores files, injection/suction data. *Seen:* the direction of misses on scored rows that stands in the pages named by the task ([direction](version2_direction.md)). No choice below is argued from it.
*SEEN, missing from the first version (judge's finding 4):* screen S-ROT ([page](screen_rotation_response.md)) and its [audit](../judge/v2_rotation_response_audit.md). At the wall the published model runs on LRR. Putting SSG's constants there moved the unstable-wall error at Ro 0.9 from −34 to −6 points; changing g1\* alone, or g3\* alone,
moved it by about 21. **"One set everywhere" is also what that screen found helpful.** The ground for the choice is another one: the project's goal of one set for all flows (option A).

## 0. The plan in short

1. **What it is.** SSG/LRR-ω with **one** set of pressure constants for every flow instead of a blend of two. The equations are published; ours is one set from declared simple flows, frozen. Novelty N0.
2. **The broken assumption it repairs:** version 1's stress is set by the local length alone, so nothing is carried across the layer and rotation doesn't act.
3. **At most seven numbers are fitted, in two steps that don't feed back:** five pressure constants (homogeneous shear, T-ID) and two wall constants (channel and pipe friction). Three follow by algebra, two of them with an assumption. The rest is held as published.
4. **It can't be a full pass.** Six transitional rough rows have no form, and the five free-shear rows are not run until the solver is finished.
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
| β | 0.075 / 0.0828 | decay; n = C_μ/β = 1.20 / 1.087 | held | near wall: 1.20 is inside the measured range. Outer: belongs to the published outer pair, not because the data allow it; **declared miss, below** |
| α outer | 0.44 | converted from an ε equation | held | the published outer pair with β. With β at a value that misses decay, a fitted α would absorb that fault (judge) |
| α near wall | 0.5556 | log slope | **from κ, step C** | formula of section 1 |
| σ near wall | 0.5 | log law, near-wall profile | **fitted, step C** | with κ given it moves the additive constant |
| κ | 0.4195, a result | - | **fitted, step C** | stands for α near wall; not an extra number |
| σ outer | 0.856 | converted from an ε equation | derived, **assumed: one κ in both sets** | σ = (β − αC_μ)c³/(κ²C_μ²). In the log layer the outer set hardly acts, so the relation isn't tested |
| σ_d outer | 1.712 | twice σ outer, by the conversion | derived, 2σ, **assumed: one κ in both sets** | same conversion; 0 near the wall as published |
| D near wall / outer | 0.0675 / 0.22 | recalibrated to the boundary layer's log law with c2 / typical value, first source not traced | **held** | near wall: **held; the constant it was calibrated with has been replaced** |
| blending: 500, 4, 4th power | same | Menter | held | nothing on the list fixes them |
| wall value of ω | 6ν/(βd²) | exact solution of its own equation | derived | - |
| Pr_t | 0.9 | published | held, supersonic rows only | nothing on the list fixes it |
| B_s | - | Nikuradse, defines k_s | **imported,** 8.5 | SPEC section 9, first exception |

**Count:** fitted 7 at most (5 + 2), imported 1 (only if rough walls join), held 9 (β twice, α outer, D twice, three in the blending, Pr_t), derived 3 (α near wall; σ outer and σ_d with the assumption). C_μ is a unit. The registry entry with these labels is part of the freeze.

**Declared miss on a flow of the calibration list:** away from walls the law decays with n = 1.087. Measured values run from 1.15 to 1.45, the most precise being 1.18 ± 0.02 ([sources](../../../data/decay_exponent_review/README.md)). β outer is held because it belongs to the published outer pair, not because the data allow it. It is printed beside every score as missed.
It is not refitted in version 2, and no claim that the law fits decaying turbulence is made.

## 3. Order, flows and objectives

| Step | Fits | Flows of the SPEC list | Objective |
|---|---|---|---|
| **A** | g1, g1\*, g3\*, g4, g5 | homogeneous shear without rotation; the channel's log layer as T-ID uses it | T-ID's own fit, as gated. Nothing is refitted here: the best point of its main run is taken |
| **B** | **nothing** | the held shear runs that have ε | none. α outer is held at 0.44 with β outer 0.0828, as the published pair. The model's growth of ε/k is printed beside the runs, without a verdict |
| **C** | κ, σ near wall | plane channel Re_τ 934, 2004, 4179; pipe Re_τ 1132, 1972, 3027, 6008, 12055; six Superpipe points. **Each driven by its row's own input:** Re_τ for the channel, Re_b or Re_D for the pipes | friction, below |
| **D** | nothing | decay; channel 186, 547; pipe 496 | printed |

**Why this order.** A holds no wall and no model of ε beyond what is measured, so it can't be bent to make friction right. C takes its result as given. **No step is repeated after a later one.**
*Step B first fitted α outer. Withdrawn on the ruling: it had no error size, no named runs and no ground in a derivation.*

**Step C, objective.** For each flow r = ln(U_b⁺ model/source), or ½ ln λ for the Superpipe (with the sign turned), over w, the row's half-band by rule 8 ([bands.md](bands.md); for λ, half of it):

    J = mean of (r/w)² over the channels + the same over the DNS pipes + the same over the Superpipe

- *Three groups of weight one,* because errors within one source go together. One group doesn't win by having more points.
- *Only Re_τ of 900 and above.* κ and the additive constant are high-Reynolds-number numbers, and y⁺ 100 then lies below y/h 0.11, the same cut as for Q1. The three lower points are not in J, but their rows count as calibration rows (section 6).
  It was known that this frame does worst at low Reynolds number. The cut leaves those points out of J. F1 is printed beside S6, whatever it shows.
- *Not in J:* profiles, centre-line velocity, Q1, Q2, any rate of rotation, curvature, moving walls.
- *Uncertainty of κ and σ:* Each group is shifted by w and also tilted from −w to +w over its Reynolds-number range; all effects are added in quadrature. The correlation is printed. The points of section 9 are also solved at both ends of the weak direction.
  *What to expect* (judge's Jacobian off the rows, no data): correlation −0.995; shifts alone ±0.015 in κ and ±0.076 in σ; one tilted group moves κ by 0.013 to 0.021. **Friction is well fixed, the value of κ is not.** It isn't a measurement of κ, and isn't known better than about ±0.02 to 0.03.
- *Not used:* the boundary layer (list, but no 1-D form), the round wake (list, but it needs the free-shear solver, unfinished for this model).

## 4. Numbers for running the fit

| Item | Fixed |
|---|---|
| Solver | `src/turbmom/b1d_ssglrr.py`, constants through an option; option off is bit-identical (test) |
| Variables | κ and σ; α follows. Bounds κ 0.36 to 0.44, σ 0.3 to 1.0 |
| Optimiser | least squares, steps of 10⁻³, stop at 10⁻⁶ relative change; **to be named in the script (condition 14)** |
| Starts of the fit | (0.40, 0.5), (0.38, 0.7), (0.42, 0.4). They must agree within 0.1% in both numbers |
| Solver acceptance | the judged test of [b1d_rsm_coarse_false_states.md](../judge/b1d_rsm_coarse_false_states.md), section 5, passed first |
| Grid path | during the fit every solve follows **one stated path: 100, 200, 400 cells,** each from the grid before, and J is read at 400; a direct start on a fine grid isn't used. If 400 differs from the finest accepted value by more than 0.05% on any point, the fit is repeated on 800, once. *Reason (judge, off-row channel at Re_τ 1400):* started directly on 200 cells it converged to U_b⁺ 55.6, where 20.69 is right, with all normal stresses positive |
| Jumps | any solve that jumps from its neighbours is checked from the second start |
| Final points | to at least 3200 cells from both of SPEC's starts, pairs within 0.1% |
| Second code | `b1d_ssglrr_second.py` at the final point, all 14, within 0.1% |
| Rounding | κ, σ and every fitted constant to four digits; J is evaluated again with the rounded set, and that set is frozen |
| Running | `tools/run_resumable.sh`, each finished solve saved; a resume shown bit-identical |
| **Before step C, for a short gate (condition 14; not built yet)** | the fitting script with optimiser, row drive and grid path named; the registry file; a run on made-up friction data that returns known κ and σ; the acceptance test |
| Row guard | `tools/b1d_row_guard.py` around every solve. Declared in advance: rows 0 to 16 (channel, pipe), 17 to 22 (open channel) and 28 (annulus, radius ratio 0.99). Any other hit stops the run |

## 5. Stop rules

The page's author can't lift any of them. A stop is reported as a result, and the broken assumption is named first.

| # | Stops when | Then |
|---|---|---|
| S1 | T-ID says MISFIT | section 7 |
| S2 | the pressure set has no steady shear state at P = ε with positive normal stresses | step A's form is broken |
| S3 | a fitted number ends on a bound, or the three starts disagree | no fit; no wider bounds |
| S4 | smallest over largest singular value of the Jacobian below 0.01, with residuals over w and with κ and σ relative to 0.41 and 0.5. *Expected not to fire: the judge finds about 0.02* | σ near wall stays 0.5, κ alone is fitted; once |
| S5 | at the final point: a laminar or second solution, a pair above 0.1%, the second code off by more than 0.1%, a negative normal stress | no freeze |
| S6 | J/3 above 1, or any of the 14 beyond 2w | the frame can't carry channel and pipe friction with one κ and one additive constant. **No third wall constant is added** |
| S8 | α near wall at or below zero anywhere the fit goes | that point is refused; if the final point lies next to it, no fit |
| S7 | after the freeze | nothing is refitted, whatever a row or a check shows |

One fit per step. A repeat is allowed only for a fault shown without looking at J.

## 6. What counts as calibration

For this law an open channel is half a channel (no surface term), and an annulus of radius ratio 0.99 is a channel to within 1%.

| Rows (of the 115) | Number | Label |
|---|---|---|
| channel, pipe | 17 | calibration, the three below Re_τ 900 included |
| open channel | 6 | calibration: twins. Two lie within 2% of a fitted channel; the others are on the same friction curve, so **all six** are counted |
| annulus 0.99, both walls | 2 | calibration: twin |
| rough walls, **only if B_s is imported** | 13 | calibration (B_s); six of them "cannot run". As things stand the form is parked, so all 13 "cannot run" and lie outside the list |
| **calibration** | **38; 25 without B_s** | |
| outside the list | 77; 90 without B_s | 72 wall-bounded (85 without B_s) and 5 free shear, not run |

- With B_s: 38 calibration, 77 outside. Without: 25 and 90. The 13 rough rows then count as failed outside the list. The five free-shear rows are 'not run' until solved with the same frozen set; until then results are quoted for the wall rows only.
- The headline is passes outside the list, of 77 or of 90, beside the total. Two injection rows stay closed.
- All six open-channel rows stay twins, the highest Reynolds number included (ruling).
- **Register:** Every solve of a candidate counts in M, those of the fit included, by the actual number of parameter sets times flows. It is written "M = X, of which Y belong to one calibration fit on the list". The planned maximum is entered before the run. The check of section 9 and the carried interval ends count too.
  Planned maximum of step C: 3 starts × 10 steps × 3 sets × 14 flows = 1260.
- **SPEC (condition 3):** step C and F1 solve rows. They may run only under the exception the coordinator enters in SPEC section 9 for a gated calibration fit on the channel and pipe rows named here and their declared twins. No other row may be solved.

## 7. What each outcome of T-ID does to this plan

| T-ID | Pressure constants | Step C | Rotation and curvature rows (27) |
|---|---|---|---|
| **MISFIT** | none | not run | **The plan stops.** One set can't follow plain shear. No runs are dropped, the published set isn't put in its place, no quadratic term is added by this page. A judged derivation names the broken assumption |
| **FIXED** | T-ID's best set | as written | **a transfer from flows without rotation; rows seen before** |
| **OPEN, not counted** | T-ID's best set; the open constant is *not* chosen by hand | as written | the same transfer, with a warning: the two ends of the open interval, the others refitted by T-ID, are carried through step C and run on the off-row points of section 9. Their spread is printed as its uncertainty. The frozen set doesn't change |
| **OPEN, counted** | T-ROT is run, once. *One set fits:* its joint set | as written | **calibrated on rotating homogeneous shear;** counted apart |
| | *No single set fits* | not run | the coordinator's stop: class-limit report |
| | *T-ROT undecided, or fitting without fixing what was open* | as written, with T-ID's own set | The exception is not used. T-ID's own set goes on unchanged. The report says that rotating shear was tried and gave no usable answer |
| **UNDECIDED** (depends on the trend) | If either form of the trend gives MISFIT, it is treated as MISFIT. Otherwise the law is fitted on the list alone with the 1/Re_λ set, and the report says the answer depends on the assumed trend | as written, unless MISFIT | as "not counted"; both trends' sets are carried through as the spread |

Every end of every open interval is carried, however many.
In every case a chosen "best point" of an open constant is weakly set. **An open constant is not a prediction of its value.**

## 8. Fully rough walls: how the form joins

**What exists:** D90 revision 2, for version 1's length: the fluid keeps the wall's speed up to a height δ, and above it the smooth law is unchanged at the true distance from the zero plane. Judged SOUND WITH LIMITS (second half of [the report](../judge/D90r1_derivation.md)): it holds if the zero plane is also the log law's origin, which is an assumption.

**On the ω frame it needs its own derivation,** because the stresses and ω must be given at δ. The form that follows from the same definition:

- U₀⁺, R₀⁺, ω₀⁺ are the law's own smooth profiles at constant stress. δ⁺ solves U₀⁺(δ⁺) = ln(k_s⁺)/κ + B₀ − 8.5, with B₀ the law's own additive constant.
- The domain starts at y = δ, with U the wall's speed and R = R₀⁺(δ⁺)u_τ², ω = ω₀⁺(δ⁺)u_τ²/ν. The distance in the blending counts from the zero plane.
- At constant stress U_r = U₀(y) − U₀(δ) exactly, so k_s means what it is defined to mean. δ = 0 gives the smooth wall.
- No constant beside B_s. *Known before:* taking roughness wall values from the smooth solution at a distance is Aupoix's method.

**Owed before the freeze:** the derivation as an entry of its own, two codes, its own gate. **If that isn't done, version 2 goes without it** and the 13 rows are "cannot run" and count as failed. *State:* written as D91 (branch `claude/v2-rough-frame`), parked by the coordinator, not judged. So the count is 25 and 90 as things stand; adding the form later makes a new version. It never delays or changes steps A to C. In a small channel the form loses a term of order δ/h, as in D90s.3.

## 9. What would make it no better than the published model

Plainly:
1. If the set gives about the same −uv/k as LRR and SSG, plain friction will be about the same. Under rotation it can still differ strongly, since the published model uses LRR at the wall. *(Replaces "the published model with other digits", which S-ROT contradicts.)*
2. **The parts that decide flows other than plain ones are the published ones:** ω equation, blending, diffusion, no wall term in the pressure.
3. **Plain friction can't show an improvement.** The 23 channel, pipe and open-channel rows are calibration rows.
   Nor can a gain elsewhere be assigned to one cause: the pressure set, two wall constants and σ outer change together, and the published model already repairs the named broken assumption.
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

**Rule:** Below 2% on every wall: version 2 is registered and not scored. A point where either model has no accepted value is named and decides nothing. Fewer than five usable points: undecided, back to the judge. A difference is never called an improvement.
These solves are screens and count in M. My guess at the odds of "no difference", written before the S-ROT figures were on this page: 15%. With them I would say 5%.

## 10. What isn't fitted, and what is written down before scoring

**Not fitted, and not solved with this version before the scoring** (*seen before* in all cases, SPEC section 9): moving walls (Couette, Couette-Poiseuille, 22 rows), annulus (10), curvature (10), spanwise rotation (12), axial rotation (5; both rotation groups unless T-ROT is used), supersonic (7), sink flow (6).

Written into the freeze commit, with numbers from the frozen set:

| # | Prediction | How it is got | Fails if |
|---|---|---|---|
| F1 | friction at channel Re_τ 186, 547 and pipe 496 | solve; calibration flows, but not in J | outside the row's band: the wall layer doesn't carry down to low Reynolds number |
| F2 | centre-line minus bulk velocity, channel 4179 and pipe 12055 | solve | off by more than 0.2 u_τ: the outer part is wrong though friction is right |
| F3 | b₁₁, b₂₂, −uv/k in the log layer | algebra | off the simulation's by more than T-ID's error for a paper |
| F4 | window of rotation in which homogeneous shear grows; cancelled share in the rotating pipe | algebra from step A | compared with HOM12, HOM14, HOM27, reported, no verdict (T-ID's page) |
| F5 | the seven points of section 9, for both models | solve | no data: this freezes the *sign* of the difference from the published model for each flow |
| **F6, the Entry prediction** | For each family (rotating channel, rotating pipe, curved channel, moving walls), before scoring: how many rows will pass, with a range; the sign of version 2's error against the data on each wall; whether its error is smaller than version 1's | written from off-row solves; exposure to earlier scores is stated | A family is missed if the count is outside the range or the sign is wrong in more than a quarter of its rows |
| F7 | open channel equals half a channel to 0.1% | exact for this law | a coding fault |
| F8 | Q1 and Q2 at channel 1000, 2000, 5186 | solve | **declared miss.** I expect Q1 above 2.46 and Q2 at or above 0. Printed beside every score |

- No row is solved for these except the calibration rows F1 and F2 name.
- *F5 stays, but it isn't the prediction SPEC asks for:* it can hold while every repaired row fails (judge). F6 is written after the freeze and before scoring.
- **My odds, as first written:** T-ID allows step C 50%; step C passes S6 65% given that; more rows passed outside the list than the published model 35% given both; full pass 0.

## 11. Rulings on my questions

| Question | Ruling |
|---|---|
| D near the wall with its partner c2 gone | hold; a held number with a lapsed justification |
| step B | α outer held at 0.44; nothing fitted |
| σ outer from equal κ | allowed, labelled assumed |
| cut at Re_τ 900 | acceptable, with the disclosure in section 3 |
| register; six twins | section 6 |
| T-ROT undecided | section 7 |
| F5 and F6 as the prediction | no; F6 replaced |

**May claim, if run:** "The published SSG/LRR-ω equations with one pressure set for every flow, calibrated on declared simple flows and frozen." Channel, pipe, open channel, annulus 0.99 and (if used) rough walls are *calibration*. Moving walls, the other annuli, supersonic and sink flow are *not fitted, but seen before*.
Rotation and curvature are "a transfer from flows without rotation; rows seen before"; with T-ROT, "calibrated on rotating homogeneous shear".

**May not claim:** new physics, a derived law, a blind prediction or a full pass; that κ is measured, or known better than about ±0.02 to 0.03; that a gain comes from the single pressure set; that it fits decay, or meets Q1 and Q2.

## 12. Assumed, not checked

- κ by the formula is the law's asymptote. At finite Reynolds number the local slope is not κ (the shift and ln(y)/y terms of [v2_inner_length](v2_inner_length.md)), so the fitted κ may differ from a measured one. It is a constant of the law.
- κ and σ near wall can be told apart by friction only weakly (section 3).
- One pressure set near a wall means the wall's own effect on the pressure is left out, as in the published model.
- The pressure constants come from Re_λ of 10 to 85, carried to walls by an assumed trend.
- The solver runs stably with any set T-ID returns: not tried.
- Source still to open: where 0.22 comes from. The decay papers were read in part, two of them only through search summaries (the README says which).
