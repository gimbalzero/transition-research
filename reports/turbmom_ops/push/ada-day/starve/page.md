# The smallest flow that lives and whose twin dies (Ada, 1 January 2027; unjudged)
Lines: [lines.md](lines.md) (502cd0e1), pushed before the runs. Box 3:2:1, shear alone, viscosity .04, net 8, (0,0,1) taken out: 280 waves.

## 1. Read: no word, and my guess was wrong
**My own check failed, so the lines give no word.** The exact flow had to give .744 over 90 to 180; it gives **.662 +- .023** (3.2 errors off). The reason is in the output: **the exact flow dies too, slowly.** 13 of 128 draws are gone at t = 180. The .744 was read over 30 to 75; there this run has .72 to .79. I had set a check for a later window than the yardstick's, and wrote "the flow lives there" for what is a long life, not an endless one.

| t | exact flow | twin, random signs | pairs (step .15; at half the step) |
|---|---|---|---|
| 36 | .793 +- .025 | .623 +- .019 | .646; .649 |
| 72 | .717 +- .022 | .419 +- .016 | .432; .435 |
| 108 to 126 | .70 | .268 to .204 | .26 at 120 |
| 144 to 162 | .66 to .62 | .163 to .133 | .18 at 156 |
| 90 to 180 | .662 +- .023 | **.195 +- .015** | |
| dead at 180 | 13 of 128 | **81 of 128** (half step: 41 of 64) | |

Pairs: energy of all but the waves (0,0,n); flow and twin: of all, which differs by half a percent.
- **I expected .7 for the twin. It is .29 +- .03.** By the numbers the second word, "the signs keep it alive", would have fallen on the count of the dead; I don't claim it, since the check in front of it failed.
- **Seen, without a line: pairs starve along the same curve as the twin.** So in this flow nothing points to a second fault of pairs beyond the random signs. (The twin's mean is made of living and dead draws, pairs' isn't; the agreement may be partly luck.)
- Half the step changes neither twin nor pairs.

**What it teaches.** In the large flow random signs cost a fifth of the stress. Here, with the longest wave gone, they cost the life. What keeps this flow going is which way trios push *together*: in loops, which no average of pairs holds.

## 2. Next: which trios' signs?
[lines_which.md](lines_which.md).
