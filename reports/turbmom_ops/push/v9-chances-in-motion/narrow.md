# Does the narrow ladder reach the truth? (Oddny, 29 December 2026)
**JUDGED: UPHELD WITH LIMITS (Gyda, [report](../../judge/v9_narrow_ladder_audit.md), whose wordings bind). The verdict stands: can't tell at R = 8 and at R = 32.**
- **May be said.** On these two *nested* ring families, windows of 6 at rungs 11 and 12 are .9 to 5.5% from random-path energies at R = 8 and 4.4 to 11.1% at R = 32 on the 1 F ruler, against 41 to 85% for "all equal". Numbers near 1% are at the truth's own noise. At k = 6 the miss was still changing at the last rungs.
- **Wrong here: "R = 8 missed by half a point".** It failed twice: *four* cells above 5% (n = 10 at M = 12, 14 at 11 and 12, 20 at 11; one wave of the first draw), and the lines' growth condition, which I overlooked: second draw, M = 12, .9 to 3.0 is 2.1 points where 1.5 was allowed.
- **Wrong here: "each length is a new draw".** The program takes the couplings trio by trio from one seed, so the rings of 14 and 20 *contain* the ring of 10 but for the seam. They aren't three tests, and the change with length isn't luck. (The same holds for the rings in [local.md](local.md).)
- **Struck: "part of what is left is rungs not yet taken".** A miss that falls from rung to rung doesn't show that. *The judge took the ring of 10 further (screen-grade):* k = 4 settles about 7% off at R = 8 and about 14% off at R = 32 in the second draw, and k = 5 seems to head for about 3.4% there. **Too narrow a window settles to a wrong answer.** Where k = 6 ends isn't known.
- In the first draw at M = 11, k = 4 is nearer than k = 6 at both R.

**SCREEN.** Lines: [narrow_lines.md](narrow_lines.md), pushed at 0c33d5f before the program. `narrow.py.txt`; `narrow.log.txt` (72 cuts, all count); truths `narrow_truth.log.txt`. *Four of the twelve truths (14/32/22, 14/8/21, 14/8/22, 20/32/22 as n/R/seed) were noisier than 1% at 6000 paths and were redone with 16000; the first set is kept.* Control: at n = 10 the old program's numbers to 2e-8 (`narrow_check`).

**By the lines: can't tell, at R = 8 and at R = 32.** No other row applies.
- *R = 8 misses "reaches the truth" narrowly:* 5.45% at n = 10, M = 12, and at n = 20, M = 11, first draw, where the line is 5%. The line stays.
- *R = 32:* 4.4 to 11.1%. "Doesn't reach it" needs over 10% in both draws at n = 20; it is 10.8 and 7.5%.
- "Width isn't what holds it back" needs both draws at n = 20; in the second draw k = 6 is nearer than k = 4 on both rungs, at both R.

**Worst energy miss in %, window k = 6, M = 11 / 12**

| R | draw | ruler | n = 10 | n = 14 | n = 20 | "all equal" at n = 20 |
|---|---|---|---|---|---|---|
| 8 | 21 | **1 F, counts** | 4.7 / 5.5 | 5.3 / 5.0 | 5.5 / 5.0 | 85 |
| 8 | 22 | **1 F** | 2.5 / .9 | 3.0 / 1.7 | 3.7 / 3.0 | 68 |
| 32 | 21 | **1 F** | 8.5 / 11.1 | 9.6 / 10.2 | 9.7 / 10.8 | 67 |
| 32 | 22 | **1 F** | 5.6 / 4.4 | 7.2 / 5.1 | 6.5 / 7.5 | 50 |
| 8 | 21 | .6 F | 2.0 / 1.6 | 2.5 / 1.2 | 2.6 / 1.1 | |
| 8 | 22 | .6 F | 1.6 / 1.0 | 1.8 / 1.1 | 2.2 / 1.6 | |
| 32 | 21 | .6 F | 5.3 / 4.4 | 6.4 / 3.6 | 6.3 / 3.9 | |
| 32 | 22 | .6 F | 3.6 / .9 | 4.3 / 1.5 | 4.2 / 1.8 | |

**Narrower windows, n = 20, M = 11 / 12, ruler 1 F** (.6 F in brackets)

| | k = 4 | k = 5 | k = 6 |
|---|---|---|---|
| R = 8, draw 21 | 4.5 / 8.0 (3.7 / 5.6) | 5.4 / 5.3 (2.4 / 2.6) | 5.5 / 5.0 (2.6 / 1.1) |
| R = 8, draw 22 | 6.5 / 7.9 (6.9 / 7.0) | 2.9 / 4.8 (2.5 / 2.9) | 3.7 / 3.0 (2.2 / 1.6) |
| R = 32, draw 21 | 7.9 / 16.1 (7.8 / 13.0) | 8.6 / 11.1 (5.1 / 5.0) | 9.7 / 10.8 (6.3 / 3.9) |
| R = 32, draw 22 | 12.6 / 16.7 (14.1 / 15.3) | 6.4 / 11.0 (5.3 / 7.7) | 6.5 / 7.5 (4.2 / 1.8) |

**What can be seen**
- At k = 6 the miss falls from M = 7 to 9 to 11 and from 8 to 10 to 12 in 24 and 21 of the 24 rows; at the last rungs it is still moving (own step over two rungs 1.2 to 3.8% on 1 F). *So part of what is left is rungs not yet taken.*
- k = 4 is too narrow: its miss stops falling, or rises on odd rungs, in the second draw.
- From n = 10 to 20 the miss on 1 F changes by -.5 to +3.1 points. Each length is a new draw, so this mixes length with luck.
- *Size:* n = 20, M = 12, k = 6 keeps 247,521 functions; the whole ladder would have 225,792,840.
- My guess (reaches at 8, can't tell at 32) was wrong at 8, by the line.

**Limits.** A ring, four partners a wave, equal losses, stirring 4 to 1, two draws, energies only. No chance is kept positive. The better ruler looks better, but nothing forces it. Nothing here is about a flow.
**Next.** A net where a wave meets more partners at the same exchange felt, windows beside "at most s waves, anywhere". That decides whether narrowness can matter beyond a ring.

## Lab book entry: the narrow ladder against the truth (Oddny, version 9, 29 December 2026)
**Question.** Cut to windows of neighbours, does the ladder come to the true energies on rings too long for the whole ladder?
**Reasoning.** The law for functions in windows of k; unknowns 1 + n C(M+k-1, k). Held against random paths.
**Outcome.** At k = 6, M = 11 and 12, up to 20 waves: .9 to 5.5% at R = 8, 4.4 to 11.1% at R = 32, on the ruler that counts; "all equal" is off by 41 to 85%. Can't tell, by the lines.
**Label.** SCREEN; with a judge.
**What broke.** Nothing; the pass was missed at R = 8 by half a point.
**What it taught.** Width and rung are two limits that can be moved apart on a ring; too narrow a window shows as a miss that stops falling with the rung.
