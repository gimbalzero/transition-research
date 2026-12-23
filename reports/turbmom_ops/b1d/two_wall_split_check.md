# One split for both signs of the weak wall's stress: does it hold?

**Status:** Felix, 2026-12-23, answer to a question of Clara's (row E2b of [direction_two_walls.md](direction_two_walls.md)). Screen-grade, not judged. Version 1's length and constants throughout; no flow data.
[Script](../../../validation/turbmom_v1_two_wall_split.py), `.log` beside it.
**A** is the question's formula, s = H|τ₁|/(|τ₁| + |τ₂|). **V1** is version 1: zero of stress, or mid-gap for equal signs.

## Answer
1. **Plane gap: holds.** The jump at τ₂ = 0 is gone, and so is the gap in reachable velocity differences behind it. I found no second root and no other jump.
2. **As one formula for every flow: fails.** Where the stress isn't linear, A isn't the zero of stress. In a pressure-driven annulus it would hand one wall a zone whose stress belongs to the other. A different wording mends that (form B).
3. **It has a price:** at the split, the length jumps more than before when the walls are very unequal.
4. **Continuity doesn't single it out.** It fixes two points only: s = H at τ₂ = 0 and H/2 for equal stresses. Any curve between them is as continuous. A's reason is that one formula also gives the zero for opposite signs.

## Plane gap (linear stress)
- *Paper.* For τ₂ → 0 from either side, s → H. The strip left to wall 2 has width about H|τ₂|/τ₁ and stress of order τ₂, so it adds only order τ₂² to the velocity difference. So value **and slope** are continuous; the curvature isn't.

| H√(GH)/ν | V1 below, above | A below, above | A's slope below, above (step 10⁻⁷) |
|---|---|---|---|
| 1500 | 23.89, 25.50 | 23.89, 23.89 | 15.7, 15.7 |
| 10⁴ | 28.65, 30.13 | 28.65, 28.65 | 18.1, 18.1 |
| 10⁵ | 34.40, 35.82 | 34.40, 34.40 | 20.9, 20.9 |

- *The slope is smooth only very close to zero.* With a step of 10⁻³ in τ₂/GH it reads 71 and 156 at 10⁵. The curve is steep there at high Reynolds number (in the limit without viscosity it goes as |τ₂|^0.86). That is steep friction, not a jump.
- *Single-valued.* At fixed pressure gradient ΔU rises with τ₂ over the whole scan (τ₂/GH from −0.5 to 1000, five Reynolds numbers). With flow rate and wall speed given, the Jacobian keeps one sign at all 56 points. This is a scan, not a proof.
- *V1 has no double answer either.* Its fault is a hole: for ΔU between 23.89 and 25.50 it has none.
- **Unchanged, exactly:** plane Couette flow (equal stresses: s = H/2), channel and rotating channel (equal and opposite: s = H/2), pipe (one wall). Also every plane gap with opposite signs.
- **Changed:** only plane gaps whose wall stresses have the same sign and differ.

## The price
| τ₁/τ₂ | 2 | 5 | 20 | 100 |
|---|---|---|---|---|
| length at the split, from wall 1 over from wall 2: V1 | 0.83 | 0.72 | 0.66 | 0.65 |
| ... A | 1.54 | 2.48 | 4.45 | 8.16 |
| ΔU at the same stresses, A against V1 (H√(GH)/ν = 10⁴) | −0.2% | −1.0% | −2.5% | −4.3% |

- The mean shear jumps at the split in both. A's jump grows as (τ₁/τ₂)^0.36 without limit, over a strip that shrinks at the same time. The profile there would look wrong; friction stays continuous.
- *Direction, for whoever looks at rows:* at given wall speed, A gives **more** friction than version 1 for unequal walls of the same sign. I haven't compared it with anything.

## Stress that isn't linear
- **Opposite signs.** Annulus with τ_i/|τ_o| = 1.2 at radius ratio 0.1: the zero lies at 0.27 of the gap, A at 0.55. Used on pressure-driven annuli off the rows, A moves friction by 0.4% at radius ratio 0.35 and by 1.0 to 1.2% at 0.15. It would also break "owning wall: the wall whose stress the point carries". The curved channel has the same fault.
- **Form B.** Split where the stress itself has the value

      τ(s) = (τ₁|τ₂| + τ₂|τ₁|) / (|τ₁| + |τ₂|)

  For linear stress this is A, exactly. For opposite signs it is zero, so annulus and curved channel stay **as they are**. For equal signs it is 2τ₁τ₂/(τ₁ + τ₂). In a pure axial Couette annulus it gives mid-gap exactly; A gives the inner wall more than half.
- **Annulus (radius ratio 0.1, 0.5) and curved channel (r_c/H 3, 8), walls moving:** A and B are both continuous through τ_o = 0 and single-valued over the scan, two Reynolds numbers each.
- **Where B breaks:** a moving-wall annulus with the pressure gradient against the motion, when both wall stresses become equal. The stress is then smallest inside, and B's split leaps from one wall to the other (0.001 to 0.997 of the gap). No benchmark row is such a flow. A is fine there.

## What I'd do
Take A for plane gaps and keep the zero of stress for the annulus and curved channel, or say B. The two give the same answer in every flow we score, *once a tie rule is added to B for Couette flow* (its stress level is met everywhere there; added later, see [form B](two_wall_split_form_b.md)). Don't call it derived: it is a choice that removes a fault.

## Counted, not checked
- **Count: 28** formula × flow. A: plane gap at 5 Reynolds numbers, 4 more for the Jacobian, 4 moving-wall annuli, 4 curved, 3 pressure-driven annuli = 20. B: 8. Version 1 is the control. About 5900 single evaluations, since each flow is a scan over the wall stress.
- Plane gaps and pressure-driven annuli passed the row guard with their outcome before anything was printed; none was within 2%. The moving-wall annuli and curved channels have no row of their kind and weren't sent through it.
- No profile, target or score was read. The judge's 24.06 and 25.65 at Re_τ 800 weren't rerun; my jump at 1500 is of the same size (1.60).
- Not looked at: the closed flow with wall flow; supersonic walls at different temperatures; a second code.
