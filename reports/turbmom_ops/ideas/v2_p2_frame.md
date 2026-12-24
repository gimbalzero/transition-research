# P2: the non-rotating frame of version 2 (wall layer, scale equation, transport across the layer)

**Outcome, 2026-12-23: FAILED. P2 in this form is closed** by its stop rule: lines 14a, 14b and 15a missed (section 6). **Audit at 67b9579c: UPHELD WITH LIMITS** ([report](../judge/v2_p2_audit.md)). Text marked *Correction 2026-12-23* follows it; the old text is kept.

**May be claimed** (the audit's words):
- "The published elliptic-blending stress model with the published pressure pair, Cε1 1.53 and this friction fit fails 14a, 14b, 15a, 16b and F. P2 in this form is closed by its own stop rule."
- "Within this form, no choice of σ_ε, C_L and A1 that was tried passes 15a. Between Re_τ 5200 and 1000 the model's length at y⁺ 60 to 100 falls about three times as much as the simulation's." (Shown in the audit, not on this page.)
- "No fall in Couette flow relative to the model's own channel (16a), and an excess over its own log layer at Re_τ 5200 (15c)."

**May not be claimed:**
- That elliptic blending, wall blocking, ε-based stress models or gradient diffusion are closed as classes. None of them was varied.
- That the pipe-channel miss is independent of the constants, or that this form cannot meet condition 14.
- That the broken assumption has been identified.
- That the ring law is refuted. It has no valid range at Re_τ 181.
- That another pressure carrier would fail, or would succeed.
- Anything relative to standard models.

*Correction 2026-12-23, by the coordinator (found by the author of test F-ω):* the plain channel at Re_τ 1000.5, used here for the fit and for line 15a, is the same problem as the scored open-channel row at Re_b 19999.5 (0.3% apart) for any law without a surface term.
P2 is closed, so no score is touched. A later version that fits on this channel must count that open-channel row among its calibration rows.
*Second correction, same day (F-ω [audit](../judge/f_omega_audit.md)):* two more scored open-channel rows were met by P2's solves, both within 2%: Re_b 2850 (friction search for line L, both constant sets; the published set's channel at Re_τ 181 too) and Re_b 148000 (an end point of the search, both sets). They were friction searches, not fits.
*What line 15a may carry:* no published or scored model meets it either, so it does not rank P2 below them. P2's closure stands on its miss at Re_τ 1000 (9 points below the lowest channel source) and on its change of 7.8 points between the two Reynolds numbers.

Status: **judged at 08e789b: derivation SOUND WITH LIMITS (ring law, asymptotic only), gate GO WITH CONDITIONS** (`judge/v2_p2_frame.md` on the coordinator's branch). This text carries the judge's changes 1 to 11, made before
the fit; no band moved since 448b308. Job from the coordinator, 2026-12-23. Algebra: [script](../../../validation/turbmom_v2_p2_signs.py), `.log` beside it. Conditions 9, 10, 14, 15, 16 are those of
[the map](../b1d/what_a_rule_needs.md).

## 0. Answer on paper

1. **Condition 14 (pipe shorter than channel): the ring geometry gives the right sign, asymptotically** (y/R below about 0.005 and y⁺ of several hundred, so Re_τ of order 10⁵), **without a constant,** if the scale equation carries
   something that falls as 1/y in the log layer. **No size follows at Re_τ 181.** There it is a motive, not a derived result.
2. **Condition 15 (length above κy at y⁺ 60 to 100): the sign is open on paper.** Energy carried out from the production peak lengthens l, viscosity works against it, and the balance changes sign with Cε1. *Corrected:* I first claimed a form
   of the right order; that estimate used Cε1 1.44, and this frame has 1.53.
3. **Condition 16 (no fall in Couette flow): no forcing by the outer scale to first order.** Core modes of order (y/h)² remain; they are small at y⁺ 5 to 15.
4. **No new physics is claimed.** The equations are the published elliptic-blending stress model's ([equations](../b1d/rsm_equations.md)). What may be ours is result 1 and the selection rule
   in section 2. Prior art (coordinator's search, shallow): the ratio 1 − y/(2R) not found; a rival with nearly the same size exists (section 4c).

## 1. Frame

Stress transport, ε as the scale, elliptic blending at the wall, gradient diffusion with the wall-normal stress. All as in `rsm_equations.md`, section 2. **The pressure term is P1's slot.** Until P1 delivers, the
published pair stands in. It was set with rotating linear theory, which is not on the calibration list, so everything below is provisional until the slot is filled, and the fit is then made again, once.

| Part | Exact | Closure |
|---|---|---|
| Mean momentum, production, viscous diffusion | yes | |
| Ring geometry: (1/r) d(r F)/dr, F the flux | yes, once F is given | F = −(ν + C T vv) dq/dy |
| ε equation | | whole equation: standard form, one near-wall production term A1 |
| Wall blocking | limits at the wall | elliptic blending |

## 2. Signs, first order about the log layer

k = (1 + θ)/a and ε = (1 + e)/(κy), a = uv/k. Then l/(κy) − 1 = 2θ − e + (stress part). The stress model reduces to this when vv/k is constant; that is an assumption here.

| Forcing | Effect on l/(κy) | Condition |
|---|---|---|
| **Ring term in the scale equation** | **−(1/2) y/R** for z = ε or ω. No constant appears | 14: right sign |
| Ring term in the energy equation | zero at first order (k is flat in the log layer) | 14 |
| Falling stress, 1 − y/h | same in pipe and channel; shortens l (−3.0 y/h with Cε1 1.44, −3.6 with 1.53) | 14: none. Low-Re fall: right sign |
| Constant stress (Couette) | none | 16: holds |
| Energy from the peak, θ ∝ y^m, m = −(2aσ_k)^½/κ = −1.9 | +1.8 θ with Cε1 1.44, +1.0 θ with 1.53 | 15: right sign |
| Viscosity, forced part, 1/(κy) and ln y/(κy) | negative at y⁺ 60 to 100, more so with 1.53 | 15: wrong sign |
| Wall blocking (vv/k below its log value) | shortens l | 15: wrong sign |

**The selection rule.** For a scale variable z = k^j ε^n, under the log-law constraint, and only for equations with gradient diffusion of z, without gradient-squared, cross-diffusion or wall-distance terms (many published length and
viscosity equations have such terms):

    l_pipe/l_channel − 1 = −(1/(2(2n − 1))) y/R

- **n > ½ is necessary.** An equation for a length, a time or kL (n = −1) gives +1/6: the pipe *longer*, wrong sign.
- For 0 < n < ½ a free mode, y^(2n), outgrows the ring term, so there the first-order sign is not the leading behaviour. Between n = 1 and n = 2 the rule doesn't choose: that would need the size at Re_τ 181, which it doesn't give.
- *The judge's independent derivation:* with k and stress constant the ε equation is Liouville's equation, and its regular solution in a disk is l = κy(1 − y/(2R)) at every y/R.
- *Where it comes from:* ε falls outward as 1/y. In a ring that narrows towards the axis its flux is squeezed, so ε is higher and the eddies are smaller.

**What this is not.** The full model leaves the law early, through what the reduction drops: falling stress, energy, wall and core (section 4a). At Re_τ 181 there is no region where it holds. A pass on line 14 can't be credited to it. It was also found
after the 4 to 8% was known, and a rival gives nearly the same (section 4c).

**Size for condition 15.** l/(κy) − 1 with a peak k⁺ of 5 at y⁺ 15 (from memory), at y⁺ 60 / 80 / 100:

| Cε1 | started at y⁺ 5 | at y⁺ 15 |
|---|---|---|
| 1.44 (published) | +4.4 / +2.0 / +1.0% | +2.6 / +0.7 / 0.0% |
| **1.53 (this frame)** | **−6.5 / −6.0 / −5.4%** | −5.3 / −5.1 / −4.7% |

Measured: 5 to 8% above. So on paper this frame looks more likely to miss than to pass.

## 3. Constants

| Constant | Value | Label, source |
|---|---|---|
| wall term factors, wall value of ε, g3 | published | exact limits |
| g1, g1*, g3*, g4, g5 | published | **slot P1**, provisional |
| Cε2 | 1.83 | decay of isotropic turbulence, exponent 1.2 (published) |
| Cε1 | 1.53 | plain homogeneous shear: P/ε = (Cε2 − 1)/(Cε1 − 1), 1.56, the middle of 1.28 to 1.84 |
| C_μ, σ_k, C_T, C_η | 0.21, 1.0, 6.0, 80 | published, kept; origin not stated there. Only C_μ/σ_k and C_μ/σ_ε act |
| **σ_ε, C_L, A1** | **fitted; A1 is expected to be held** | below. If held, A1 = 0.065 is published and was calibrated on channel friction at Re_τ 180 to 4200. If it ever enters a scored version, all plain-channel rows count as calibration rows (coordinator) |

**Fitting set** (none a benchmark row): channel Re_τ 1000 and 5200 (Lee & Moser), pipe Re_τ 361, 550, 1000 (El Khoury et al.). **Objective:** sum of squares of the relative error of U_b⁺ at the
simulation's Re_τ, equal weights. Nothing else enters: no length, no profile. Start from the published 1.15, 0.133, 0.065. One fit, then frozen. Bounds: 0.3 to 3 times the start for σ_ε and C_L, 0 to 6 times for A1; a constant that ends on a bound is a failed fit. If the three aren't determined (smallest singular value of the scaled Jacobian below 1% of the
largest) A1 is held at 0.065 and that is reported.

## 4. Test lines

l = (−uv)^½/(dU/dy). "Seen" means that I had seen the measured number. **All of 14 to 16 are seen: they are checks, not predictions.** The published constants are run once beside, as a yardstick, not as a choice.

| Line | What | Passes if | Seen? |
|---|---|---|---|
| F | five fitted flows, friction at equal bulk Re | each within 1.5% | fitted |
| 9 | total stress in the pipe proportional to r | within 1e-6 of τ_w | **a check of the code;** it can't fail for a converged solution and doesn't count for condition 9 |
| 10 | channel at Re_τ 5200, y⁺ 200 to y/h 0.1 | κ from dU/dln y between 0.37 and 0.42; −uv/k and εκy within 10% of constant | law known |
| **14a** | Re_τ 181, mean of 1 − l_pipe/l_channel over y⁺ 5 to 40 | 3 to 9% (measured 4 to 8, one point each side) | seen |
| 14b | the same at y⁺ 5, 10, 20, 30, 40 | positive at each | seen |
| **15a** | channel 1000 and 5200, mean of l/(κy τ̂^0.639) − 1 over y⁺ 60 to 100, κ 0.401 | 4 to 8% in both (simulations 6.7, 5.8). Printed for 0.384 and 0.41 | seen |
| **15c** (added by the judge) | channel 5200, mean over y⁺ 60 to 100 of l/(y τ̂^0.639) over its mean from y⁺ 200 to y/h 0.1, less 1: the excess over the **own** log layer | positive (simulation +9.1%) | seen |
| 15b | the same flows, l over the simulation's, each of y⁺ 60, 80, 100 | within 3% | seen |
| **16a** | Couette, Re_τ 131.6 and 250, mean f over y⁺ 5 to 15 | between −0.05 and +0.05 | seen |
| **16b** | channel, Re_τ 109 and 150, mean f over y⁺ 5 to 40 | within 0.08 and 0.05 of 0.336 and 0.199 | seen |
| L | friction at equal bulk Re, not fitted: channel 109, 150; pipe 181 | 3%, 2%, 2% | seen |

f = −ln(l/l_ref) at equal y⁺, l_ref **the model's own** channel at Re_τ 5200, as the simulations are taken against theirs. 16a without 16b would be empty, so 16 passes only if both do.

- **Pass:** F, 10, 14a, 14b, 15a with 15c, 16a, 16b. A miss of any means that P2 has not passed with this set. 15b and L are reported and named as misses if they miss.
- 15a alone could be passed by a κ of 0.42 with no excess at all; that is why 15c is needed. The widths of 16b are chosen.
- **Stop** (coordinator's decision): a miss of 14a, 14b or 15a (with 15c) closes P2 in this form now. A miss of F, 10, 16a or 16b waits for the one refit after P1.
- *Correction 2026-12-23:* the stop rule fired, so the refit described next is **cancelled** for this form.
- **Two sets, no more.** This one is *provisional* and is never scored. After P1 delivers there is one refit with the same flows, objective, start, bounds and hold rule; every line is run once more with unchanged bands, and both sets are
  reported. P1's choices may not use these lines.
- **Numbers:** grids of n and 2n cells, first cell centre at y⁺ below 0.5; every quoted number moves by less than a fifth of its line's width (14b, 15b, 15c: 0.5 points, chosen); the runner marks what doesn't. Both grids have the first face at y⁺ 0.4; the judge's nested grids move ln l by 6e-4 at most. Two starts
  for each flow.
- One run. All lines are reported, the published constants beside.

**Checks of the code before the judge, on exact limits only:** the ring law of section 2 at high Re_τ (the *model's* pipe against its own channel at Re_τ 20000 and 80000, where no data are used);
the energy mode's exponent; laminar limits (done for this solver).

## 4a. Exact-limit check of the code (after the lines were pushed at 448b308; no data)

[Script](../../../validation/turbmom_v2_p2_ring.py), `.log` beside it. Model pipe against model channel, published constants. (ln l_pipe − ln l_channel)/(y/R):

| y/R | 0.0003 | 0.00125 | 0.005 | 0.02 | 0.08 |
|---|---|---|---|---|---|
| Re_τ 4 000 000 | −0.494 | −0.484 | −0.451 | −0.372 | −0.230 |
| Re_τ 1 000 000 | −0.459 | −0.482 | −0.451 | −0.372 | −0.230 |
| Re_τ 80 000 (planned) | −0.633 | −0.365 | −0.429 | −0.371 | −0.230 |
| Re_τ 20 000 (planned) | −2.38 | −0.593 | −0.336 | −0.351 | −0.229 |

- **The ring law is confirmed in the full stress model:** the slope goes to −½, and k doesn't change (below 0.002). 400 and 800 cells agree to 0.001.
- **It holds in a much narrower range than I assumed.** At the two Re_τ that were planned the slope never gets nearer to −½ than −0.36 and −0.43 on its level part; 10⁶ and 4·10⁶ were added after seeing that. At y/R 0.08 less than half of it is left, and at Re_τ 181 y/R reaches 0.22.
- **Disclosure: this output hints at line 14.** At Re_τ 20000 the difference near the wall isn't proportional to y. It is flat, about 14 to 18 over Re_τ from y⁺ 6 to 50. Carried down to Re_τ 181 in proportion that would be about 8 to 10%. The lines were
  committed and pushed before, and I change none of them. For the judge: line 14 is no longer blind to the published model's behaviour either.
- *Not done:* the energy mode's exponent. In the solution it can't be separated from the forced part, which falls almost as fast.

**The runner** is [`p2_lines.py`](../b1d/screens/p2_lines.py) (at 08e789b in `validation/`; moved, only paths changed), written after the lines and **not run** in its steps "fit" and "lines". Its mechanics were tried at flows that no line uses
(channel and pipe at Re_τ 7000, Couette at 400 and 3000; only changes were printed): balance of the discrete momentum equation below 1e-12, 100 to 200 cells change U_b⁺ by 0.1% and ln l by at most 0.004,
two starts agree to 1e-13.

## 4b. The pressure slot (paper, added after 08e789b; no line above is changed)

**What the frame needs to take P1's carrier,** the published IPRM: a stress R|n for every eddy direction n (`b1d/p1_carrier.md` on `claude/v2-p1-carrier`, sections 1 to 3 read).

| Need | How | Status |
|---|---|---|
| State | R|n at every height for every direction, in place of six stresses. In a steady layer the turning of n becomes a balance at each height | large, but defined |
| Transport across the layer | the frame's diffusion acting on R|n at fixed n, with D built from the summed stress. Summed over n it is the present term | **new assumption:** eddies keep their direction while carried |
| Ring geometry in it | base vectors turn with θ, so n and R|n turn too: the L(R)/r terms, plus a turning of n | exact once the line above is chosen; easy to drop by mistake |
| Pressure | rapid part exact per direction; no φ_h is formed | from P1 |
| **Wall** | IPRM has none. Needed: R|n = 0 at the wall, and a blending to the wall limit direction by direction that keeps R|n · n = 0 (continuity) and sums to φ_w | **no published form known to me. The hardest gap** |
| Scale | one ε equation for both | see the mismatch below |

*What survives the change:* the ring law (it needs only diffusion of ε and a flat k), no outer forcing in Couette flow, and the sign of the energy part of condition 15. *What doesn't:* every size, the log-layer values of vv/k and uv/k,
and so all three fitted constants. Condition 10 (pressure-strain −4/3, +2/3, +2/3 of ε) has to come out of the carrier. It must be tested with the wall away, in the log layer, before any wall form is built.

**A mismatch to settle before joining.** P1 sets its ε equation with P/ε = 1.661 (mean over papers), which is Cε1 = 1.50. I took 1.56, the middle of the range: 1.53. Mine is the weaker choice. My lines stay as they are with the judge;
the joined model takes P1's number.

**If P1 stops and the published pair stays:**
1. **Calibration.** Its constants were set with rotating linear theory, which the calibration list doesn't have. Either that is accepted openly, as constants of a published model, or the pair has to be refitted on plain shear. For that class
   the refit has been tried: with the exact symmetries it failed (route A), without them it isn't determined by the list.
2. **Name.** Version 2 is then the published elliptic-blending model with Cε1 and three constants refitted. It has to be called that.
3. **Purpose.** The direction page wants the rotation and curvature rows. This frame adds nothing to them: its misses at mild points are on record and none of them comes from the parts P2 changes. Lines 14 to 16 would
   still say something about the wall layer, but that alone is no reason for a version.
4. **What doesn't break:** the lines here are run with that pair, so they need no repeat.

## 4c. A rival for condition 14 (paper, added after 08e789b; no line above is changed)

**Luchini 2017** (arXiv:1612.07361, through the coordinator and the prior-art report, which had it from a summary; the paper itself not read by me): u⁺ = ln(y⁺)/κ + A₁ g y⁺/Re_τ + B with κ 0.392, A₁ = 1 and g = 2 in a pipe, 1 in a channel, 0 in Couette flow. It
names the pressure gradient and no scale equation. Algebra: [script](../../../validation/turbmom_v2_p2_rival.py), `.log` beside it.

- **The rearrangement holds:** l_pipe/l_channel − 1 = −κ y/R = −0.39 y/R to first order. Over y⁺ 5 to 40 at Re_τ 181 it gives −4.4%, the ring law −6.2%, measured −4 to −8%. (The ring law isn't valid there; see section 4a.)
- **So condition 14 can't tell the two apart,** and "explains" is not earned by either. They are close even in the full model, whose slope at y/R 0.02 is −0.37 (section 4a).
- **They have the same form.** At any wall of an axisymmetric parallel flow, exactly, p = σ + c: the pressure gradient over τ_w is the slope of the falling stress plus the curvature (1/r at a wall where the ring narrows outwards from
  it, −1/r at an inner wall). Both theories are then linear in σ and c:

  | −(l/(κy) − 1)/y | slope σ | curvature c |
  |---|---|---|
  | Luchini | 0.89 | 0.39 |
  | this frame | K, from its constants (3.6 with this frame's Cε1, forced part only) | **½, no constant** |

  So this isn't "pressure against geometry". What differs is the two numbers. His rule is that beyond the ½ from the stress itself both coefficients are equal; here they need not be.

**What would separate them**

| Flow | Luchini | This frame | Separates? |
|---|---|---|---|
| Plane Couette | no change | no change | **no,** not to first order |
| Channel at equal Re_τ | 0.89 | K | only through K, which the core also changes |
| Pipe less channel, y/R below about 0.01 | −0.39 | −0.43 to −0.49 | in principle. It needs Re_τ above about 10⁴ and l within 0.1% |
| **Sliding Couette flow between cylinders** (p = 0, stress falls as 1/r) | the plain log law | the mean shear changes by (K − 1) σ y | **yes, unless K is near 1** |
| Annulus walls | p = σ + c with other shares at each wall | the same two shares, other numbers | yes in principle. The annuli on the list are rows, so not here |

I had withdrawn the sliding-cylinder flow as a test of slope against geometry. For these two theories it is a good one.

**Is there a simulation of it? No usable open set found** (2026-12-23, six web searches; papers checked for set-up only by reading agents told to return no result; no data opened).

| Source | Set-up | Access | Usable? |
|---|---|---|---|
| Kunii, Ishida, Duguet & Tsukahara 2019, JFM 879, 579 ([arXiv:1904.09160](https://arxiv.org/abs/1904.09160)) | radius ratio 0.1, 0.5, 0.8; wall speed × gap/ν 1050 to 3000. Fully turbulent only at 3000 | plots only, no table, no data link; arXiv licence for reading | **no:** half-gap Re_τ is about 50 there (my estimate from plane Couette flow, from memory), so there is no log layer |
| Takeda, Duguet & Tsukahara 2020, Entropy 22, 988 | radius ratio 0.1 to 0.3, at the edge of turbulence | CC BY; no mean velocity, no friction | no |
| Ricco 2026, JFM 1042, R2 ([arXiv:2607.22171](https://arxiv.org/abs/2607.22171)) | uses Kunii's data, given to him by the authors | CC BY; stress and an integrand, no mean velocity | no |
| Shands, Alfredsson & Lindgren 1980, Phys. Fluids 23, 2144 | experiment, radius ratio below 0.03, laminar to fully turbulent | not open; not read. Said to give mainly friction | wanted; may help, see below |
| Komminaho 2000, thesis, KTH | searched for the terms: a cylindrical code, no sliding wall found | open | no |

- **So no separating line is written:** there is nothing it could be read on.
- *What a set would need.* At the inner wall Luchini gives κ y S = 1 and the frame 1 + (K − 1) y/r_i, first order. With y⁺ from 40 and y/r_i below about 0.1 that takes r_i⁺ of 400 or more, and a half gap of several times that, so a half-gap Re_τ of about 1000. If K is near 3 the
  difference is 10% of the shear at y/r_i 0.05, easy to see; if K comes out near 1 there is nothing to see. K has to be read from the fitted model at high Re_τ before any such line is written.
- Kunii's group shares data on request. Asking is contact outside, which only the owner can allow, and at their Re_τ it wouldn't help.
- A boundary layer without pressure gradient along a cylinder has the same slope and curvature at the wall. Published ones exist (Jordan; Kumar & Mahesh; Woods & Bull). They grow along the stream, so they are not 1-D, and were not checked further.

**For the lines:** they stay. A pass of 14a and 14b would show that the frame gives the right size, not that its reason is the right one.

## 5. Limits and exposures

- The reduction to k and ε assumes a constant vv/k and no change of the blending: it isn't the stress model itself.
- Reading the route A page for this job, I saw misses of the published model at mild off-row points: stable rotating wall −31%, pipe at N = 1 −59%, Couette −5%, convex wall. None concerns a line above, except
  that the Couette friction miss is known. No score, run or diagnosis file was opened.
- **Not covered:** rotation, rolls, rough walls, free surface, density. Injection and suction: closed, not discussed.
- Screens before the fit: 16 entries (3 formulas against the known number, 8 flows in section 4a, 4 in the runner's trial, 1 for Luchini). The fit and the one run: 2 sets on 11 flows, 22. All are in [the register](../b1d/versions.md).

## 6. Outcome of the one run

[Fit](../b1d/screens/p2_fit_output.txt), [constants](../b1d/screens/p2_constants.json) committed at 5fb7b609, then [the lines](../b1d/screens/p2_lines_output.txt), run once. All numbers settled between 200 and 400 cells, and a tenfold start gives the same solution.

**Fit.** A1 wasn't determined (the smallest singular value was printed as 0, against a largest of 54; probably A1 had gone to its lower bound of zero, which the runner doesn't print, so not confirmed; *correction 2026-12-23: the audit confirms it. The free fit ended on that bound, and the exact 0 is an artefact of the relative difference step. With an absolute step the smallest value is 0.35% of the largest, still below the 1% rule*), so by the rule it was held at 0.065. σ_ε = 1.625, C_L = 0.0977. A first start of the
fit had stopped at a stalled iteration before giving a number; the fallback solver was committed at 9ab6439a.
*Correction 2026-12-23:* that commit also cut the Newton iteration limit from 500 to 150, which I hadn't said. The audit finds that Newton alone converges on every channel and pipe flow of the lines at 200 cells. That the lines were run only once rests on my
word; the repository can't show it. No standard model was run on these lines, so nothing here says how one would do.

| Line | Limit | Fitted set | | Published set | |
|---|---|---|---|---|---|
| F, five fitted flows | 1.5% | worst +1.8% (pipe 1000) | **missed** | worst +2.2% | missed |
| 10, log layer | κ 0.37 to 0.42 | 0.374 | held | 0.373 | held |
| **14a,** pipe shorter than channel, mean | 3 to 9% | **2.7%** | **missed** | 3.1% | held |
| **14b,** at y⁺ 5, 10, 20, 30, 40 | positive | 5.2, 4.8, 3.2, 1.5, **−0.2** | **missed** | 5.5, 5.4, 3.6, 1.7, −0.1 | missed |
| **15a,** length above κy, Re_τ 1000 / 5200 | 4 to 8% | **−6.4 / +1.3%** | **missed** | −5.4 / −0.6% | missed |
| 15c, excess over the own log layer, 5200 | positive | +8.9% (simulation 9.1) | held | +7.0% | held |
| 16a, Couette 132 / 250 | ±0.05 | −0.005 / −0.008 | held | −0.009 / −0.007 | held |
| 16b, fall in the channel, 109 / 150 | 0.336 ± 0.08 / 0.199 ± 0.05 | **0.461 / 0.351** | **missed** | 0.419 / 0.319 | missed |
| 15b, length against simulation, y⁺ 60 to 100 | 3% | −11 to −14% (1000), −2 to −6% (5200) | missed | −9 to −14%, −3 to −9% | missed |
| L, friction, channel 109 / 150, pipe 181 | 3 / 2 / 2% | −2.0 / **−4.7** / +0.8% | missed | +0.8 / −2.3 / +2.4% | missed |

Line 9 is a code check and passed.

**What holds:** no fall in Couette flow, and an excess over the model's own log layer of the right size at Re_τ 5200. The second doesn't count alone: it was added so that 15a couldn't pass without it, not the other way round.

*Correction 2026-12-23, replacing the reading below.* **The broken assumption is not identified.** What the audit supports is a description: between Re_τ 5200 and 1000 the model's length at y⁺ 60 to 100 falls about three times as much as the
simulation's, and in its own Couette flow it doesn't. Only a flow whose stress slope changes without the stress vanishing at the centre could tell the slope from the centre. It is also **not shown to be the wall layer's failure:** where 15a is read the blending
weight is 0.95 to 0.99, so wall blocking is almost off, and which of the other terms is responsible was not tested.

**What broke (my reading after the run, not tested).** ~~One thing fits three of the misses:~~ (*correction: two, 16b and 15a*) **the length answers a falling stress too strongly.**
- 16b: at low Re_τ the channel's length falls 0.46 where the simulation has 0.34, and 0.35 against 0.20.
- 15a: from Re_τ 5200 to 1000 the model's length at y⁺ 60 to 100 drops by 8 points; the simulation's rises by 1.
- ~~In Couette flow, where the stress doesn't fall, the model is right.~~ *Correction 2026-12-23:* too strong. 16a compares the model with its own channel at y⁺ 5 to 15; no absolute length was scored in Couette flow.
- The paper had the same sign: the forced part was −3.6 y/h (section 2). (*Correction: in sign only. It would give about −23 points between the two Re_τ; the model gives about −12.*)
- ~~*The assumption behind it:* energy and dissipation, tied by local balance and gradient diffusion, follow the falling stress at once.~~ *Correction 2026-12-23:* **withdrawn, contradicted by committed simulation data.** Change from Re_τ 5200 to 1000 over
  y⁺ 60 to 100, in 100 Δln (the judge's numbers, not rerun):

  | | stress | energy k | dissipation ε | P/ε | shear |
  |---|---|---|---|---|---|
  | model, fitted | −7.3 | −7.9 | −1.0 | +2.3 | +8.7 |
  | simulation | −6.9 | −28.8 | −5.7 | −1.1 | +0.1 |

  It is the simulation's dissipation that nearly follows the stress. The model's hardly moves, and its energy moves too little.

The pipe-channel miss is another matter. The difference is there near the wall, about 5%, and fades to nothing at y⁺ 40, where simulations keep 4 to 8%. ~~The published constants do the same, so it isn't the fit.~~
*Correction 2026-12-23:* **withdrawn for 14a and 14b; they do depend on the constants.** The published set holds 14a (3.1%) and misses only 14b. By the judge's scan, with A1 held at 0.10 in place of 0.065 and the other two refitted, both lines pass (3.3%, and +0.7% at
y⁺ 40) at nearly the same quality of fit; line 10 then misses narrowly (κ 0.368). The difference still fades too much: at best 2.4% at y⁺ 40. **For 15a the statement stands:** no set of the three constants that the judge tried passes it.

**Not claimed:** that other pressure terms or constants would fail too. The published pressure pair stood in, and the frame was tried with one scale equation and one kind of diffusion. By the stop rule there is no second fit of this form and no added term.
