# Couette against channel: how much can the same rolls do?

**Status:** estimate, 2026-12-22. Asked for by the coordinator before step 2 of [route C](v2_route_c.md). No friction computed, no model solved. Numbers: `validation/turbmom_v2_couette_bound.py` / `.log`. Units: half gap h, friction velocity.

**Question:** the rolls are streamwise-constant and the same in both flows; only the mean shear at the centre differs. How much of Couette's 5% lower-than-measured friction in the published model, and of its larger normal stresses, can that give?

## Answer
1. **The bound does not settle step 2.** It isn't far below what is needed; it is above it, for friction and for uu.
2. **But the same rolls can't be the whole explanation, and the data show that without a model.** They can't change ww at all. Couette's ww is higher by **0.8 already at y/h = 0.1**, in three independent pairs of simulations.
3. **Something in Couette flow makes more cross-stream motion.** The likely reading is stronger rolls (section 2); eddies that do vary along the stream are the other possibility, and the held profiles can't separate the two. Lift-up can only be the second half of the explanation.
4. **For route C:** ww near the wall is a better line for step 2 than the stress, because lift-up can't repair it.

## 1. What is exact
For eddies without variation along the stream, no rotation:
- **v and w contain no mean flow.** Same forcing and same damping give the same vv, ww and vw in both flows, at every height.
- **u is linear in the mean shear:** du/dt - div(nu grad u) = -v U'. So the lifted stress is a weighted sum of U' over the gap, with the same weights in both flows.
- **Only the far half differs in sign.** In the channel U' changes sign at the centre, so what is lifted there works against the near half. In Couette flow it adds.

## 2. What the data say (Couette minus channel at equal y/h)

| y/h | uu | vv | ww | ww left over after scaling with local shear stress | uu's share of the extra energy |
|---|---|---|---|---|---|
| 0.1 | +2.9 to +3.2 | +0.1 | **+0.78 to +0.81** | **+0.57 to +0.60** | 75 to 78% |
| 0.3 | +3.9 to +4.5 | +0.3 | +0.87 to +0.95 | +0.30 to +0.36 | 75 to 80% |
| 0.5 | +4.4 to +5.1 | +0.5 to +0.6 | +0.9 to +1.05 | - | 73 to 78% |
| 0.95 | +4.9 to +5.4 | +0.8 to +0.9 | +1.1 to +1.3 | - | 68 to 74% |

Pairs: Re_tau 501 with 550, 986 with 950, 1976 with 2000; three different groups for Couette flow.
- **Within reach of the same rolls:** the uu part, about three quarters of the extra energy.
- **Out of reach:** all of the extra vv and ww. At y/h = 0.1 the local shear stress is only 10% higher, so ordinary small eddies explain 0.2 of the 0.8.
- vv left over there is zero. High ww with ordinary vv close to a wall is what large rolls turning along it would leave. *An inference, not a measurement of rolls.*

## 3. How much the same rolls can lift
Rolls over the full gap, v ~ sin(pi y/2), held steady (for a given vv that gives the most stress). The mean gradient of each simulation, Re_tau near 2000. Eddy viscosity of the small eddies: the channel's own, 0.08, in both flows; it already includes the channel's rolls, so it is on the high side.

That viscosity carries 0.17 of the stress in Couette's core. **If it is the same in both flows, rolls must carry 0.83.**

| Roll spacing | vv needed in rolls, share of the channel's core vv | uu that comes with it (Couette: 5.7 in all) | stress the same rolls lift in the channel at y/h 0.5 (0.5 in all) | ww at y/h 0.1 |
|---|---|---|---|---|
| 2 h | 51% | 3.0 | 0.66, **impossible** | 0.06 |
| 3 h | 23% | 6.7 | 0.47 | 0.06 |
| 4.5 h | 12% | 12.9, **too much** | 0.33 | 0.07 |
| 4.5 h, viscosity doubled (rolls carry 0.67) | 19% | 5.2 | 0.26 | 0.11 |

- Spacing 6 h and the other doubled-viscosity cases are in the log; same picture.
- **Without any lift-up model** (Cauchy-Schwarz: stress² ≤ uu vv): at least **27%** of the channel's core vv would have to sit in such rolls; 17% with doubled viscosity.
- **For the friction alone much less is needed:** 5.1% of the coefficient is about 0.5 in the centre velocity, or an extra stress of 0.07 to 0.13 of the wall stress. The table's rolls exceed that several times.
- **So friction and uu are within reach,** if a fifth to a quarter of the channel's core vv sits in rolls that span the gap. Whether it does can't be read from the held data; it needs channel spectra at zero streamwise wave number.
- The ww of these rolls at y/h = 0.1 is about 0.1. The left-over ww is 0.6. **If rolls make it, they are several times as energetic as lift-up alone would ask for.** *Weak:* it depends on the assumed shape.

## 4. What follows for step 2 of route C
- **Correction to its fact 2:** "equal damping and forcing" does not hold for its own law. The forcing follows local dissipation, which in the core is larger in Couette flow. So C *may* give stronger rolls; how much is not known.
- **Proposed extra line** (not put into C, which is with the judge): *model ww, Couette minus channel at y/h 0.1 to 0.3, at least half of the measured difference.* A forcing law that fails this gives the right stress, if it does, for the wrong reason. **I propose it after seeing the ww data.**
- The rolls' extra drive could also come from streaks that become wavy and feed the rolls back. Those are not in C's equations.

## Limits
- Real rolls are very long, not infinite. Then v and w feel the mean flow a little, through the pressure. Not estimated.
- "Left over" assumes that small-eddy ww scales with the local shear stress. Without it the gap is larger, 0.8.
- The rolls' shape is assumed; the viscosity is one curve for both flows.
- The normal-stress ratio of 1.84 to 1.92 is measured at equal local state, not at equal y/h. It is not bounded separately. Its extra uu is within reach; the rest is not.
- Profiles of benchmark flows were read (stresses and gradients), nothing compared with a target. Whether this counts in the register is the coordinator's call.
