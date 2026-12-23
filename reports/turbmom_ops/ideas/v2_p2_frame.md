# P2: the non-rotating frame of version 2 (wall layer, scale equation, transport across the layer)

Status: **paper and test lines, committed at 448b308 before any solve or comparison; sections 4a to 4c added after. With the judge at 08e789b.** Job from the coordinator, 2026-12-23. Algebra:
[script](../../../validation/turbmom_v2_p2_signs.py), `.log` beside it. Conditions 9, 10, 14, 15, 16 are those of [the map](../b1d/what_a_rule_needs.md).

## 0. Answer on paper

1. **Condition 14 (pipe shorter than channel) has a form.** The ring geometry in the diffusion of the scale variable gives it, with the right sign and size and **without a constant**, if the scale
   equation carries something that falls as 1/y in the log layer: ε or ω.
2. **Condition 15 (length above κy at y⁺ 60 to 100) has a form.** Energy carried out from the production peak lengthens l, about 1.8 times the relative energy excess. Viscosity works against
   it. The sum is of the right order on paper; its sign needs a solve.
3. **Condition 16 (no fall in Couette flow) holds to first order by itself:** with constant stress and no ring term there is no forcing by the outer scale.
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
| Falling stress, 1 − y/h | same in pipe and channel; shortens l (−3.0 y/h with standard numbers) | 14: none. Low-Re fall: right sign |
| Constant stress (Couette) | none | 16: holds |
| Energy from the peak, θ ∝ y^m, m = −(2aσ_k)^½/κ = −1.9 | +1.8 θ | 15: right sign |
| Viscosity, forced part, 1/(κy) and ln y/(κy) | negative at y⁺ 60 to 100 for the numbers tried | 15: wrong sign |
| Wall blocking (vv/k below its log value) | shortens l | 15: wrong sign |

**The selection rule.** For a scale variable z = k^j ε^n with gradient diffusion of z itself, under the log-law constraint:

    l_pipe/l_channel − 1 = −(1/(2(2n − 1))) y/R

- **n > ½ is necessary.** An equation for a length, a time or kL (n = −1) gives +1/6: the pipe *longer*, wrong sign.
- For n = 1, averaged over y⁺ 5 to 40 at Re_τ 181, it gives −6.2%. Measured: −4 to −8%. n = 2 gives −2.1%, too small. So ε and ω are in range.
- *Where it comes from:* ε falls outward as 1/y. In a ring that narrows towards the axis its flux is squeezed, so ε is higher and the eddies are smaller.

**What this is not.**
- It holds in the log layer, y⁺ above about 30 and y/R small. Used from y⁺ 5 it is an extrapolation. It grows with height; the measured difference doesn't visibly do so from y⁺ 5 to 40.
- A growing mode fixed by the core (y^1.9 to y^2) adds a second-order part, 0.05 times an unknown factor at y⁺ 40, Re_τ 181. The number above can move by its own size there. Only a solve settles it.
- **It was found after the 4 to 8% was known.** The 6.2% is neither a prediction nor an explanation (*corrected*, section 4c): a rival gives nearly the same.

**Size for condition 15.** With a peak k⁺ of about 5 at y⁺ 15 (from memory) and standard constants: +2.6 to +4.4% at y⁺ 60, 0 to +1% at 100. Measured: 5 to 8%. *So on paper the form may fall short.* My earlier estimate for
"route 2" gave ½ θ, because it held the eddy size at κy; here ε is free and the effect is nearly four times larger.

## 3. Constants

| Constant | Value | Label, source |
|---|---|---|
| wall term factors, wall value of ε, g3 | published | exact limits |
| g1, g1*, g3*, g4, g5 | published | **slot P1**, provisional |
| Cε2 | 1.83 | decay of isotropic turbulence, exponent 1.2 (published) |
| Cε1 | 1.53 | plain homogeneous shear: P/ε = (Cε2 − 1)/(Cε1 − 1), 1.56, the middle of 1.28 to 1.84 |
| C_μ, σ_k, C_T, C_η | 0.21, 1.0, 6.0, 80 | published, kept; origin not stated there. Only C_μ/σ_k and C_μ/σ_ε act |
| **σ_ε, C_L, A1** | **fitted, 3 numbers** | below |

**Fitting set** (none a benchmark row): channel Re_τ 1000 and 5200 (Lee & Moser), pipe Re_τ 361, 550, 1000 (El Khoury et al.). **Objective:** sum of squares of the relative error of U_b⁺ at the
simulation's Re_τ, equal weights. Nothing else enters: no length, no profile. Start from the published 1.15, 0.133, 0.065. One fit, then frozen. If the three aren't determined (smallest singular value of the scaled Jacobian below 1% of the
largest) A1 is held at 0.065 and that is reported.

## 4. Test lines

l = (−uv)^½/(dU/dy). "Seen" means that I had seen the measured number. **All of 14 to 16 are seen: they are checks, not predictions.** The published constants are run once beside, as a yardstick, not as a choice.

| Line | What | Passes if | Seen? |
|---|---|---|---|
| F | five fitted flows, friction at equal bulk Re | each within 1.5% | fitted |
| 9 | total stress in the pipe proportional to r | within 1e-6 of τ_w (balance of the code) | exact |
| 10 | channel at Re_τ 5200, y⁺ 200 to y/h 0.1 | κ from dU/dln y between 0.37 and 0.42; −uv/k and εκy within 10% of constant | law known |
| **14a** | Re_τ 181, mean of 1 − l_pipe/l_channel over y⁺ 5 to 40 | 3 to 9% (measured 4 to 8, one point each side) | seen |
| 14b | the same at y⁺ 5, 10, 20, 30, 40 | positive at each | seen |
| **15a** | channel 1000 and 5200, mean of l/(κy τ̂^0.639) − 1 over y⁺ 60 to 100, κ 0.401 | 4 to 8% in both (simulations 6.7, 5.8). Printed for 0.384 and 0.41 | seen |
| 15b | the same flows, l over the simulation's, each of y⁺ 60, 80, 100 | within 3% | seen |
| **16a** | Couette, Re_τ 131.6 and 250, mean f over y⁺ 5 to 15 | between −0.05 and +0.05 | seen |
| **16b** | channel, Re_τ 109 and 150, mean f over y⁺ 5 to 40 | within 0.08 and 0.05 of 0.336 and 0.199 | seen |
| L | friction at equal bulk Re, not fitted: channel 109, 150; pipe 181 | 3%, 2%, 2% | seen |

f = −ln(l/l_ref) at equal y⁺, l_ref **the model's own** channel at Re_τ 5200, as the simulations are taken against theirs. 16a without 16b would be empty, so 16 passes only if both do.

- **Pass:** F, 9, 10, 14a, 14b, 15a, 16a, 16b. 15b and L are reported and named as misses if they miss.
- **Stop:** if 14a, 14b or 15a misses with the fitted set, this form doesn't give that condition: I say so and name the assumption. No second fit, no added term.
- **Numbers:** grids of n and 2n cells, first cell centre at y⁺ below 0.5; every quoted number moves by less than a fifth of its line's width. Two starts for each flow.
- One run. All lines are reported, the published constants beside.

**Checks of the code before the judge, on exact limits only:** the ring law of section 2 at high Re_τ (the *model's* pipe against its own channel at Re_τ 20000 and 80000, where no data are used);
the energy mode's exponent; laminar limits (done for this solver).

## 4a. Exact-limit check of the code (after the lines were pushed at 448b308; no data)

[Script](../../../validation/turbmom_v2_p2_ring.py), `.log` beside it. Model pipe against model channel, published constants. (ln l_pipe − ln l_channel)/(y/R):

| y/R | 0.0003 | 0.00125 | 0.005 | 0.02 | 0.08 |
|---|---|---|---|---|---|
| Re_τ 4 000 000 | −0.494 | −0.484 | −0.451 | −0.372 | −0.230 |
| Re_τ 1 000 000 | −0.459 | −0.482 | −0.451 | −0.372 | −0.230 |

- **The ring law is confirmed in the full stress model:** the slope goes to −½, and k doesn't change (below 0.002). 400 and 800 cells agree to 0.001.
- **It holds in a narrower range than I assumed.** Second-order parts are large: at y/R 0.08 less than half of it is left. So the 6.2% of section 2 is not a valid estimate at Re_τ 181, where y/R reaches 0.22.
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

- **The rearrangement holds:** l_pipe/l_channel − 1 = −κ y/R = −0.39 y/R to first order. Over y⁺ 5 to 40 at Re_τ 181 it gives −4.4%, the ring law −6.2%, measured −4 to −8%.
- **So condition 14 can't tell the two apart,** and "explains" is not earned by either. They are close even in the full model, whose slope at y/R 0.02 is −0.37 (section 4a).
- **They have the same form.** At any wall of an axisymmetric parallel flow, exactly, p = σ + c: the pressure gradient over τ_w is the slope of the falling stress plus the curvature (1/r at a wall where the ring narrows outwards from
  it, −1/r at an inner wall). Both theories are then linear in σ and c:

  | −(l/(κy) − 1)/y | slope σ | curvature c |
  |---|---|---|
  | Luchini | 0.89 | 0.39 |
  | this frame | K, from its constants (3.0 with standard numbers, forced part only) | **½, no constant** |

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
- *What a set would need.* At the inner wall Luchini gives κ y S = 1 and the frame 1 + (K − 1) y/r_i, first order. With y⁺ from 40 and y/r_i below about 0.1 that takes r_i⁺ of 400 or more, and a half gap of several times that, so a half-gap Re_τ of about 1000. If K stays near 3 the
  difference is 10% of the shear at y/r_i 0.05, easy to see; if K comes out near 1 there is nothing to see. K has to be read from the fitted model at high Re_τ before any such line is written.
- Kunii's group shares data on request. Asking is contact outside, which only the owner can allow, and at their Re_τ it wouldn't help.
- A boundary layer without pressure gradient along a cylinder has the same slope and curvature at the wall. Published ones exist (Jordan; Kumar & Mahesh; Woods & Bull). They grow along the stream, so they are not 1-D, and were not checked further.

**For the lines:** they stay. A pass of 14a and 14b would show that the frame gives the right size, not that its reason is the right one.

## 5. Limits and exposures

- The reduction to k and ε assumes a constant vv/k and no change of the blending: it isn't the stress model itself.
- Reading the route A page for this job, I saw misses of the published model at mild off-row points: stable rotating wall −31%, pipe at N = 1 −59%, Couette −5%, convex wall. None concerns a line above, except
  that the Couette friction miss is known. No score, run or diagnosis file was opened.
- **Not covered:** rotation, rolls, rough walls, free surface, density. Injection and suction: closed, not discussed.
- Screens so far: no solve on a condition's case; the check of section 4a solves pipe and channel at three Re_τ without data (6 entries), the runner's trial 4 more. Section 2 compares two formulas (n = 1, n = 2) and the n = −1 class with a known number: 3 entries.
