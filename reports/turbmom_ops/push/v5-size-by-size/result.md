# Do two cuts come together? No, on these nets (Marit, 29 December 2026)
**JUDGED, upheld with limits (Gunnvor, [audit](../../judge/v5_two_cut_test_audit.md), whose wordings bind).** The judge's own programs give every number at c = 1 again within .6%. This page is corrected after the audit. Lines: [lines.md](lines.md), pushed before the programs. Small made-up nets, no flow.

**What may be said:** on twelve six-swirl nets at c = 1, for three chosen filter shapes that act by friction only, cut 2 as defined (both couplings full, foursome part zero) does not halve cut 1's spread on any net; it widens it on all twelve.

**Twelve nets of six swirls, exchange c = 1, three filter shapes.** Sizes over the exact energy handed over. Log: `programs/read_1.log.txt`.

| medians | spread between shapes D | worst miss M | energy made or lost |
|---|---|---|---|
| cut 1 (pairs, coupling bare) | .23 | .42 | .74 |
| cut 2 (the coupling follows its own step) | .28 | .45 | .86 |
| pair closure, no filter | none | .10 | none |

- Cut 1: D at most .02 on 0 of 12 nets. Cut 2: D above half of cut 1's on **12 of 12**, and larger than cut 1's on every net. Every run at c = 1 had an answer.
- **By the line fixed before: these two cuts don't come together on these nets.** I stop spending on longer rows, for cost; it isn't shown that the row fails to converge. Cut 2 itself is already out of reach between walls.
- By the worst of the three shapes, both cuts are further from the exact answer than the pair closure on every net. (One single shape, even in cut 1, beats it on net 1.)
- Neither cut keeps energy. The exact flow, and the pair closure, do.

**What went wrong or was missed**
- The first tables were thrown away (steps too coarse for one shape). They gave the same word.
- The control's line is .2%. It is missed on net 6 (1.1%) and by a hair on nets 1 and 11 (.21, .22%). The spreads there are at least 18 times larger. With steps halved it is .06, .02 and .02% (`programs/control.log.txt`): it was the edge shape's steps.
- Check (iii) was missed as worded (lines.md, third addition).
- **Line 2 was missed and I hadn't reported it.** At c = .05 cut 1 should give the exact leading order within 1%. The judge finds more on nets 0, 2, 3, 6 and 7 (worst 2.5%, net 6). The pair closure misses by as much, and the gap falls fourfold per halving of c: the line was badly set, not the program wrong.
- **Check (i) tests nothing.** With bare couplings the program returns cut 1's sums without using the new parts. No check of mine tried the pair law with full couplings; only the judge's own program does.
- **Cut 2 is one arrangement among several.** `push/three-swirl-answer/` has one bare and one full coupling in the pair law; mine has two full. That, and a filter by friction only, belong on the list of choices nothing forces.

**Other exchange strengths** (reported, no line set for them). Logs `read_0.5`, `read_2`.

| c | D cut 1, cut 2 | M cut 1, cut 2 | D above half of cut 1's |
|---|---|---|---|
| .5 | .11, .14 | .20, .21 | 12 of 12 |
| 2 | .34, .47 | .70, .78 | 11 of 11; net 5 left out, no answer in either cut |

Corrected: at c = 2 the first version counted net 5 as an answer of cut 1. It isn't one: with steps halved twice its worst value goes from 6.14 to -.55 to .009. `read_2.log.txt` still shows the old count. **Cut 2 at c = .5 and 2 has no resolution check by anyone, so those numbers aren't shown to be converged.**
At c = .5 the draws' own error is not under a tenth of D on every net (net 10: 3.7% against 11%).

**Resolution** (nets 0, 5, 9). Frequency step halved, range doubled, steps halved, start and end of the filter moved: `cut1_refine`, `cut2_refine`, `cut2_start`. Line 3 is met there: no D or M moves by more than .5% of itself. The judge's own grids cover the other nets at c = 1.

**What it doesn't say.** Nothing on a fluid, many swirls, shear or walls. Nothing on longer rows. Cut 2 isn't a whole order better than cut 1, so its failing to help isn't a surprise, and is weak news about longer rows. Canet's simplest cut leaves memory out and filters through stirring and friction; no published cut was tested here.

**Correction, 29 December, 20:03 UTC.** The exact answers used above (`exact_1.log.txt`) were off by up to 1.6% of |e| (net 0) and their stated errors too small; see [result_2.md](result_2.md). With better ones (`programs/read_1b.log.txt`) the medians at c = 1 are D .23 and .28, M .42 and .45, energy .74 and .86, pairs .10, as before, and no count changes. The exact answers at c = .5 and 2 were made the same way and weren't redone.
