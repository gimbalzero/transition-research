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
