# Plan: section 16, far partners, on the stirred solver (Thordis; for a judge; nothing of the run has been made)
**What runs.** `far.py.txt --run`: the parked solver `stress.py.txt`, one step (the trio memory time) in C (`theta.c.txt`; same sum, 2e-14). Viscosity .02, .004, .0008; largest wave 64, 256, 512; one process each. B = factor on the class's exchange, F = on its part of the forgetting rates, A = both; e = ±.1.

| Set | bins/octave | cell split | age points/decade | top |
|---|---|---|---|---|
| base | 4 | 2 | 40 | as above |
| cells / bins / step / top | 4 / 6 / 4 / 4 | 3 / 2 / 2 / 2 | 40 / 40 / 80 / 40 | x1.41 for top |

**Range rule, per viscosity, before the sets:** lower end 1/8, halved until x of B and of F of the class above 10 both move by under .005 (at most 1/256; else no word). All sets then use that end.
**Cost.** Timed at .0008: 15 s a solve, 31 s once a grid. 32 solves a set and viscosity; larger sets scaled by cell count: **about 3.5 to 4 core hours, an estimate**; the script stops at 5. About 1.5 h by the clock.
**Checks (script).** Every solve: residual under 1e-8, exchange adds to zero to 1e-12. Total A = -1 + m to 1e-4. B+F-A and class sum within .01 of a total. If one fails, no s of a class is printed.
**Tested** on class 4-10 at .02 (`far_test.log.txt`): the rule stops at 1/32 (x of B .1405, .1538, .1539 at 1/8, 1/16, 1/32); totals A -.660, B -1.280, F +.620. Words on seven made-up cases (`far_words.log.txt`).

## Is F empty here? No, but it is narrow
The memory is round, so F only changes how fast the **round** swirls forget because of the class's trios, and through that everyone's trio memory. It can't touch how the lopsided part is forgotten, or shear inside the memory. It isn't zero (class 4-10: x .13). So "F doesn't count" would mean: the far trios' share of the forgetting *rate* hardly matters to the stress.

## Fairness of the lines; proposed beside them, not in their place
1. **"Far partners" are mostly not "larger carriers" here.** Stress sits near the stirred size, and nothing much larger has energy: its far trios have far *smaller* members. So "don't count, F" shouldn't drop round two's question. *Proposed:* say so beside the word; if wanted, print F split by whether the forgetting wave is the short one of the trio (about ten lines, not written).
2. **The grid may decide.** A far member can be narrower than a bin. The shares in section 16 (.044, .111) came from the earlier grid (one bin per transfer), and the share above 10 then moved from .09 to .15 between 4 and 8 bins. The lopsided operator, against a direct integral, is off by up to 14% at base and 4% at 8 bins, split 2 (`check_far.log.txt`). *Proposed:* if x moves by more than .01 the word is "no word", as written; don't widen it afterwards.
3. "Count ... not smaller than at the next" can fail by rounding of a settled value. *Proposed:* not smaller by more than .005.
4. One stirring shape (k^4 exp(-2k²)) sets where the stress sits. Said beside any word.

## What each outcome may claim
As section 16, for this closure, this stirring, weak shear, no walls, memory without shear in it. B and F are derivatives of the closure's equations, not the answer of a possible flow.
