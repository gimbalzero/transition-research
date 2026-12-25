# Version 2: does the guaranteed family follow weak shear, once all triads are added up? (2026-12-24, paper, unjudged)

> **Judge: SOUND WITH LIMITS** ([report](../judge/version2_nothing_to_give_derivation.md)); rebuilt independently, same numbers. May be said: "With half-memory timing, the one-time family misses the exact-motion closure's first-order response to weak stretching by +131%
> and -69%, memory and state changes left out." Withdrawn: "no change of timing mends both"; that holds for one common factor only, a factor that depends on triad shape can match both.

**Pushed before the check is computed.** Results go below the line.

Two families are left, and each breaks one thing ([eighth form](v2_equation_8.md), [one or two times](v2_one_or_two_times.md)):
- exact linear motion in the three-swirl correlation: right in shear and rotation, averages can go negative;
- the timed one-time exchange, f at half the memory: energy and non-negative averages guaranteed, but in weak shear it misses per triad shape (53%, [Marta](v2_marta_report.md), unchecked).

What counts in a flow is the sum over all triads. This is Marta's first test, with their kill line, rebuilt from scratch.

## Set-up
No walls, no viscosity, round state E ~ k^(-5/3), weak mean gradient G. The full linear motion: amplitudes and wave vectors. Memory exp(-(m_k + m_p + m_q) r), m = k^(2/3) (its size drops out of the comparison; its own change
by the shear is left out on both sides). First-order change of the exchange at one wave, summed over all p. Symmetry leaves two numbers (axial stretching along the wave, plane stretching across it).

## Checks, fixed now
1. Zero order of both families equal within 1e-10; energy of each triad conserved within 1e-9 in both, first order included.
2. Pure turning of a round state: zero within 1e-6 of the stretching result, both.
3. Two grids agree within 2%.
4. **Both numbers within 10% of the exact-motion closure. If not, the one-time family with noise that doesn't read the state is finished for shear** (Marta's line), pending an independent examiner, since rule 6 bars its makers from declaring it dead.

---
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_timed_family_shear.py`. After a first run that was stopped for being too slow (no output), only the speed was changed.

| Check | Result |
|---|---|
| 1. Zero order equal; energy | holds: 3e-15; 6e-11 |
| 2. Pure turning gives nothing | holds: 3e-9 |
| 3. Two grids | holds: equal to all printed digits |
| 4. Within 10% of exact motion | **FAILS**: axial stretching +131%, plane stretching -69% |

**Reading.** Adding up all triads doesn't save the timed family. It gives more than twice the right change in one kind of stretching and a third of it in the other, so no change of timing mends both: one factor can't be 0.43 and 3.2.
"Right" here means the closure with exact linear motion, not a measurement. Left out on both sides: the change of the memory itself.

**Status.** By Marta's line this family is finished for shear; that word belongs to an examiner who made neither form.
