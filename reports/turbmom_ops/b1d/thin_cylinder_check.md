# Thin cylinder without a second wall: the reading checked, and what the equations contain

**Status:** Felix, 2026-12-23, asked by Clara ([direction page](direction_two_walls.md), [data](../../../data/thin_cylinder_neves1992/README.md)). This flow may refute a form, never choose one.
**Judged since** ([Noor](../judge/thin_cylinder_reading_audit.md): upheld with limits; note by Clara). Superseded below: "not shorter at all" (no difference resolved, to about 0.1 to 0.15, and only against that channel), and "2.3 to 3.6 times too much" (say the difference, about 0.31 to 0.34 at radius 21). The judge didn't check section 2.
Script: [turbmom_neves_check.py](../../../validation/turbmom_neves_check.py), `.log` beside it. *Not blind:* I knew Clara's numbers and the direction of version 1's fault.

## 1. The reading is fair, and the conclusion holds
I read both figures by another method (page tilt removed, each curve followed as one line).
- **Stress figure:** same values as Clara's to 0.002 from y⁺ 15 to 40. At y⁺ 10 her channel is low (0.306, I get 0.332) and her radius 43 a little high; outside her range.
- **The channel's misfit isn't one factor.** Against Lee & Moser it is 0.017 to 0.024 too low at every height. Added instead of multiplied, it would lengthen the eddies further, so it matters which reading is right.
- **The source's velocity figure decides: "as read".** It needs no small difference of two stresses, and its own channel gives Lee & Moser's velocity gain within 2%.

| Velocity gained | radius 43, y⁺ 15–30 | 30–60 | radius 21, y⁺ 15–30 | 30–60 |
|---|---|---|---|---|
| **velocity figure** | **2.53** | **1.51** | **2.15** | **1.20** |
| stress figure, as read | 2.56 | 1.37 | 2.22 | 1.29 |
| stress figure, "corrected" by the factor | 2.33 | 1.05 | 2.05 | 1.08 |
| version 1's length on the exact stress | 2.74 | 2.06 | 2.67 | 2.01 |
| flat wall's length on the exact stress | 2.21 | 1.23 | 1.90 | 1.02 |

- **Length against the flat wall's at equal y⁺, 15 to 30, in ln:** measured −0.13 to −0.19 (radius 43) and −0.14 to −0.16 (radius 21). Version 1, from its own code: −0.22 to −0.36 and −0.36 to −0.54. The half-and-half split repeats.
- So the worse reading for the conclusion is the right one, and version 1 still shortens 2.3 to 3.6 times too much (in ln) at radius 21. At radius 43 the excess is smaller, 0.09 to 0.17.
- **"Hardly notice" needs one correction.** The plane channel at Re_τ 182 is itself 0.16 shorter than the reference, which is a channel at 5186. **Against a channel of similar Re_τ the cylinder's eddies are not shorter at all,** although at y⁺ 30 and radius 21 the stress is down to 0.41 instead of 0.83.
- *Open:* one source; averages over 2.1 to 2.5 δ/u_τ; at radius 21 the edge velocity in its table (14.3) is about 0.3 above its figure.

## 2. What the equations contain
**In general neither τ nor rτ.** *Exact:* the equations for the fluctuations contain the mean shear S(r), the radius (through 1/r terms), ν and the boundaries. A force that depends on r alone drops out of them. So they can't tell "lost" from "spread": the stress acts only through S, and the area only through the radius. Any rule reading τ or rτ is a closure.
Two exact places where each appears:
- **τ, in the energy.** Production per volume is (τ − S)S (wall units), at most τ²/4, in every geometry.
- **rτ, in long streaks.** For motions that don't vary along the axis, the cross-plane can be mapped to a flat strip: z = a ln(r/a), h = r/a. The equation for the axial velocity becomes the flat one with force hτ, shear hS and the *driving force* h² times its own. *Here* loss and spread separate: spread is the mapping, loss is the force. Time runs h² slower. A mixing length is √h times the mapped one. The equation for the rolls doesn't map, so this is half a theory.

**Put to the test** with one added assumption, that the rolls in the strip are the flat wall's, and no constant:
- *Pipe:* the length falls 1.6 to 1.8 times as much as in the channel, not twice, because the distance and the length are mapped too. Simulations: 1.35 to 1.7 (known to me beforehand). So "rτ gives the pipe twice the effect" holds only for rτ put in alone.
- *Cylinder:* **fails.** It gives −0.27 to −0.48 at radius 21 against −0.14 to −0.16, nearly as bad as version 1. The assumption that broke is the flat wall's rolls, or steadiness; which one isn't shown.

rτ alone, without the mapping, has the opposite fault here: the force kept is 0.97 at y⁺ 30, so it asks for almost no shortening, and 0.15 is seen.

**In one line:** nothing exact tells the two falls apart for real turbulence. The equations suggest reading S and the radius, not a stress.

*Not checked:* prior art for the mapping; anything about friction.
**Count: 3 formulas × 2 cylinders = 6** (version 1; flat wall's length; mapped streaks), plus version 1 with one part switched off, twice (4 more): **10.** The pipe ratio is a first-order formula at 4 heights, no solve.
