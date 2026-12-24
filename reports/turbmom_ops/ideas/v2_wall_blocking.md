# The wall's blocking from the pressure equation (screen-grade, asked by the owner, 2026-12-23)

Script and log `validation/turbmom_v2_wall_blocking.*`. **Exploration, never evidence for a result.** Four forms, all four fail the line. By rule 6 the idea is not closed here: its author doesn't judge it.

**Question.** v′ sets the takeover from viscosity ([before](v2_takeover_budget.md)). Can <vv> follow from exact blocking, one expression at every distance?

**Exact.** The divergence of the momentum equation removes the pressure. Linearised: (∂t − ν∇²)∇²v = 0, v = ∂v/∂y = 0 at the wall. Solved for each wave; the formula is in the script. It gives <vv> ~ y⁴ at the wall, as it must. In uniform shear a wave tilts, k₂ → k₂ − S t k₁, and v falls by k²/k(t)² (no viscosity).

**Assumed.** The arriving waves are isotropic, with Pope's published spectrum for the stress and the loss at the same distance; tilting comes first, blocking after; the tilting lasts one turnover, factor 1; the blocked eddies are slow.
**Read from the simulation, not predicted:** stress, shear and loss. **One number:** the waves' energy, from the published far value <vv>/τ = 1.55. The spectrum's constants are published. Nothing was set from near-wall data.

**Line, before the first run:** within 15% of the simulated <vv> at y⁺ 5, 8, 10, 15, 20, 30 at Re_τ 182, 547, 934, 2004.

| Form over simulation | y⁺ 5 | 10 | 20 | 30 | 50 | largest miss |
|---|---|---|---|---|---|---|
| no wall friction, 182 / 2004 | 16 / 9.8 | 5.0 / 3.3 | 1.8 / 1.4 | 1.2 / 1.0 | 0.9 / 0.9 | far above |
| friction, "turnover" frequency | 8.5 / 5.6 | 4.2 / 2.8 | 1.7 / 1.3 | 1.2 / 1.0 | 0.9 / 0.9 | 745% |
| friction, slow | 3.9 / 2.7 | 2.5 / 1.7 | 1.4 / 1.1 | 1.0 / 0.85 | 0.8 / 0.75 | 290% |
| **the same with tilting (second try, same line)** | 2.5 / 1.9 | 1.5 / 1.2 | 1.4 / 1.1 | 1.2 / 1.0 | 1.1 / 0.9 | **152%** |

- **All fail.** The last is within 20% from y⁺ 15 to 50 at Re_τ 547 and above, within 24% at y⁺ 10, and twice too high at y⁺ 5. At 182 it is 22 to 61% too high from y⁺ 8 to 30.
- **Speed effect:** from 2004 to 182 at y⁺ 10 it gives −0.25 in ln, the simulation −0.49: half.
- Tilting was added after the first failure, because "no shear acts on the waves" was the assumption that broke. The lifetime factor 1 was a choice, made once and not varied. The slow limit was taken as the better of the first three: a choice after sight.

**Assumptions left to doubt:** (a) the loss at a point near the wall is mostly the streaks', and is used here as if it fed the waves that carry v; (b) the waves get their energy at the same distance; (c) no viscosity during the tilting; (d) tilting before blocking.
**Next, if taken up:** (a), because it needs no new number: budgets give each component's own loss. By someone else, with its line written first. Linear blocking is old (Hunt & Graham 1978, from memory, not read here); the combination was not searched. No novelty claimed.
Count: 4 forms on 4 channels, 16.

## Test of (a) by another researcher (Philippa, 2026-12-24)

Script and log `validation/turbmom_v2_wall_blocking_loss.*`. **Both forms fail; as a fix to this form, (a) is contradicted.** The physical claim about streaks is not settled. Count: 3 forms (one a control) on 4 channels, 12.
Plan and report as written:

### Plan, written before any <vv> with a changed loss (Philippa)
Seen already: the colleague's page and log; while checking normalisation, the k loss, and the vv and ww loss columns for Re 180 at y+ < 10.
Checked: half the sum of the uu, vv, ww losses equals the k loss at all four Re_tau (to 1e-7). So for isotropic motion eps = (3/2) loss_vv = (3/4)(loss_vv + loss_ww).

#### Which loss stands for the waves that carry v
- D1: eps = 1.5 loss_vv. v has no production; only pressure feeds it. Its own loss is the one rate that counts
  dissipation of v motion alone. Preferred on physics.
- D2: eps = 0.75 (loss_vv + loss_ww). Continuity ties v to w in streamwise vortices, and pressure feeds both.
  Weak point: w need not vanish in slope at the wall; its loss there is a wall shear layer that carries no v.
No third definition. eps is replaced everywhere it appears in the sheared form (spectrum, length, small scale, turnover time).

#### Velocity scale
Kept: energy K0 tau. It is the only scale not taken from the answer (<vv> or k would be circular or a new choice).
Far out isotropy gives both definitions eps itself, so K0 is the same far-field value (3.655).
Known inconsistency: a smaller eps with the same energy gives a longer length scale. I do not repair it.

#### Prediction
D1 falls too low at y+ 5 to 15 (at y+ 5 the loss drops by about 25 at Re 180, and <vv> goes about as eps^(2/3)). FAIL.
D2 comes closer at y+ 5 but is too low somewhere in y+ 8 to 30. FAIL. Speed effect larger than the old -0.25 for both.

#### Line
Within 15% of the simulated <vv> at y+ 5, 8, 10, 15, 20, 30, at Re_tau 182, 547, 934, 2004, for that definition. Two grids within 1%.
Not made stricter: the inputs carry model assumptions larger than that.

#### What would say the suspicion is wrong
Under neither definition does the largest miss fall to the line, and the y+ 5 excess turns into a deficit or the y+ 10 to 30
values get worse than with the k loss: then "the excess is there because the loss is the streaks'" is not what closes the gap
(as this form uses a loss). If only the speed effect improves, that is not support by itself (see control).

#### Circularity and control
loss_vv = 2 nu <|grad v|^2> is a property of the same v field, known only from the simulation. At the wall, v ~ y^2 gives
exactly loss_vv = 8 <vv>/y^2 (leading order). Control, with no spectrum, blocking, tilting or constant: <vv> = y^2 loss_vv / 8.
Report its ratio to the simulation and its speed effect beside the form's. If the form is no closer than the control, or the
speed effect is matched by the control too, agreement is from feeding in a vv quantity, not from the physics.

### Does using the v-waves' own loss repair the sheared blocking form? No (screen-grade)

`plan.md` written first; `loss.py`, `loss.log` beside this. Only the changed loss; K0 = 3.655 as before; grids agree within 0.001%.
The "k loss" rows reproduce the colleague's numbers.

| form / simulation, Re_tau 182 / 2004 | y+ 5 | 8 | 10 | 15 | 20 | 30 | largest miss | speed effect (sim -0.49) |
|---|---|---|---|---|---|---|---|---|
| k loss (before) | 2.52/1.94 | 1.61/1.27 | 1.50/1.18 | 1.43/1.13 | 1.37/1.08 | 1.22/0.98 | 152% | -0.26 |
| D1: 1.5 vv loss | 0.02/0.03 | 0.04/0.06 | 0.07/0.09 | 0.17/0.20 | 0.30/0.34 | 0.56/0.54 | 98% FAIL | -0.76 |
| D2: 0.75 (vv+ww) | 0.19/0.28 | 0.23/0.30 | 0.28/0.35 | 0.41/0.47 | 0.54/0.57 | 0.73/0.69 | 81% FAIL | -0.71 |
| control: y^2 vv loss/8 | 0.70/0.69 | 0.83/0.84 | 1.00/1.01 | 1.52/1.53 | 2.11/2.13 | 3.39/3.37 | 239% | -0.51 |

Re 547 and 934 lie close to 2004 (all in `loss.log`).

- **Both fail at every point from y+ 5 to 30, too low.** The excess turns into a large deficit and y+ 15 to 30 get much worse. By the plan's
  criterion the suspicion, as a fix to this form, is contradicted. Prediction held on FAIL; D2 was low already at y+ 5, where I expected it closer.
- **The control shows the better speed effect is worthless as evidence.** One line of wall Taylor series, with no waves or tilting, gives
  -0.51, because vv loss over <vv> at fixed y+ is nearly the same at every Re_tau. Feeding in the vv loss feeds in the speed effect.
- **Judged: this form only**, with the energy kept at K0 tau. A small loss with that energy gives very long length scales; a consistent
  smaller energy for the v-carrying waves is untested (and would need its own source). The claim that streak loss is the wrong one for v
  is not settled either way by this.
- Also open: the other assumptions on the colleague's page (energy arriving at the same distance, no viscosity while tilting, tilting before blocking).
