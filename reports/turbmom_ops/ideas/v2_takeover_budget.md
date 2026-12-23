# What sets how fast eddies take over from viscosity, y⁺ 5 to 20 (screen-grade, asked by the owner, 2026-12-23)

Scripts `validation/turbmom_v2_takeover_budget.py`, `turbmom_v2_takeover_other_flows.py`, with logs. **Exploration, never evidence for a result.** No flow was solved, no target compared, no form proposed.

**Exact, wall units, plane channel:** τ = 1 − y/R = S + (−uv). Eddies' share of τ, over viscosity's, is −uv/S = ν_t/ν. Energy: production −uv S = loss − what is moved in. <vv> has **no production**: only pressure feeds it.

**1. Channels, Re_τ 182 to 4179.** Line before the run: <vv> carries at least 70% of the change of ln(ν_t) at y⁺ 8 to 20. Met, but the line was badly posed: it carries about 190% at 182, and the time T = ν_t/<vv> gives half back.
- At 182 against 2004, y⁺ 10: ν_t −24% in ln, <vv> −50%. At y⁺ 5 <vv> is down 59% in ln while the total stress there is down 3%. **So the stress at the point can't by itself explain it.**
- Version 1 gives −11% where the simulation gives −24% (y⁺ 10). It is also 16% too high at 2004: about half of its excess at 182 is there at every speed, a fault of shape.
- The energy balance as shares of production hardly changes (loss 0.56 to 0.59 at y⁺ 10); the production is smaller. It doesn't name the cause.

**2. Seen afterwards in those channels:** ν_t = v′ ℓ(y⁺) with one ℓ, within 0.013 in ln. Then written down as a claim for every smooth wall, limit 0.05 at y⁺ 8 to 20, before the other files were read:

| Flow | largest difference of ν_t | largest difference of ℓ | within 0.05 |
|---|---|---|---|
| channel 182, 547, 934 (seen) | 0.263 | 0.013 | 3 of 3 |
| pipe 496, 1140, 2000, 6000 | 0.123 | 0.033 | 4 of 4 |
| flat plate, four stations | 0.036 | 0.059 | 3 of 4 |
| plane Couette 171, 260, 507, 986 | 0.069 | 0.068 | 1 of 4 |

**The claim "every flow" is refuted.** It holds in the channels and pipes. In plates and Couette flow ν_t itself hardly changes, and ℓ is no better than ν_t. Over all flows the largest difference falls from 0.263 to 0.068.

**What it can't do.** v′ is measured, not predicted: this moves the question to what sets v′, it doesn't answer it. That is a quantity fed only by pressure, which depends on the whole flow. A velocity scale v′ near walls is an old idea
(Durbin's models use <vv>); see the literature below. Several flows are calibration rows' neighbours, so nothing here is blind for the benchmark. No constant may be taken from it.

**Next question:** what lowers v′ near the wall in slow channels and pipes, and hardly in plates and Couette flow? The last two have stress that doesn't fall away from the wall as fast. Count: 3 readings.

## Literature (searched afterwards, a short search, 2026-12-23)

- **The relation is published.** Rodi & Mansour 1990 and Rodi, Mansour & Michelassi 1993 (J. Fluids Eng. 115, 196), *abstracts only, both on NTRS*: with v′ as velocity scale the length in the eddy viscosity follows "very closely a linear
  relationship near the wall so that no damping is necessary", from simulated channels and boundary layers at two Reynolds numbers each. They also correlate <vv>/k with −uv/k. Their constants were not read. Ours adds only more flows,
  a wider range of Re_τ, and that Couette flow at low Re_τ is outside 0.05. **We claim no novelty for it.**
- Durbin 1991: ν_t = C <vv> T, with <vv> from an equation for the pressure's action at a distance. Here T is not common to the channels (28% in ln at 182), v′ and a length are.
- Heisel, Deshpande & Katul 2026 (arXiv 2510.00363, read through a helper): <vv> scales on the total stress at the point, less a loss for small eddies near the dissipation scale. **Put in with the simulation's own stress and loss,
  it gives <vv> within about 15% from y⁺ 20 to 80 at every Re_τ here, and fails below:** 3.5 times too large at y⁺ 10 at 182, 1.3 times at 2004. The authors mention discrepancies at Re_τ 180.
  So the open part is y⁺ 5 to about 15. The loss is measured here, not predicted.
