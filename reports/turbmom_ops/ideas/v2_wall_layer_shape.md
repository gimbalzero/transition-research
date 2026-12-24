# The mixing length in a constant-stress wall layer (version 2, paper only)

Status: **the derivation does not stand: no shape is derived; the one reading that could have settled the cause is undecided (section 8).** What stands is a necessary condition that rules out every damping function.
Not judged. No solve, no new comparison with data. Algebra: [script](../../../validation/turbmom_v2_wall_layer_shape.py), `.log` beside it.
κ = 0.401, A = 25.2 as in version 1; wall units; S = dU⁺/dy⁺.

## 0. Result

1. The question was which assumption makes van Driest's factor approach 1 too slowly. **The slow approach is only part of the error.** The simulated
   length passes κy: it is 5 to 7% above it at y⁺ 60 to 80. A damping, a factor that only takes away, can't give that.
2. So C4 breaks at its root: the assumption that the eddies are those of the log layer, only weakened by viscosity.
3. Three routes were worked out. One is ruled out, one gives the right kind of behaviour but on paper too little of it, and one gives no shape.
4. No factor for low Re_τ follows. The transport route has the right structure for two of the three facts; no size was derived.

## 1. Exact, for constant stress

| # | Statement | From |
|---|---|---|
| X1 | S − uv = 1, so l² = (1 − S)/S² | momentum, definition of l |
| X2 | Production S(1 − S) is largest at S = ½, and l = √2 there, for any turbulence model | X1 |
| X3 | l > κy exactly where κ y S < (1 − S)^½ | X1 |
| X4 | A pure log law, S = 1/(κy), has l/(κy) = 1 − 1/(2κy) < 1 at every y | X1 |
| X5 | l rises at least as fast as y^1.5 at the wall, because −uv rises at least as fast as y³ | continuity |
| X6 | k ∝ y² and ε = d²k/dy² at the wall, in wall units | no slip, energy balance |

By X3 and X4 a length above κy needs a mean shear **below** the log law's. So an l above κy means the velocity profile there is flatter than its own log
law, not that the damping has ended.

## 2. What the layer needs (from ratios already read; not a new comparison)

Version 1's factor divided by its known error at channel Re_τ 5200, that is l_sim/(κ y τ̂^p):

| y⁺ | 30 | 40 | 60 | 80 | 100 | 150 |
|---|---|---|---|---|---|---|
| van Driest | 0.70 | 0.80 | 0.91 | 0.96 | 0.98 | 1.00 |
| pure log law | 0.96 | 0.97 | 0.98 | 0.98 | 0.99 | 0.99 |
| **needed** | 0.75 | 0.91 | **1.06** | **1.07** | **1.04** | 1.01 |

- At y⁺ 60, about 9 points of the 15 come from the slow approach and 6 from passing κy.
- The judge finds the same independently: 1.05, 1.06, 1.05 at y⁺ 60, 80, 100 (channel 5200) and 1.06, 1.07, 1.05 (channel 1000).
- It depends on κ: the local value is 0.42 to 0.43 at y⁺ 60 to 200 and 0.39 from 300 (judge). With 0.384 the excess is larger, about 11%. It vanishes only for κ near 0.43, which then misses the layer above y⁺ 150.

**N1, necessary condition.** With κ at or below 0.401, a shape with D ≤ 1 everywhere is wrong between y⁺ 60 and 100. This covers van Driest, any power or
other argument in the exponential, and the two forms already lost.

## 3. Routes

Let q² be the stress scale of the energy (q² = a₁k), L = κy the eddy size, ν_t = qL.

### Route 1. Local balance with viscous loss: ruled out

- *Closure:* production = q³/L + c q²/L², the usual sum of the inertial and the viscous loss. Constants: κ, c (in place of A).
- *Follows:* l/L = (1 + c/R)^(−1/4), R = qL. Near the wall −uv ∝ y⁴.
- *Killed by N1.* It is below 1 everywhere, and it approaches 1 as 1/y, slower than van Driest.

### Route 2. The same balance with transport of energy

- *What is exact:* with viscous loss neglected, l = L (ε/P)^¼. So energy carried in from below (ε > P) makes l longer than L. **This is the one mechanism found that can
  pass κy without changing the eddy size.** The energy is made at y⁺ 12 or so (X2) and carried both ways.
- *Closure:* gradient transport of k with ν + ν_t/σ. The wall limit X6 fixes c = 2κ²/a₁ = 1.07: exact once L = κy is taken in the viscous loss.
- *Constants:* κ; a₁ = −uv/k, about 0.3, a measured quantity known from flows that are not rows (homogeneous shear); σ = 1, chosen.
- *Far from the peak* (first order):

      l/(κy) = 1 − 1.37/y + (C/2) y^(−1.93),   exponent −(2 a₁ σ)^½/κ

  The first part is the viscous loss. The second is energy from the peak; its size C is set in the buffer layer.
- *Not derived: the near-wall power.* q ∝ y and L = κy give ν_t ∝ y² and −uv ∝ y²: **this breaks X5** (l ∝ y, where y^1.5 is the least allowed). The wall also
  blocks the motion normal to it, which this balance leaves out. Putting that in needs a second function or constant. So C is not known.
- *Paper estimate:* 1.06 at y⁺ 60 needs k⁺ of about 10 at y⁺ 15. From memory simulations have about 5. **It then gives about 1.0 and not 1.06.** I expect this route to
  give the fast approach, and not the excess.
- *Known before:* it is a one-equation model (Prandtl 1945; Wolfshtein 1969), so no new principle. Its size here is a real danger elsewhere: written for q² the
  diffusivity is ν_t/(a₁σ), about 3.3 ν_t. Result 50 found that diffusion of the same kind, at 0.1 to 1 ν_t, spreads jets too fast and makes the wake
  and mixing layers worse. It would need a reason to be harmless there.

### Route 3. The smallest eddies are missing: no shape

- *Closure:* the stress is a sum over wall-attached eddies of height h ≥ h₁ (Townsend). Below h₁ there are none.
- *Follows:* −uv = H(y/h₁), rising to 1. By X1, S = 1 − H. The log law then needs 1 − H = 1/(κy) far out: a viscous-size remainder that a sum
  over inviscid eddies does not fix. **So the shape is not determined.** It needs an assumed function for the shear per eddy.
- *What it does predict:* a length above κy **without** imported energy (ε ≈ P), because the eddies at y⁺ 60 are larger than κy suggests.

## 4. The line, before any comparison

One reading decides between routes 2 and 3: the energy budgets of channel Re_τ 5200 and 1000 (Lee & Moser, committed, not rows). Let
X = mean over y⁺ 60 to 100 of l/(κ y τ̂^p) − 1, and E = the same mean of (ε/P)^¼ − 1.

| Outcome | Means |
|---|---|
| E ≥ X/2 at both | transport makes the excess; route 2 lives |
| E ≤ X/4 at both | transport does not; route 2 is dead as its cause, and the eddy size itself is above κy (route 3's sign) |
| otherwise | undecided, nothing claimed |
| X < 0.02 at either | N1 falls, and with it section 2 |

Other kills: route 2 if a solved layer, constants as above, stays below 1.03 at y⁺ 60 to 80; or if k⁺ at its peak is more than 25% off. Any shape if
its additive constant moves by more than 0.3 when A or its equivalent is set by one flow and used in the other three.

**Already seen or known:** the length ratios of section 2. From memory: ε/P is near 1 in the log layer, and k⁺ peaks near 5. I have not read the
budgets for this page, but other pages of this project have used them.

## 5. When both errors go (first order)

Version 1's error in U_b is −0.92% from below y⁺ 30 and +1.55% from y⁺ 30 to 100, at Re_τ 5200. Removing both shifts U⁺ by −0.15. The shift is the same in every
flow with nearly constant stress near the wall, because it belongs to the wall layer.

| Flow | Friction, both removed, κ and A not refitted |
|---|---|
| channel and pipe, Re_τ 1000 to 5200 | about +1.1 to +1.3% |
| plane Couette | about +1.1% |
| boundary layer | about +1.0% |

- This is the size of the benchmark's tighter limits, so κ and the shape's own constant would have to be fitted again, on the calibration list.
- **At low Re_τ the right shape alone makes things worse or no better:** the low-Re error below y⁺ 30 is not a shape error at constant stress. Removing the part
  above y⁺ 30 takes away what partly cancels it.
- Velocities U_b⁺ 20 and 24.1, and 25 and 27 for the other two flows, are typical values, not rows.

## 6. The low-Re facts, kept apart

They were seen first, so they are requirements. Worded after the judge ([page](buffer_layer_uniform_fall.md)).

| Fact | Route 1 | Route 2 |
|---|---|---|
| Up to Re_τ about 180: nearly the same fall from y⁺ 5 to 40 | no: it is local | right kind: below the peak the energy is imported, so one amplitude sets the layer. **Size not derived** |
| Equal stress near Re_τ 181, yet a length about 4 to 8% shorter in a pipe than in a channel | no: same local stress, same length | possible, not shown: transport is the only term that sees the converging wall, (1/r) d/dr(r …) |
| None in the boundary layer (Re_τ 252 and above) | yes | yes: the stress hardly falls near the wall |
| A fall by geometry alone does not count (thin cylinder; untested reading) | no | not shown |

The second fact is the sharpest, with its limits: near Re_τ 181 only, about 4 to 8% in length. A rule that has one solution and uses neither the radius, nor the pressure gradient as an input, nor
transport across the layer gives both flows the same length ([conditions and data](buffer_layer_uniform_fall.md)). An exact rule therefore needs one of these three, or
more than one solution, or an input the argument doesn't cover (bulk or centre velocity, a Laplacian of U). A rule without them could still miss each flow by only 2 to 4%. The pressure gradient is an input a rule may use, although it enters no equation for the
fluctuations. Version 1's (r/r_w)^q contains the radius, with q fitted.

## 7. Assumed, not checked

- Total stress taken as constant; at Re_τ 5200 it is 2% down at y⁺ 100.
- a₁ from memory; k contains motion that carries no stress, which grows with Re_τ, so a₁ is not a constant in the buffer layer.
- Prior art (coordinator's search, N1): the excess is the known buffer-layer overshoot. Monkewitz et al. 2007 and Chauhan et al. 2009 add a fitted bump to the
  profile; Bi 2026 (arXiv:2612.06983) finds the minimum of y dU/dy at y⁺ about 70, whatever the Re_τ. No derivation of its shape was found.
- The boundary layer and pipe were not used for section 2; the ratios there are close (0.82 to 0.86 at y⁺ 60, Re_τ 361 to 5200).

## 8. Reading S-SHAPE-1: undecided (judged UPHELD)

[Script](../b1d/screens/wall_layer_energy.py), committed at 3208e99 before the budgets were opened; [output](../b1d/screens/wall_layer_energy_output.txt). Means over
y⁺ 60 to 100; Re_τ 1000 / 5200:

| κ | Excess X | From energy balance E | E over X | Outcome |
|---|---|---|---|---|
| 0.401 | 6.7 / 5.8% | 2.5 / 2.2% | 0.38 / 0.38 | undecided |
| 0.384 | 11.4 / 10.5% | the same | 0.22 / 0.21 | dead |
| 0.41 | 4.3 / 3.5% | the same | 0.58 / 0.64 | lives |

**The outcome is undecided, by the main line and because it changes with κ.** Nothing is claimed for or against transport as the main cause.

- *Dissipation:* the pseudo-dissipation (its partner, viscous transport, is d²k/dy² within 4%). With the true dissipation E is 2.4 / 2.1%: same outcome. P is −uv dU/dy from
  the same tables, within 0.1% of the budget's.
- *Residual:* −0.09% and +0.03% of P, far too small to matter. The first run printed 220% because my script had the sign of the dissipation wrong. Corrected;
  the outcome was undecided before and after.
- *Description only:* dissipation exceeds production by 12 to 13% at y⁺ 60. The energy comes by turbulent transport (+9.9 / +7.4% of P), then pressure
  transport (−0.3 / +1.2%) and viscous diffusion (+0.7 / +0.6%).
- *Seen after the run, no line:* ε/P passes 1 near y⁺ 150, where the excess also ends.
- My memory in section 4 that ε/P is "near 1" was wrong by more than 10% here, and the estimate of route 2 in section 3 (about 1.00) was too low
  for the energy part, which is 1.03.

**Could transport also explain the shorter length in a pipe?** A paper argument, not checked by the judge: energy leaves the production peak in both directions.
Towards the wall the area grows, so it is diluted: a shorter length below y⁺ 12, the right sign. Towards the axis the area shrinks, so it is
concentrated: a **longer** length above, the wrong sign, since the pipe's is shorter up to y⁺ 40 at least. So on this argument transport alone
is not one cause for both facts. A change of the peak's own strength could overrule it; that needs a solve.

## 9. Where this ends

- No shape, no factor, no candidate. Count: route 2 on two flows, 2 entries.
- The reading was to be made once and has been made. It can't be decided by choosing κ, so it isn't repeated.
- What a next idea has to give, together: a length 4 to 11% above κy near y⁺ 70 (depending on κ) that returns to it by about 150, and one about 4 to 8% shorter in a pipe than in
  a channel near Re_τ 181, about equally from y⁺ 5 to 40. I have no single cause for both.
