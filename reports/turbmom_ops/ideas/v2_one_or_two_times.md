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
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_one_or_two_times.py`.

| Check | Result |
|---|---|
| 1. Zero order equal; energy zero | holds, 1e-14 |
| 2. Round states, weak shear, f timed | **FAILS**: typically 55% off |
| 3. Round states, weak turning: both zero | **FAILS**: neither is zero in one triad |
| 4. General states not equal | as expected: typically 69% off with shear, 108% with turning |

**Why 2 and 3 fail as written.** One triad with round members still pushes its members out of round. Only the sum over all triads around a wave is round, and the script doesn't do that sum (nor use the
Navier-Stokes coefficients). So whether timing repairs weak shear of round turbulence is **open**, not shown; the sentence "matching gives half the mean memory time" above is withdrawn as a result.

**Added after the first run, not a fixed check.** With the best timing picked afresh for each triad the family is still typically 53 to 94% off, and never better than 15%. Within these made-up triads, timing is no way out.

**Reading.** The one-time family conserves, stays positive and handles uniform carrying, but doesn't follow weak shear or turning triad by triad. The random-coupling model, which keeps both times, has the classical
first-order response by construction; its fault is the short memory found in our archive. The open question is now one sentence: *how can a swirl's memory be long, as pressure and viscosity say, in a model that keeps both
times and never gives negative averages?* Marta works on it.

**Correction (Marta, [report](v2_marta_report.md); unjudged).** The "shear" matrix in checks 2 and 4 is a general one, so it includes turning. Marta finds: for round states and symmetric stretching of the amplitudes the timed family
equals the classical closure after averaging over orientations (short proof, 2e-16). With the mean flow also moving the wave vectors it misses, typically 53% per triad shape. So the family still fails, for a better reason.
