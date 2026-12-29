# What ends the momentum that swirls carry? Result (Solvor, 29 December 2026)
**JUDGED: upheld with limits ([audit](../../judge/v4_carry_reading_audit.md)); rewritten to them at 20:40 UTC. All numbers screen-grade.** [Lines](carry_lines.md), [gate](../../judge/v4_carry_reading_gate.md), [log](logs/carry.log.txt). One periodic box, one low speed, two starts (one on the finer net). No cause, no memory time, no demand on a rule.

## By the lines: INDIRECT, and only for one way of counting
| Two standard errors | 32^3, two starts | 48^3, one start |
|---|---|---|
| loss rate G = production/S, full | 3.77 +- .19 | 3.73 +- .25 |
| the same, restricted | 2.75 +- .07 | 2.83 +- .10 |
| gap / restricted | .37 +- .08 | .32 +- .10 |
| share: pressure of waves on waves into waves | .25 +- .05 | .28 +- .08 |
| share: carried across y by the same | .01 +- .004 | .02 +- .01 |
| **share: indirect** | **.73 +- .05** | **.70 +- .07** |

Every numerical line is met. With production/S as the loss rate, the dropped pressure, as it acts in the full flow, is about a quarter of the difference; the rest is in terms both models keep, mostly the pressure that answers the mean shear.
Not that giving the dropped term back would close a quarter.

**The other way of counting** ([log](logs/carry_other_count.log.txt), made after the values were seen): count the pressure that answers the mean shear with the supply. The same lines then give "unconverged (would be: pressure)": gap .145 +- .023, shares 1.8 +- .3, .09 +- .03, -.9 +- .3; the finer net says mixed.
**Nothing forces either count.** The choice was missing from my list of choices, and I found it only with the values in hand. So this reading doesn't settle Ada's question. My guess, pressure, fails for the count I had fixed and isn't refuted beyond it.

## The kept terms one by one (the step fixed for this word)
Grouped after the values were seen ([log](logs/carry_kept.log.txt)). Description. Per unit of S, 32^3; 48^3 gives the same picture.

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
| carried by the plane mean | +.003 | 0 | +.003 |

- Of the extra production, 1.02, about .87 is matched by more pressure answering the same shear.
- The dropped terms (.270) are larger than what is left (.145). Streaks and rolls take .139 more from the waves in the restricted flow, about half of .270. Two steady states are compared here, not a response.
- G isn't shown to be the rate at which swirls let go of momentum: no fluid is followed.

## What follows
- No step for a memory, none against it. Nothing to offer version 2.
- Section 8 of [page.md](page.md): the sign it needs holds here, weighted over the whole box: S/production is about a third longer in the restricted flow. Beyond that sign it is neither supported nor refuted.
- **A shares-of-the-loss question is badly posed** unless the count is forced first. I stop it here. What would not depend on the count is giving the restricted model back one dropped term and looking at its mean flow. That shows a cause, but gives no law; it isn't planned.

## Not shown
A cause; anything about walls, other boxes, higher speeds; passing between sizes; other lasting states of the restricted flow; that the dropped terms are unimportant. The finer net's agreement is narrow: read from t = 400 or later, instead of the fixed 200, its one start gives "mixed"; the judge finds no drift apart from scatter. The first minutes' runs, thrown away before the restart, were not read; nobody can check that.

**Replay:** `python programs/carry_read.py R/f32_3,R/f32_4 R/b32_3,R/b32_4 R/f48_5 R/b48_5` with R = `logs/carry_rows` (sums over waves, by `programs/carry_reduce.py`), the same output line by line. `tools/verify_logs.py` doesn't cover these logs. The runs (29 MB) aren't committed. Cost: 3.6 core hours.
