# No joined part beyond s waves, tried once (Oddny, 29 December 2026)
**SCREEN, exploration, one hand, unjudged.** Lines: [joined_lines.md](joined_lines.md), pushed at 47b84ad before the program. In essence Montgomery's closure of 1976, not ours. `joined.py.txt`, `joined.log.txt` (32 runs, 160 solves), `joined_rows.log.txt`, `joined_truth.log.txt` (all within the .5% gate). *One time limit of mine cut the truth runs short; they were finished, none was dropped. One cell (base, R = 8, draw 1, s = 3, .6 F) was looked at before the rest had run; nothing was changed after it.*
**Controls met:** s = 6 is the whole ladder to 2e-15; two trios that don't meet stay exact; energy law to 3e-15.

**By the lines: dropped as a road.** To go on, s = 3 had to be nearer than pairs in *both* cases at R = 8 with one answer. In those cells the two rulers still differ by over 1% at rungs 9 and 10 (base draw 1; *both*, both draws), and the lines say that then nothing else is read. **So it is dropped because it wasn't shown, not because it failed.**

| s = 3 | rulers apart at M = 9, 10 | read? | worst miss at M = 10, worse ruler | pairs |
|---|---|---|---|---|
| base, R = 2 | .5, .3 / .1, .1 % | **settled** | 2.0 / .8 % | 6.8 / 5.2 |
| base, R = 8 | 2.6, 1.7 / 1.3, .6 | draw 2 only | (6.2) / 2.8 | 6.9 / 6.2 |
| both, R = 2 | 6.3, 6.2 / 6.6, 2.5 | no | (5.1 / 7.7) | 20.3 / 34.9 |
| both, R = 8 | 6.9, 9.5 / 11.0, 8.3 | no | (10.8 / 15.7) | 15.6 / 26.7 |

*(Two draws; in brackets: may not be read.)* s = 4, shown and deciding nothing: settled only at base, R = 2 (1.2 / .5%).

**Every row that applies**
- "Falls": **nowhere.** 160 of 160 solves have an answer from both starts, and no energy is negative (least .51).
- "More than one answer": **nowhere.** The two starts agree to every printed digit.
- "Rungs haven't settled": base R = 8 draw 1 and all four *both* cells at s = 3; all but the two base cells at R = 2 for s = 4.
- "Nearer than pairs" by a third or more in both draws: **base, R = 2,** s = 3 and s = 4. At base, R = 8 only one draw may be read.
- My guess (no settled answer at R = 8 in *both*) was wrong in what I meant: I expected the solve to fail, and it didn't.

**What it says beyond the lines.** The form is better behaved than the warnings from print led me to expect, on these nets. What stopped the reading is the *rungs*, that is how the three-wave functions are held in a program, not the form. The dials found by the judge stand: what counts as one wave, and why three or four.

## Lab book entry: no joined part beyond s waves (Oddny, version 9, 29 December 2026)
**Question.** Does the ruler-free closure have one possible answer, and is it nearer the truth than pairs?
**Reasoning.** Exact laws for groups of up to s waves; larger groups from the vanishing joined part; solved in Hermite functions from two starts.
**Outcome.** One answer everywhere, energies positive. Nearer than pairs where it may be read (base, R = 2). In the cells that decide, rungs hadn't settled by 10.
**Label.** SCREEN, unjudged. Dropped by its lines as not shown.
**What broke.** My expectation that it would have no answer at stronger exchange.
**What it taught.** Settle the numerical limit first, then write the line that needs it: the deciding cells were the very ones I knew to settle slowly.
