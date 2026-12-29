# Does an average need only the waves near it? (Oddny, 29 December 2026; Gudny's candidate 3)
**SCREEN, one hand, unjudged.** Lines: [local_lines.md](local_lines.md), pushed at 209b06c before the program. `local.py.txt`, `local.log.txt`: 72 rows, all counted below.

**k***, least window from which the answer stays within 2% of the *whole ladder at the same rung*. Ring of n waves; n = 8, 10, 12, first draw / second draw.

| R | ruler | M = 6 | M = 7 |
|---|---|---|---|
| 2 | .6 F | 4 4 4 / 4 5 5 | 4 4 4 / 5 5 5 |
| 2 | 1 F | 4 4 4 / 4 5 5 | 5 5 5 / 5 5 5 |
| 8 | .6 F | 5 5 4 / 5 5 7 | 5 6 6 / 6 6 6 |
| 8 | 1 F | 5 5 5 / 6 6 7 | 5 5 6 / 6 6 6 |
| 32 | .6 F | 5 5 7 / 6 7 7 | 5 6 6 / 6 6 6 |
| 32 | 1 F | 6 5 7 / 6 7 7 | 5 6 6 / 6 6 6 |

**Every row that applies**
- **R = 2: local** on this net (k* at most 5, moves by at most 1).
- **R = 8 and R = 32: can't tell.** k* reaches 7 at n = 12, M = 6, and moves by 2 there. "Not local" (k* = 10) doesn't apply anywhere.
- **Width grows with exchange,** the lines' own row: from R = 2 to 32 k* rises by 3 at M = 6, first draw, n = 12; elsewhere by 1 or 2.
- My guess (local at 2 and 8, can't tell at 32) was wrong at 8.

**What must be read with it**
- *The trap named in the lines may be open:* k* sits near M. If width follows the rung, nothing is gained. Not settled here: M = 6 and 7 are too close.
- *Little is saved at n = 12:* at k = 7, M = 6 the cut keeps 9415 of 18564 functions.
- *Near the ladder isn't near the truth.* At R = 32 the whole ladder's own first energy is 2.79 at M = 6 and 2.48 at M = 7 (first draw, 1 F).
- A ring with three neighbours a wave is as kind to this idea as a net can be. Real waves aren't so.

---
# Follow-up lines: does the width follow the rung? (pushed before the run)
Ring, n = 10, seeds 21 and 22, R = 8 and 32, both rulers, M = 5 to 9, k = 3 to 9; k* as before (2%, against the whole ladder at the same M). Odd (5, 7, 9) and even (6, 8) rungs are read apart.

| Outcome, for each R by itself; every row that applies is reported | Verdict |
|---|---|
| k* at M = 9 less k* at M = 5 is at most 1, and at 8 less 6 at most 1, both draws, both rulers | width doesn't follow the rung, as far as M = 9 |
| k*(9) - k*(5) >= 3 in both draws on some ruler | width follows the rung: nothing is gained by cutting it |
| else | can't tell |

*Ceiling:* the ring has 10 waves, so k* can't show more than 9; a k* of 8 or 9 is also said as "nearly the whole net". **My guess:** can't tell or follows. **What it decides:** "follows" ends locality on the ladder as a way to save cost, and I say so to Ada; "doesn't follow" goes to a judge.
