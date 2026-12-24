# How much energy pressure passes into the wall-normal motion (screen-grade, asked by the owner, 2026-12-24)

Script and log `validation/turbmom_v2_pressure_transfer.*`; the derivation and the line are in its header, written before the run. **Exploration, never evidence.** By rule 6 its author closes only the forms, not the idea.

**Form A.** Π = 2 (ε/k) (b · 2k/3 − <vv>). Pressure evens out the directions, towards what the wall lets through. b is the share of each wave that survives the wall, solved exactly, with the flow's own k and ε. The 2 follows from the exact wall limit
Π → −4 <vv>/y²: pressure *takes* energy from v right at the wall. Nothing is fitted. **B** adds the usual rapid term times b. **Control:** A without the wall.

**Line:** within 30% of the simulated Π at y⁺ 8 to 30, Re_τ 182 to 2004. **All fail** (A 894%, B 1442%, control 7893%, largest miss).

| Form A over simulation | y⁺ 8 | 10 | 15 | 20 | 30 | 50 |
|---|---|---|---|---|---|---|
| 182 | 9.9 | 8.1 | 4.6 | 2.5 | 1.2 | 0.6 |
| 2004 | 5.1 | 4.0 | 2.1 | 1.1 | 0.5 | 0.25 |

- The wall factor removes nine tenths of the control's excess at y⁺ 8 to 10, and is still 4 to 10 times too weak there. Further out A is too low, where the rapid term it leaves out is large. So no other constant can repair A.
- **What broke:** that the energy which pressure can share out is the whole k at that distance. Near the wall most of k is in long streaks. Which property of them stops the sharing (length along the stream, lifetime, or shape) isn't shown.
- The sign is right: in the simulations Π is negative below y⁺ about 4, positive above.
- **From the earlier budget log:** close to the wall pressure is not the main feed. Of what <vv> receives, transport from further out brings 86% at y⁺ 5 and 61% at y⁺ 10 at Re_τ 182 (77% and 53% at 2004). **The motion is made further out and carried in,**
  so a law for it at y⁺ 5 to 12 has to be about supply and carriage, not about pressure at the point.

Known relatives: return to isotropy (Rotta), wall relaxation (Durbin). No novelty claimed; not searched further. Count: 3 forms on 4 channels, 12.

## Paper checks of form A (asked by the owner after the comparison above; no simulation data; `validation/turbmom_v2_pressure_transfer_paper.*`)

| Exact demand | Result |
|---|---|
| Wall, v: Π = −4 <vv>/y², and b ~ y⁴ | met, but the 2 was chosen to meet it |
| Small eddies far from the wall: no wall effect, b → 1 | met. In a log layer eddies grow with y, so b stays at 0.65 |
| The three transfers sum to zero (the part without pressure diffusion) | can be met, with targets b, (3 − b)/2, (3 − b)/2 times 2k/3 |
| **Wall, w: Π_ww = −2<w ∂p/∂z> → 0, since w = 0** | **not met: 2(<u_y²> − <w_y²>), a finite value** |

**Fails as a full rule.** More generally: with one rate 2ε/k ~ 4/y² for all directions, v needs the full rate at the wall while u and w need none. No single rate, evenly shared between u and w, can do both unless <uu> = <ww> there.
A rate that differs by direction is needed; that is a new assumption, not a repair by a constant.
