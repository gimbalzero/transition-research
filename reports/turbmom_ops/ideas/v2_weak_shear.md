# Version 2, fifth form: do small swirls carry the right momentum?

Paper test, screen-grade, 2026-12-24. The owner asked for more paper tests in place of the channel run: **no channel run is started.** Script: `validation/turbmom_v2_weak_shear.py`.
Not judged yet. Whoever grew the form doesn't declare it dead: another agent rules on this page.

**Question.** In a gently sheared flow, swirls much smaller than the shear is wide are nearly round. Shear tilts them a little, and that tilt carries momentum. Two pure numbers,
A and B, describe it. Both come out of the [fifth form](v2_equation_5.md) without walls. Nothing is put in.

| | Fifth form | Asked before the run |
|---|---|---|
| A | -0.223 | -0.19 to -0.13: **FAILS** |
| B | +0.352 | -0.50 to -0.34: **FAILS, wrong sign** |
| Momentum per wave number | 1.60 | published sets give 0.48 to 0.62 |

**It carries about three times too much momentum at small sizes.**

**Checks.** The round state is steady. Two grids and two ways of placing points agree. Every trio of waves conserves energy, and exchange and shear agree with a second version
written straight from Navier-Stokes. The first run failed its convergence demand: rounding at the very largest swirls. Point placement was changed and recorded; the demands weren't.

**Limits.** The published values were known to the author. Weak shear, very high Re and no walls only. Nothing here says how far off a channel would be.

**Not explained yet.** Leaving the change of the fading rate out makes it worse (momentum 2.04). The form keeps the mean shear out of the memory, because with it endless streaks
were wrongly fed (third form). Whether that choice causes this miss is the next paper question.
