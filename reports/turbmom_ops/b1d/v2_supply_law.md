# Supply across the layer, added to our own rule: paper study

**Status: both steps done, 2026-12-23. Audited: readings and stop UPHELD WITH LIMITS, "no form survives" NOT upheld** ([report](../judge/v2_supply_law_audit.md)). Corrected to it the same day; the audited text is 2051cf4. No flow solved, nothing fitted. Two readings of simulated channel and pipe data, each planned and registered first (sections 7 and 12). Algebra of step 1: [script](../../../validation/turbmom_v2_supply_law.py), [log](../../../validation/turbmom_v2_supply_law.log), parts A1 to A5.
Task: [fourth decision, point 8](version2_direction.md). Before it: [v2_supply.md](../ideas/v2_supply.md).

## Outcome

> A carried intensity whose length is the direction-averaged wall distance is refuted on simulated channel and pipe data: that length is 30 to 70% too long from mid-height outward in the channel. Supply with another finite length is not refuted; the nearest such law, D7, held channel and pipe within 1.5% but failed in Couette flow and its length failed in the boundary layer, and this study found nothing better, so it stops.

*(The judge's sentence, word for word.)*

**Corrected after the audit.** The first text said that no form survives. What it had shown is narrower: the geometric length fails, form (ii) fails by exact argument, form (iii) wasn't tested. And it missed the main comparison: **D7's length, already in this repository, fits the needed length at all 63 counted heights** (section 12), and D7 already runs supply at the measured strength (C = 4.17).

**On the constant C.** The channel's budget gives 4.0 to 5.5, known to order. An exact square-root layer exists only below 4.15. That bound is exact, but it is no threshold one would see: above it the velocity power is 0.53 to 0.57 (section 2).
*Withdrawn:* a third demand, C below 3.3 from published slopes near separation, and the "conflict" built on it.

## 0. Answer of step 1

1. **Supply alone doesn't repair version 1.** The decision names one broken assumption; there are two. The strength of the turbulence is local, **and so is its size**: the length carries the factor `τ̂^p`. Carry the strength and keep the length, and the viscosity at zero stress is still zero.
2. **That half has been run here already.** Result 50 is version 1's length with a diffused intensity. Drag moved by at most 0.1 point in every parallel flow **for C up to 1** (the budget asks for 4 to 5.5, section 7: untested), and its viscosity at the channel's centre stayed zero.
3. **So the open question is the length,** and changing the length is what puts channel and pipe at risk.
4. **At a stress-free wall the length decides the velocity law, not supply.** Supply with version 1's length makes it worse.
5. **The supply constant can't come from the mean profile** at first order. The channel's energy budget gives C = 4.7, between 4.0 and 5.5 (section 7).

> **Corrected the same day.** Step 1 as first sent (ef82b53) said C is about 1.1 to 1.5. Wrong by about a factor 4: the constant for `k` must be divided by the share `q²/k`, about 0.26. **With the right size, supply is not a small correction,** and C lies around 4.15, above which no square-root layer exists.

## 1. What breaks in version 1 (a)

At high Reynolds number version 1 says `ν_t = l √|τ|`, with `l ∝ τ̂^p` near a zero of stress, p = 0.639.

**Exact, no closure:**
- *Energy.* Where the turbulent stress is zero, production is zero. Dissipation is positive wherever there are fluctuations. So the balance is closed by transport alone.
- *Viscosity.* At the channel's centre stress and shear are both odd about the plane. If the averages are smooth and the shear has a simple zero there, `ν_t` is the ratio of two finite slopes: finite, not zero. (Smoothness and the simple zero are assumed, ledger 99.)
- At an interior zero **without** symmetry the two zeros need not coincide. Then no scalar viscosity is right, and only the energy statement holds.

**Two assumptions stand behind the zero.** V-A: the intensity is set by the stress at the point. V-B: the eddy size is set by the stress at the point, and by the wall that owns it. Taking them out one at a time (A1, A2):

| Length | Intensity | Viscosity near an interior zero, power of distance | Velocity at a stress-free wall, power (Stratford: 0.5) |
|---|---|---|---|
| version 1 | local (**version 1**) | 1.139 | 0.861 |
| version 1 | carried (Result 50) | **0.639, still zero** | **1.241, worse** |
| finite, `κy` at every wall | local | 0.5, still zero | 0.5 |
| finite, `κy` at every wall | carried (law L) | **0, finite** | 0.5 for C below 4.15; 0.53 at 4.7 |

- **A finite viscosity needs both.** The square-root law needs only V-B.
- *Why the second row gets worse:* the intensity arriving from the strong side is swallowed at the wall. It is a high-Reynolds-number exponent, viscosity left out.
- In the pipe the two exponents add to p + q = 0.991, a hair below 1. There a carried intensity would approach its centre value as distance^0.018, so practically never.

*This table speaks about form. It doesn't say which benchmark rows are decided by what.*

## 2. Exact limits, and what they fix (b)

Notation: `ν_t = l q`, dissipation `q³/l`, supply `C d/dy(l q dq²/dy)`. C is `1/σ` of v2_supply.md.

| Limit | What must hold | Constant fixed? |
|---|---|---|
| Constant stress, log law (A3) | `q² = τ` with `l = κy`. Holds for every C. Supply must vanish when `q²` is uniform | **κ only.** C drops out |
| Linear stress, just off the wall (A3) | log slope changes by `(1 - A)/2` times the stress slope, `A = Cκ²/(2 - Cκ²)` | **no.** C and the length's first correction enter one sum; C's part is `A/2`: 0.31 at C 4.7 (0.24 to 0.39 for 4.0 to 5.5) |
| Stress-free wall (A2) | velocity as distance^0.5. Needs `l ∝ distance` from **that** wall and C < 4.1 | form only. Its slope would give C, but the slope isn't on the calibration list |
| Shear-free layer (A4) | `q` as distance^-n, `C = 1/(6n²β²)` for `l = βy` | **no.** β is unknown and n is measured off the list. C from 0.5 to 4.2 for n 1 to 1.5, β 0.2 to 0.4. Read backwards with C 4.7: `nβ` = 0.19 |
| Centre of channel and pipe | `l`, `q`, `ν_t` finite and even; dissipation equals supply | one relation between C, the central length and the curvature of `q²`. **On the list,** if budgets may be used |
| Wall and laminar limits | stress at least as y³; no `u_τ` in the damping, since it is zero at a stress-free wall | the damping constant A must be refitted if the length changes |
| Decaying turbulence, homogeneous shear | no supply in either | no |

**So one route to C is left inside the rules: the channel's energy budget.** An earlier data reading here found that plain diffusion with the simulated viscosity carries 0.82 to 0.92 of the measured flux at y/h 0.1 to 0.4, and 0.68 to 0.76 near the centre
([hunt](../discriminator/hunt_k_diffusion.md)). Those numbers are for `k`. For `q² = s k` they must be divided by s: C is then about 4 to 6. *(The first version forgot the s.)* Measured properly in section 7.

## 3. Already ruled out, and why this is no repeat (c)

| Earlier work | What it settles | What it leaves |
|---|---|---|
| **Result 50** | supply with version 1's length: walls unchanged, jets not fixed, wake and mixing layer worse | the length |
| **Result 53** | that intensity plus a carried length relaxing to version 1's | zero at the centre again; boundary layers with pressure gradient fail badly |
| **D7, `cpflow.py`, R87 to R99** | **the nearest relative, not named in v2_supply.md:** carried `k`, length from distance and an outer width. Wake constants, channel and pipe within 1.5% (D7). **Its supply is as strong as the budget asks:** 1 for `k` is C = 4.17 here | its width is an integral of stress over the region a wall owns, so V-B half stays. Its Couette drag is low with that width (R99). **R89 ran it on Couette-Poiseuille flow; I haven't opened that** |
| **D52** | carried `k` with dissipation `τ^{3/2}/L`: refuted in the Couette core; viscosity infinite at the channel's centre | L's viscosity is finite there. **The Couette verdict carries over,** see below |
| **D62** | transport of the departure from version 1 only: no change in any parallel flow | nothing here |
| **Judge on v2_supply** | L's algebra replays; S-A comes close to the square root, k-ω doesn't; ω and ε equations have no such layer | L beyond its replay wasn't checked |

**D52's lemma holds for L with any length (A5).** At constant stress, `C(l q w')' = (w² - τ²)/(l q)` with `w = q²`. If production is below dissipation at the mid-plane, then `w > τ` there, `w` grows away from the plane, and production over dissipation is **largest** at the plane.
The simulations quoted in D52 have it smallest there. So no law of this kind, whatever its length or constant, gives the Couette core. Version 1 doesn't either: its ratio is 1 everywhere. This isn't a reason to prefer version 1, but **no form in this study may claim the energy balance of the Couette core.** The lemma says nothing about friction there: a law with the wrong balance can still have the right drag, or not.

**Why it isn't a repeat:** the half that was tested (intensity) and the half that wasn't (a length that survives zero stress, in our rule) are now apart. **How far it is one:** law L is close to D7 with another outer length. If step 2 ends there, I will say so.

## 4. Published, by name (d)

| Name | What it is | How I know it |
|---|---|---|
| Prandtl 1945; Wolfshtein 1969 | carried energy with a prescribed length: **law L** | Prandtl through later papers; Wolfshtein not read |
| **Townsend 1961**, equilibrium layers | shear from local stress **and its gradient**, through energy diffusion, with one constant B: the first-order and zero-stress limits of section 2 | abstract read; B named in the abstract of Crow 1968. The formula I know from memory only |
| Crow 1968, turbulent Rayleigh shear flow | uses Townsend's relation down to zero wall stress; that profile "is found to depend sensitively on B" | abstract read |
| Prandtl's extended mixing length | viscosity from first **and second** derivative of the velocity: finite where the shear vanishes, **without any transport** | formula read in Hutchinson et al. 2021 |
| Stratford 1959 | square-root law at zero wall stress | through later papers |
| Eskinazi & Erian 1969; Hanjalić & Launder 1972 | zeros of stress and shear apart, negative production; asymmetric channel | search summaries only |
| Briggs et al. 1996; Cazalbou & Chassaing; Oberlack & Guenther 2003 | shear-free layers in one- and two-equation models | abstract; search summaries |

**Novelty: none for the supply term.** Not found in these few searches: the table of section 1 for a stress-dependent length. No formal prior-art check was made.

## 5. What step 2 would look at (named, not worked out)

1. **Law L:** carried intensity, length from the distances to both walls.
2. **Carried intensity inside version 1's own length:** `τ̂` in `τ̂^p` replaced by the carried `q²` over the wall's stress. It leaves the constant-stress limit alone and is finite where `q` is. It still needs an answer at a stress-free wall, which "owns nothing".
3. **Prandtl's extended mixing length:** no transport, as the rival that shows whether supply is needed at all.

All three count, even if one is dropped at once.

## 6. Not checked, assumed, seen

- **Assumed:** gradient diffusion, one length for viscosity and dissipation, a smooth centre.
- **Not checked:** Townsend's formula at its source; whether `q²` is a fixed share of `k` in the channel; how much channel and pipe lose with a new length; free shear, which has no wall to give a length.
- **Seen while reading what the task names, or its sources:** older in-house errors of version 1 and of standard models on channel, pipe, open channel, Couette and free shear (SPEC section 9, D7, D52, Results 50, 53, 99), the counts by family in the decision, and pass counts in `v1r_freeze.md`.
  None sets anything here. Lines naming KKH, CPQS or injection were filtered out of the searches of results, though the ranges in Results 50 and 53 come from the same scorecards. No scores file, sealed file or injection data was opened.

## 7. Does the channel's energy budget fix C? Plan, written before the budgets were opened

**Allowed by the coordinator, 2026-12-23.** Data only, no solve. Register line first ([versions.md](versions.md), 10 readings).

- **Files:** Hoyas & Jiménez at Re_τ 547, 934, 2003; Lee & Moser at 1000 and 5186. The first three are at the Reynolds numbers of channel rows, the last two are not; the two groups are printed apart. All channel rows are calibration rows of any version built on this.
- **Heights:** y/h 0.2 to 0.9, and y⁺ above 100. Below 0.2 the flux is nearly constant and says little; above 0.9 both sides go to zero.
- **Measured:** `F`, the energy flux by turbulence and pressure, integrated from the centre, where it is zero. `ν_t = -uv/U'`.
- **Reading 1, no assumed share.** The law's own relations `ν_t = l q` and `ε = q³/l` give `q² = √(ν_t ε)`.
- **Reading 2, a fixed share of `k`.** `q² = s k`, with s the mean of `-uv/k` over y/h 0.1 to 0.2 of the same file, where production and dissipation nearly balance, so `q² = -uv` there. s comes from the channel itself.
- **C** is the least-squares slope of `F` on `-ν_t dq²/dy` through zero, over the heights above. Local values are printed at y/h 0.2, 0.3, to 0.9.

**Determined** only if all hold:
1. the ten slopes lie within ±25% of their middle value (middle of largest and smallest);
2. in each reading and file, the largest local C is at most twice the smallest, and none is negative;
3. the flux integrated from the wall misses zero at the centre by under 10% of its largest value (y⁺ above 30).

**Why ±25%:** at C near 1 it moves the first-order log slope by about 0.01 of the stress slope and the zero-stress slope by about 1.7%. Beyond that the constant would matter and be loose.
**Anything else is "not determined":** then C is a free choice in every form that carries it, and is called that. No height range, file or reading is dropped afterwards to change the outcome.

**Partly seen:** reading 2 is close to the older hunt (section 2), whose values give about 1.1 to 1.5. I expect it to pass line 2. Reading 1 is new to me.

### Result ([script](../../../validation/turbmom_v2_supply_constant.py), [log](../../../validation/turbmom_v2_supply_constant.log)), plan at da62e8f

| Set | s | Reading 1: slope, local max/min | Reading 2: slope, local max/min | Flux miss |
|---|---|---|---|---|
| 547, row | 0.269 | 3.99, 1.50 | 4.16, 1.13 | 0.000 |
| 934, row | 0.265 | 4.62, 1.21 | 4.37, 1.11 | 0.000 |
| 2003, row | 0.245 | 5.49, **1.72** | 5.02, 1.19 | 0.001 |
| 1000 | 0.260 | 4.82, 1.36 | 4.53, 1.19 | 0.007 |
| 5186 | 0.232 | 5.37, 1.50 | 4.96, 1.22 | 0.004 |

**All three lines hold: C is "determined", 4.74 with ±16%.** What that is worth:
- **The tolerance was argued for C near 1, and C isn't near 1.** At 4.7 the spread moves the first-order log slope by about 0.08, not 0.01, and it straddles 4.15. The lines aren't changed after the fact, but "determined" here doesn't mean "tight enough".
- C grows with Reynolds number, from about 4.1 at 547 to 5.2 at 5186, and toward the centre. One number is an approximation.
- `√(ν_t ε)/k` rises by 15 to 26% from y/h 0.2 to 0.9: `q²` isn't a fixed share of `k`.
- **Two transports are lumped in `F`.** Pressure carries energy against the turbulent transport, 12 to 32% of it, most at y/h 0.2 (log). One gradient for both is a **declared closure**, not a finding; For the turbulent part alone the judge finds C of 5.3 to 6.9. The report also has the local C at 5 to 14 at y/h 0.1, so C isn't constant where the square-root argument applies.
- Reading 2 was partly seen, and I had its size wrong. Reading 1 was not.

---
# Step 2 (corrected to the audit)

Algebra: [script](../../../validation/turbmom_v2_supply_forms.py), [log](../../../validation/turbmom_v2_supply_forms.log), parts F1 to F4.

## 8. What can fix a length that survives zero stress?

- **The local stress can't** (section 1), **and a wall's own friction can't:** at a stress-free wall it is zero, while the square-root law needs the length to grow from that very wall.
- **What is left is geometry:** the walls are there whether or not they carry stress.
- **A length with no constant but κ.** Look from the point in every direction and take the distance s to the wall. The average of `1/s` is how often a straight path meets a wall. Set `l = κ / (4 <1/s>)`; the 4 makes it `κd` at a single flat wall. Then (F1):

      plane gap:   l = κ d₁d₂/(d₁+d₂)          pipe:   l = κ (R² - r²) / (2R E(r/R))        E: complete elliptic integral

- The gap formula **is version 1's own `H(b₋, b₊)`**, which it uses between turbulent edges, now with every wall counted as a bound. In a pipe the length is shorter than in a channel by 15% at 0.1 R and 36% at the axis; version 1 fits that with q (4% at 0.1 R).
- **It is a choice, not a consequence.** Averaging `1/s` and not another power, and equal weight for all directions, are assumed. **It is published:** the average over directions in Launder, Reece & Rodi 1975 (for wall reflection) and Buleev 1963, the plane-gap form as Mellor & Yamada's length of 1982 ([prior-art report](../prior_art_reports/principle_2d_tensor_form_before.md), [another](../prior_art_reports/principle_after_r115.md)); all second-hand here.
- *Forces* give one more length, `(ν²/p')^{1/3}`, which acts only near the wall.

## 9. Form (i): carried intensity with the length of section 8

**Against D7, from the equations only.** In a symmetric channel or in Couette flow both lengths are functions of y/h rising from `κy`, so they are the same kind of law: **in the channel and in Couette flow form (i) is not new.** They part where a wall carries no friction:

| | D7 | Form (i) |
|---|---|---|
| That wall limits the eddy size | no: it owns nothing, the length stays finite there | yes, like any wall |
| Velocity power at that wall (F2) | **1.67** | **0.5**, or 0.53 to 0.57 for C above 4.15 |
| Supply constant | 1 for `k`, which is C = 4.17: the same strength | read from the budget, 4.0 to 5.5 |
| Outer length | integral of the stress, with a chosen blend | geometry, no blend |

So it differs in one exact limit, the one this study is about. The coordinator kept it on that ground. It counts.

**Three things against it already**
1. **C may be too large for an exact square-root layer.** That needs C below 4.15; the budget gives 4.0 to 5.5. Above it the power is 0.53 to 0.57, so little is lost in form.
   *Withdrawn after the audit:* the comparison with published slopes, `U = (2/K) √(p'y)` with K = 0.45 ± 0.15 and 0.48 ± 0.03 (Knopp 2022, and Townsend 1961 quoted there), which I read as "C below 3.3". It holds for an exact layer only, and near C = 4 a real layer approaches that extremely slowly. The published K also uses the pressure gradient at the wall, not the slope of the stress, and depends on where it is fitted. So these slopes give no bound on C, up or down.
2. **Free shear.** With version 1's edges as bounds, form (i) *is* Result 50 with a larger C. Its table has the plane jet at 0.223 for C 3 and 0.253 for C 10, against 0.181 for version 1 and 0.10 to 0.11 measured. Worse.
3. **Plane Couette:** the core's energy balance stays wrong (section 3). About its friction nothing is shown.

## 10. Form (ii): dead

`l = κ D d (q²/τ_w)^p`. It keeps the constant-stress limit and is finite in the channel's centre; p would be refitted there, near 0.2. Two exact consequences kill it (F3):
- **It has no value at a stress-free wall.** If that wall counts through its own stress, `(q²/τ_w)^p` has no limit as `τ_w` goes to zero. If it owns nothing, the velocity power is 1.47 to 1.59, further from 0.5 than version 1's 0.86.
- **The length jumps between unequal walls.** Version 1's length is zero on both sides of the split. Here it is finite, and the two sides differ by `(T₁/T₂)^(1-p)`: a factor 1.3 to 1.7 at a stress ratio of 2.

The first alone kills it as written; the jump alone wouldn't. Other ways to scale the stress weren't examined.

*Assumption that broke:* that a wall's friction may scale the eddies far from it. It counts as one of the three.

## 11. Form (iii): Prandtl's extended mixing length

`τ = l² S √(S² + (g l S')²)`, no transport. With version 1's length its viscosity is still zero at zero stress, so it too needs the length of section 8 (F4).
- Log law kept: `κ² = k₀² √(1 + g²k₀²)`. Stress-free wall: exactly 0.5.
- **It moves the square-root slope the other way:** steeper than `2/κ`, where supply gives a flatter one. *(A comparison with published slopes stood here; withdrawn with the one in section 9.)*
- One new constant, g, readable at the channel's centre.
- It says nothing about energy: production is zero at zero shear and nothing is said to replace it.

## 12. Is the geometric length the length the law needs? Plan, written before the reading

**Allowed by the coordinator, 2026-12-23.** Data only, no solve. Register line first (18 readings: nine sets, two lengths).

- **Needed length:** `ν_t = l q` and `ε = q³/l` give `l = ν_t^(3/4) / ε^(1/4)`. No C in it, no share of `k`.
- **Sets.** Channel: 547, 934, 2003 (Hoyas & Jiménez; **at rows' Reynolds numbers**), 1000, 5186 (Lee & Moser; not rows). Pipe: 180, 360, 550, 1000 (El Khoury et al.; not rows). The channel and pipe rows are calibration rows for any rule built on this.
- **ε** is each source's own tabulated dissipation, never a balance.
- **Heights:** y/h 0.2, 0.3, to 0.9, and only where version 1's damping `D` is at least 0.95, that is `y⁺√(1 - y/h)` above 75. *How I know the damped layer ends there:* only from version 1's own fitted A = 25.2, a convention. The pipe at 180 never gets there; it is printed and not counted.
- **Near the centre** `ν_t` is 0/0, so nothing above 0.9 is read. The error is estimated per height as ¾ of two parts added: the miss of `-uv + ν U'` against the straight total stress, and the change of `U'` between differences over one and over three points (pipe: the source's own `U'` against the average over six cells).
- **κ = 0.401,** version 1's, fitted on the channel. Nothing is refitted.
- **Compared:** the geometric length of section 8; version 1's `κ y (1 - y/h)^p`, in the pipe with `p + q`.

**The geometric length is dead if any one holds,** beyond the error estimated at that height:
1. *size:* it misses by more than 15% at any counted height of any set;
2. *Reynolds number:* the needed `l/h` changes by more than 15% between 547 and 5186 at a height counted in both. **Prediction: it stays put,** since a geometric length has no other choice;
3. *shape:* pipe over channel at Re_τ 1000 is off the geometric ratio (0.78 at 0.2, 0.68 at 0.5) by more than 15% at any height.

**15%:** a length wrong by that much over y/h 0.2 to 0.9 moves the centre velocity by about `0.15 ln(4.5)/κ` = 0.6 wall units, some 2 to 3%.
**The comparison means something only if** version 1's length misses by more than 15% somewhere on the same heights and has the larger root-mean-square miss. If not, the reading doesn't tell the two lengths apart, and a pass is worth nothing.

**What I expect, and it isn't blind:** failure on line 1. D7's text gives its own length `[(1.43y)⁻² + W⁻²]^(-1/2)`, W = h/2, within -6 to +11% of the channel's, for a law with `k`. Carried over with `q² = 0.265 k` that is about 0.27 times that length, 0.11 h at mid-height, where the geometric one is 0.15 h: a ratio near 0.73.
If it fails, no other averaging rule is tried.

### Result ([script](../../../validation/turbmom_v2_supply_length.py), [log](../../../validation/turbmom_v2_supply_length.log)), plan at 05bdd48

Needed length over h or R, and how far the two lengths are off:

| y/h | 0.2 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| Channel, needed, 547 to 5186 | 0.066 to 0.069 | 0.086 to 0.090 | 0.111 to 0.116 | 0.117 to 0.124 | 0.117 to 0.126 |
| geometric is off by | +4 to +9% | +13 to +18% | **+30 to +36%** | **+47 to +56%** | **+57 to +70%** |
| version 1's is off by | 0 to +5% | +6 to +11% | +11 to +16% | +5 to +11% | -29 to -34% |
| Pipe 1000, needed | 0.061 | 0.075 | 0.092 | 0.089 | 0.089 |
| geometric is off by | -7% | 0% | +12% | **+33%** | **+42%** |
| version 1's is off by | +6% | +12% | +10% | -4% | -59% |

| Line | Outcome |
|---|---|
| 1, size | **broken:** 44 of 63 counted heights beyond 15% plus error |
| 2, Reynolds number | **holds:** the needed length moves by 5% at most from 547 to 5186; over all five channel sets it spreads by 4 to 8%. The prediction was right |
| 3, pipe over channel | **broken,** narrowly: 0.83 measured against 0.68 at mid-radius, about half a point over the limit |
| Tells the lengths apart? | the condition isn't met: version 1's miss is the smaller one, 0.19 against 0.36 root-mean-square |

- The kill lines were committed before the reading, the scripts only with the results.
- **The geometric length is dead.** Error estimates are at most 2.5% (pipe at 1000), under 1% in the channel, so they don't matter.
- It was expected from D7's text: 0.73 at mid-height, 0.74 found. This isn't a surprise and is no test of insight.
- **What is right about a fixed length:** the needed one doesn't follow the stress to zero. It rises by only 5 to 11% from mid-height to y/h 0.9 and hardly depends on Reynolds number. (That it stays finite at the centre itself follows from assumed smoothness; nothing above 0.9 was read.) What is wrong is its size: about 0.12 h, not 0.20 h.
- **Version 1's length** is close out to y/h 0.8 and fails at the zero of stress, as section 1 says it must.
- *The assumption that broke:* that the distance to the walls alone, averaged over directions, sets the eddy size in the core.
- *Withdrawn:* "to bring in the measured 0.12 h, a constant fitted on the channel is needed". D7's length does it without one, see next.

### D7's length beside it (added after the audit; same script and log)

`L = [(1.43 y)⁻² + W⁻²]^(-1/2)`, W = h/2 in the channel and R/3 in the pipe. In this notation `q² = 0.240 k` and `l = 0.2806 L`.

| | off by | beyond 15% |
|---|---|---|
| Channel, five sets | -1 to +12% | none of 40 |
| Pipe, 360, 550, 1000 | -15 to +1% | none of 23 |
| Pipe over channel at 1000 | -4 to -11% | none |

Root-mean-square miss 0.06, against 0.19 for version 1 and 0.36 for the geometric length.

- **A known answer, not a prediction:** the blend's exponent 2 was chosen after channel and pipe data had been seen. W = R/3 and h/2 come from one formula, the stress over the wall's own stress and perimeter.
- **So the size of the core length isn't missing here.** It follows from a width built on the stress of the whole region, not on the distance to the walls alone, and not on the stress at the point.
- I had used D7's text to predict that the geometric length would fail, and didn't draw the other half of the conclusion: that D7's passes.

## 13. What form (i) could have gained

Only layers next to a wall with little or no friction. It can't repair the energy balance of the Couette core (section 3). Free shear gets worse in the jet and is otherwise Result 50. Channel and pipe can only be held, not improved, and with a length this far off they would more likely be lost. In the annulus it would replace two fitted choices by geometry, but the pipe comparison shows that geometry too strong.
So the honest answer is: **one kind of layer.**

## 14. The forms side by side

*Exact:* the energy statement and the finite centre viscosity of section 1. *Everything else is closure.*

| | (i) carried, geometric length | (ii) carried, inside version 1's length | (iii) extended mixing length |
|---|---|---|---|
| Closure assumptions | gradient diffusion; one length for viscosity and dissipation; average of 1/s | the same, but length from `q²/τ_w` | local; second length a fixed multiple of the first; average of 1/s |
| Constants and where from | κ, A: channel. C: channel budget, **to order only.** p, q gone | κ, A, p, q: channel, pipe. C: as (i) | κ, A: channel. g: channel's centre, not read |
| Damping (low Reynolds number) | form kept, A refitted; length changed | form kept; length changed | form kept, A refitted; length changed |
| Channel, pipe | length 30 to 70% long in the core: likely lost | p refitted; not worked out | not tested: g could offset part of it |
| Annulus | no split needed; geometry too strong in the pipe | jump at the split | no split needed |
| Open channel | as half a channel; the surface needs a rule | as half a channel | as (i) |
| Plane Couette | core's energy balance not reachable; length shorter than version 1's, which lowers the drag; supply not worked out | core's energy balance not reachable | length shorter; its second term adds some back |
| Stress-free wall | power 0.5 to 0.57 | **no value, or 1.47 to 1.59** | power 0.5 |
| Free shear | Result 50 with larger C: jet worse | the same | not worked out: a smaller first constant lowers the viscosity, the second term raises it |
| Sink flow | not worked out: thin layer with an edge, supply toward the edge | same | not worked out |
| Rough walls | no form; a zero plane could be added as in version 1r | same | same |
| **State** | **this length refuted** (section 12); supply with another finite length isn't | **dead as written** (section 10) | untested; set aside, not supply |

**On (iii).** The length reading doesn't test it: its length enters another relation. I don't recommend it. It carries nothing across the layer, says nothing about where the energy at zero stress comes from, and leans on the same averaging rule, for which there is now no support. It would be a fit, not a repair of the assumption that broke.

**Blind prediction.** None is offered, because no form got that far. Had (i) passed, the test would have been the ratio of the two walls' friction at the radius ratios of Wang et al. 2026, with version 1 and the five standard models beside it.
**The same tests on others.** The length reading was made for version 1 too: it also misses by over 15%, mainly at y/h 0.9. The standard models weren't read. The stress-free wall is in [v2_supply.md](../ideas/v2_supply.md), section 10: S-A comes close to a square root, k-ω doesn't.

## 15. Recommendation

**Stop these three forms.** Don't gate a solve of any of them.

**What this doesn't close:** a carried intensity with a length that fits. D7's does, in channel and pipe. It isn't one of the three forms, it was run, and what it lacks is in section 16. The first text dismissed it with "a constant fitted on the channel is needed" and "the pipe asks for a smaller number". Both were wrong.

**Odds (guesses):** that (i) would have held channel and pipe within their limits after refitting κ and A: under 5%. That (iii) would end as a version that beats version 1: about 5%. That stopping these three is a mistake: about 10%.

**Worth keeping, as the audit left them**
1. Version 1's zero viscosity has two causes, and supply alone removes neither the zero nor the wrong velocity law. *Right.*
2. No carried scalar of this kind gives the **energy balance** of the Couette core, for any length and any constant. *Right with limits: not a statement about friction.*
3. In the **channel** the needed length is finite toward the centre and nearly independent of Reynolds number: spread 4 to 8% over five sets. The pipe isn't covered.
4. C from the budget is 4.0 to 5.5, to order; an exact square-root layer needs less than 4.15. *No visible threshold, and no third demand.*

**Not checked in step 2:** how the lengths behave below y/h 0.2; the pipe above Re_τ 1000; whether the four points above are published (no formal search); K's source beyond the DLR report. The end of the damped layer rests on version 1's own constant.

## 16. What D7's kind of law lacks (for the next decision)

*From the equations and D7's derivation pages (D5 to D7) only. No new form, no solve; not judged.*

**At a wall without friction** the length doesn't know that wall. That wall owns nothing, so L is built from the distance to the other one and stays finite; the velocity power is 1.67 instead of about 0.5. The length would have to **shrink** to zero toward it.
**In Couette flow** the width is finite although nothing in the stress ends the layer: the stress is uniform, and D7 itself leaves open whether W is h or 2h. D5 reads from the simulations that the length there never flattens, and D7 has the centre velocity 2 to 5% too high with one width and 6 to 8% with the other. The length would have to **grow**.
**Can one change to W do both? No.** W is one number per region. It caps the length, it can't make it vanish at a wall, whatever its value. Only the distance term, or a W that varies across the gap, can do that. And the two needs point opposite ways: shorter near one wall, longer in the middle.
A width that is infinite where the stress doesn't fall would lengthen Couette flow but leave the frictionless wall as it is, because the stress does fall there. Letting every wall limit the length would repair the frictionless wall but shorten the Couette core further. **So two changes are needed, or one of another kind, and none is proposed here.**
**Known besides:** D7's length already fails in the boundary layer (D8).
**What is at risk:** the channel and the pipe, whose fit rests on W = h/2 and R/3. Any new W must return exactly these. A second wall in the distance term costs the channel little, about 2% of the length at mid-height and 5% at the centre, but costs Couette flow about 13% at mid-gap with W = h. And whatever is done to the length, the energy balance of the Couette core stays wrong (section 3).
