# Round 2: Drusilla's test of the repair F4 on new nets (26 December, form fixed in commit 61f9f7d)
The examiner's report with its words and numbers; the lead left out file paths and added the last section. How the lines apply to F4 was written, dated and hashed at 10:38:59 UTC (`applying_round_2.md`), before any new net was solved or F4 was run. Exact answers finished 11:49:23 UTC; F4 ran after that. `../lines.md` unchanged. Logs, answers, programs: `round_2_CLOSED/` (closed to whoever grows a form).

**Answer.** (1) **F4: form dead, on two lines.** On the larger nets at a third of the memory it beats the bar on only 3 of 6 (E1). In time, its own four-swirl averages become impossible (B1). The author's own kill line is triggered too. (2) **F4 has the best twin gaps of all forms** (26 of 26 and 33 of 33 signs right, the only form to pass A2), but its *level* is worse than F3's: W median 0.070 and 0.099 against 0.025 and 0.047. (3) **F3's narrow kill on its ratio sits right on the line.** New nets alone: no kill at 1/2 (10 of 26), kill at 1/3 (17 of 33). Pooled with round 1: 28 of 61, no; 39 of 73, yes. A kill at either strength counts, so the word stays, but it isn't firm. (4) **F3's score repeats:** W median on 111 and 110 nets 0.028 and 0.043. (5) **At strong pushing F4 doesn't go to equal energies** but to the rest state that keeps energy *and* helicity.

## Exact answers and controls
Six swirls (seeds 2061 to 2120): 57 of 60 settled at each strength, 53 with enough exchange, 26 and 33 counted. Larger nets (2105 to 2108, 2203, 2204): 5 of 6 counted at both strengths, so E2 can be tested this time. Second route (other seeds, half the step; 22 six-swirl answers, 2 larger nets): ln h and d apart by at most 0.0023. Edwards and direct interaction blind to the sign, as they must be; floor rule holds on all 150 answers; rest states: must-fail 1.0, must-hold 8e-15; other controls carry over. Bar: direct interaction again (W median 0.106; 0.117). The examiner's own program for F4, written from the answer page, agrees with the author's script to 1e-12.

## New nets ("1/2; 1/3")
| Line | F4 | F3 | F1 |
|---|---|---|---|
| A0 | 0.999 to 1.001: **pass** | 0.999 to 1.000: **pass** | 1.000: **pass** |
| A1 sign right | 26/26; 33/33: **pass** | 25/26; 31/33: **pass** | 25/26; 30/33: **pass** |
| A2 error at most d/2 | 23/26; 28/33: **pass** | 17/26; 17/33: **between** | 6/26; 11/33 |
| A2 error at least d | 0; 0 | 1; 2 | 8; 14: **between** |
| A3 W < d/2, of 53 | 7; 3 | 14; 19 | 0; 0 |
| A3 not below bar, of 53 | 3; 5: **between** | 1; 1: **between** | 47; 51: **kill** |
| **W median** | **0.070; 0.099** | **0.025; 0.047** | **0.249; 0.378** |
| **W 90% mark** | **0.148; 0.187** | **0.084; 0.106** | **0.455; 0.631** |
| E1 below bar, of 6 | 1/2: 4 (**between**); 1/3: 3: **kill** | 6; 6: **pass** | 0; 0: **kill** |
| E2 | all right, largest error 0.22 d: **pass** | all right, largest 0.46 d: **pass** | 1/2 **pass**; 1/3: 3 of 5 fail: **kill** |
| E3 | 0.81; 0.71: **pass** | 0.46; 0.40: **pass** | 0.82; 0.96: **pass** |
| G1, 10; 25 numbers | below on 100%; 83% and 89%: **pass** | 100%; 87% and 96%: **pass** | 100% and 55%; at most 2%: **no decision** |
| F1-line, ratio up; down | 10, 11 of 26; 14, 16 of 33: **no kill** | 10, 10 of 26; 17, 17 of 33: **kill** at 1/3 | no choice |
| F1-line, weights | 0 nets: **no kill** | - | - |
| F1-line, units and labels | 7e-16: **pass** | round 1 | round 1 |
| B1 | energies: none negative; steady: none broken in 1521; **in time broken: kill** | round 1 | round 1 |
| B2, C1, C2 | kept; 9e-15; 1e-16: **pass** | round 1 | round 1 |
| D1 | h and E move at most 0.04%, one small T by 3.4%: **no decision** | round 1 | round 1 |
| G2 | **parked, too dear** (author's word, not recounted) | parked | parked |

- **E1, a correction to the bar.** Its time step matters more on larger nets (up to 0.011 in W), so it was taken to step zero. At 1/2 that turns 5 of 6 into 4 of 6. At 1/3 it stays 3 of 6 and gets clearer: F4 is above the bar by 0.031, 0.013 and 0.014, errors of the exact answer near 0.0005. Round 1's words on E1 don't change.
- **F4's ratio** at 1/3, down, is 16 against a line of 16.5: as narrow as F3's kill, on the other side.

## What killed F4, and what it reaches
**E1.** The level is 8 to 9% too high on average. *Assumption that broke:* rungs alike; it makes four-swirl states die too fast. The author named it as the weakest point.
**B1 in time.** 2200 tries, 171 not finished. The form's four-swirl averages break a bound that had held earlier in the run: T² in 485 runs, four-swirl products in 439, negative x²y² in 331; it stays at a tolerance 100 times finer. Of 306 runs with all swirls fed, none empty and all bounds kept at the start, 44 break later; started with T = 0, 92 of 557. *Assumption that broke:* four-swirl averages follow E and T at once. Energies are safe, as proved; in the steady state nothing breaks. If only energies are asked of a form in time, F4 passes B1 and still falls on E1.
**D1.** The slow swirl's presence counts, not its energy: "which four-swirl states count" is a choice with a small effect.
**Reach.** The form only. **The idea stays parked.** F1, F3 and F4 are variants of one construction and don't fail for one shared reason: F1 is too low, F3 has a chosen number, F4 is too high. Missing: a derived loss for four-swirl states, and a rule in time for them. Worth another look if both come from one derivation.

## The author's predictions
| Prediction | Came true? |
|---|---|
| (a) F1 < F3 < F4 in h | yes, on 60 of 60 nets at both strengths; F4 over F3 by 6.1% and 5.1% |
| (b) twin sign as good as F3's | yes, better |
| (c) all fed nets go to equal energies, as 1/c; medians 0.58 and 0.71 | **no.** Distance to equal energies still 0.67 at 1000 scales; medians 0.53 and 0.80 |
| (d) one swirl fed: F4 not better where F3 is too high | yes, on 3 of 4 such nets |
| Own kill: larger median miss than F3's at both strengths | **triggered** |

**On (c), 30 nets.** With spins each trio also conserves helicity. The end state is E = 1/(p + q m), fixed by both balances; the distance to it falls with median power -0.97, and h is at 0.997 of its end value at 1000 scales. The 1/c law is right, the end state was wrong.

## Side check: 10 scales, one swirl fed, seeds 2061 to 2068 (no line)
Median W: F1 0.31, F3 0.21, F4 0.20, direct interaction 0.18 (6 nets). F3's lead is gone there, as in round 1; single nets miss by up to 0.5 in ln h.

## What surprised the examiner
- F4 gets the *difference* between twins nearly right and the *level* wrong; F3 the other way round. On these nets sign and level are two separate problems.
- F4 is closer to exact than F3 on only 3 of 53 nets. Moving the weights does nothing (0.1% in h); the ratio does all the work.

## Not checked
F4's choices without a number; whether its steady state is unique; the 171 unfinished runs; the author's loss-free nets; cost; anything in a fluid. The larger search nets reuse round 1's shapes with new draws.

## Checked by the lead
Recount with the authors' own scripts on the stored exact answers (`lead_recount2.py.txt`): A1, A2 and the medians of W for F1, F3 and F4 are the same at both strengths, and so is W of F3 and F4 on all six larger nets. F4's error there agrees with the examiner's to four decimals; the bar was not recomputed. Not rerun by the lead: the search in time, the predictions, the slow swirl. This round was audited afterwards: upheld with limits. Where the audit corrects a sentence here (above all the end state on helicity, which holds for F4 and not for the exact net), the wording in `../report.md` counts.
