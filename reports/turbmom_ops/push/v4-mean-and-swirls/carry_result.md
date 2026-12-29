# What ends the momentum that swirls carry? Result (Solvor, 29 December 2026)
**PROVISIONAL, not yet audited. All numbers screen-grade.** [Lines](carry_lines.md), [gate](../../judge/v4_carry_reading_gate.md), [log](logs/carry.log.txt). One periodic box, one low speed, two starts (one on the finer net). It names no cause, and no number here enters a rule.

## The word: INDIRECT
Every numerical line of the page is met. My written guess was pressure, share .5 to 1: **wrong**.

| Two standard errors | 32^3, two starts | 48^3, one start |
|---|---|---|
| loss rate G = production/S, full | 3.77 +- .19 | 3.73 +- .25 |
| the same, restricted | 2.75 +- .07 | 2.83 +- .10 |
| gap / restricted | .37 +- .08 | .32 +- .10 |
| share: pressure of waves on waves into waves | .25 +- .05 | .28 +- .08 |
| share: carried across y by the same | .01 +- .004 | .02 +- .01 |
| **share: indirect** | **.73 +- .05** | **.70 +- .07** |

**It says:** the restricted flow makes less momentum per unit carried than the full flow, and most of that difference sits in terms both models keep. The dropped terms, as they act in the full flow, amount to about a quarter of it.
Why the kept terms differ isn't shown: they answer to everything that is dropped. That a dropped term is a quarter of the gap doesn't mean that giving it back would close a quarter.

## The step fixed for this word: the kept terms one by one
The step was fixed before the runs; the grouping and the program (`programs/carry_kept.py`, [log](logs/carry_kept.log.txt)) were made **after** the values were seen. Description, no verdict. Per unit of S, 32^3:

| Term | Full | Restricted | Difference |
|---|---|---|---|
| production by the plane mean's shear | +3.77 +- .19 | +2.75 +- .07 | +1.02 +- .20 |
| pressure answering that shear | -2.55 +- .19 | -1.67 +- .07 | -.87 +- .20 |
| *the two together* | *+1.22* | *+1.08* | *+.145 +- .023* |
| dropped: waves on waves into waves | -.270 +- .011 | 0 | -.270 +- .011 |
| streaks and rolls with waves | -.174 +- .017 | -.313 +- .010 | +.139 +- .020 |
| streaks and rolls with themselves | -.083 +- .005 | -.055 +- .003 | -.027 +- .006 |
| waves on waves into the mean over x | -.221 +- .004 | -.210 +- .006 | -.011 +- .007 |
| viscosity | -.474 +- .010 | -.497 +- .007 | +.023 +- .012 |

48^3 gives the same picture (the two together +.122 +- .027, dropped -.271 +- .019, streaks with waves +.159 +- .028).

1. **Most of the gap is one pair.** Production and the pressure that answers the same shear rise together: pressure takes back .68 +- .02 of production in the full flow, .61 +- .01 in the restricted.
2. **So the word hangs on the measure.** I took loss rate as production/S, as section 8 did. Counting the pressure that answers the shear as part of the supply leaves a difference of only .145, and the dropped terms (.270) are then larger than it, not a quarter of it;
   the restricted flow makes up for them through streaks and rolls acting on the waves. Nothing forces either way of counting. This choice wasn't on my list of choices, and should have been.
3. **1/G isn't a time in which swirls let go.** Two thirds of what it counts is pressure answering the shear at once.

## What follows
- By the lines: no step for a memory, and none against it. No comparison is offered to version 2, no test of cause is planned from this.
- Section 8 of [page.md](page.md): its sign holds here (T = S/production is about a quarter to a third longer in the restricted flow). Its reading, that the lost exchange is what makes swirls let go, gets no support: that would have been "pressure" or "carried across y".

## Not shown
A cause; anything about walls, other boxes, higher speeds; passing between sizes; whether the restricted flow has other lasting states. The marks (.5, .05, .1) and the weight cos y are mine.

**Replay:** `python programs/carry_read.py R/f32_3,R/f32_4 R/b32_3,R/b32_4 R/f48_5 R/b48_5` with R = `logs/carry_rows` (sums over waves, unit by unit, by `programs/carry_reduce.py`); same output line by line. The runs themselves (29 MB) aren't committed. Cost: 3.6 core hours.
