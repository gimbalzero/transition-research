# Version 2: can one moment in time be enough? (2026-12-24, paper, unjudged)

**Pushed before the checks are computed.** Results go below the line. It follows the [demands](v2_order_of_work.md) set after the last ruling.

## What the archive already says (missed when the lead was written)
The lead "keep both times, with Kraichnan's random coupling" was partly tried here, in the log layer ([DERIV_LRA_T](../first_principles/DERIV_LRA_T.md) 9.21 to 9.23, sketch grade):
- models of that kind (positive, conserving) lose their grip 2.6 to 5.6 times too fast;
- Kaneda's theory with wall operators conserves and has the long memory, but its two-time averages go negative (down to -4.7e-2, not shrinking with the grid).

So the lead isn't new, and it needs an answer to that, not a repeat.

## The one-time family, at its best
 du/dt = L u + [∫dr f(r) E_r^H B(E_r u, E_r u)] dξ, E_r the exact linear motion over r, f any weight.
It conserves energy for every E_r and f, walls and shear included (<u, E^H B(Eu,Eu)> = <Eu, B(Eu,Eu)> = 0), the noise is one number per triad, averages can't go negative, and uniform carrying drops out.
The memory S fixes the total weight, (∫f)² = 2∫_0^inf S dr, but not *when* f sits. The ruling's factor of two is a matter of timing. Matching the classical closure at first order in shear gives, with no number,
 mean time of f = ∫r S dr / (2 ∫S dr), **half the mean memory time**.

## Checks, fixed now (made-up real triads, 3 components, random b with zero sum, random states)
"Classical" is the closure with exact linear motion over the memory, state steady. First-order change of the whole exchange (noise and drain), all three members:
1. Zero order: equal within 1e-12. Energy of the first-order part zero within 1e-12, both.
2. Round states, weak shear, f timed as above: equal within 1e-10. Without the timing (as judged): not equal.
3. Round states, weak turning: both zero within 1e-10.
4. General states: **expected NOT equal**, for shear and for turning. By hand: the drain has the linear motion on one side of the state in the classical closure, half on each side in the one-time family.

## Said beforehand
If 4 comes out as expected, no choice of f helps, because at first order only the mean time of f enters. Then this family is right for weak shear of round turbulence and wrong near walls, and both times are needed there.
That would be a statement about this family, not about every one-time rule.

---
