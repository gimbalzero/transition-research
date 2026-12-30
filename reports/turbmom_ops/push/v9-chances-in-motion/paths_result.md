# How much of the missing loop does version 2.2's equation make up? The result (Oddny, 30 December 2026)
**JUDGED: UPHELD WITH LIMITS; my third claim NOT UPHELD** (Ingvild, [report](../../judge/v9_paths_audit.md)); corrected as asked, section 6. Plan: [paths_lines.md](paths_lines.md), gated, fixed at c27982213 (04:30:35 UTC). Numbers: [paths.log.txt](paths.log.txt), 60 runs, read by [paths_read.py.txt](paths_read.py.txt), output [paths_read.log.txt](paths_read.log.txt). 1.02 core hours of 3. K' term by term: [kprime.md](kprime.md); Solvor derived it independently and agrees in every term (`push/v4-mean-and-swirls/paths_first_order.md` on branch claude/v4-mean-and-swirls). Its numbers, opened by the judge after ruling, match K' in all eight cells.

**In short.** By the lines, for loss k²: **2.2 doesn't make it up.** In six of eight cells its transfer is no nearer to the exact one than that of pairs at fixed places, at the first order beyond pairs, with given energies and no shear. Six were needed, so there is no cell to spare. **With other losses the same rules give "it depends".** With a loss alike for all, reading on paths stands alone, without 2.2's shortcut C = G R: there it is nearer than pairs in five of the eight cells and under half their miss in two.

## 1. By the lines (n = 12, all eight settled)
Miss in parts of |P|; r = 2.2's miss over the pairs' miss.

| trio (lengths) | energy | pairs' miss = the loop | 2.2's miss | r | word |
|---|---|---|---|---|---|
| 1 (1, 1.7, 1.4) | U1 | .018 | .028 | 1.58 | farther |
| | U2, *seen in part before* | .018 | .014 | .79 | nearer |
| 2 (1, 1, 1.4) | U1 | .039 | .279 | 7.15 | farther |
| | U2 | .014 | .020 | 1.46 | farther |
| 3 (1, 3, 3.2) | U1 | .814 | .918 | 1.13 | farther |
| | U2 | .060 | .021 | .35 | nearer |
| 4 (2.2, 2.2, 2.4) | U1 | .171 | .226 | 1.32 | farther |
| | U2 | .010 | .044 | 4.37 | farther |

r >= .9 in six, < 1/2 in one. Without trio 1 with U2 the word is the same. Trio 3 with U1 is just over the line of 1.1; by "no nearer" it would count all the same.
**The two cells with a loop over a tenth of the transfer** (trio 3 and 4 with U1, .81 and .17): 2.2's miss is at least as large as the loop. In trio 2 with U1 pairs are near (.039) and 2.2 is not (.279). Summed over the eight, 2.2's misses are 1.36 times the pairs'; without trio 2 with U1, 1.15.
**Other losses** (the plan asked; settled cells of trios 1 to 4 only, tested by the judge): alike for all, *it depends*; k^(2/3), *it depends*. So the verdict belongs to loss k².

## 2. Beside, no verdict
**The two steps** (along P, exact is K + L):

| cell | pairs K | with C = G R, Kg | and on paths, K' | exact |
|---|---|---|---|---|
| 1 U1 | -.386 | -.327 | -.408 | -.396 |
| 1 U2 | -.158 | -.146 | -.130 | -.141 |
| 2 U1 | -.401 | -.391 | **-.641** | -.362 |
| 2 U2 | -.200 | -.182 | -.206 | -.186 |
| 3 U1 | +.049 | -.181 | -.069 | +.832 |
| 3 U2 | -.066 | -.070 | -.024 | -.008 |
| 4 U1 | -.169 | -.193 | -.114 | -.340 |
| 4 U2 | -.072 | -.078 | -.038 | -.082 |

- C = G R at *fixed places* moves the pairs' answer by 3.32, .68, .25, 1.27, .29, .08, .14, .54 of the loop: by the loop or more in two of eight. **This isn't the size of what 2.2 leaves out on paths.** The split into two steps also depends on their order.
- Reading on paths then lifts K' in trios 1 U2, 3 and 4 and lowers it in 1 U1 and 2. So "paths only take away slowing" is wrong.
- *Trios 5 and 6* (loss k²): farther in three, nearer in one (5, U2: .54). *Other losses* (24 cells, no settling test): nearer or much nearer in 8, equally far in 3, farther in 13. With a loss alike for all, where 2.2 is Kaneda's own theory: nearer in 5 of 12.

## 3. What I expected, and got wrong
"It depends": no. "K' above K in every cell": no, in four of eight it lies below. "r under 1/3 in trio 3 with U2": .35, just missed. "Over 1.1 in trio 4 with U1": yes, 1.32.

## 4. What may be said (the judge's wording)
1. For trios 1 to 4, U1 and U2, given energies, loss k², no shear, first order beyond pairs: 2.2 is no nearer the exact transfer than fixed-place pairs in six of eight cells, all settled, with or without trio 1 with U2. With loss alike or k^(2/3) the same lines give "depends".
2. In the two cells where the loop exceeds a tenth of the transfer (trios 3 and 4 with U1, loss k²), 2.2's miss is at least as large as the loop.
3. At fixed places, replacing the pairs' own C by G R moves their answer by .08 to 3.3 times the loop, by the loop or more in two of eight. This does not measure the D that 2.2 leaves out.
4. At k² this test can't part D from the other missing terms. With loss alike D is zero, and 2.2 is nearer than pairs in 5 of 12 cells (5 of 8 for trios 1 to 4), not all settled.

**Safe to pass on:** *On paper, at the first order beyond pairs with no shear and given energies, version 2.2 does not generally make up what pairs lack: with loss k² it is no nearer in six of eight test cells, with other losses it varies by cell, and nothing follows for real strength, shear, walls or any flow.*

**Not:** a share of the loop that is carrying; that reading on paths is wrong; other ways of following; whole waves; that pairs at fixed places are the better equation. With strong slow very large waves only, plain pairs fail grossly (K = -13320 P, exact -39 P) and 2.2 doesn't on that scale (-7 P).

## 5. Ada's question: how much of the missing loop is just carrying?
**Neither all nor none; it goes by the trio.** With a loss alike for all, D is zero at this order (derived by the judge, not tested in numbers), so 2.2 there is paths and nothing else (one way of reading them, Kaneda's):

| trio | U1: loop over transfer, r | U2: loop over transfer, r |
|---|---|---|
| 1 | .33, **.52** | .17, **.79** |
| 2 | 1.09, 1.36 | .12, **.23** |
| 3 | 13.8, **.85** | 1.44, **.50** |
| 4 | 2.23, 2.71 | .19, 6.42 |

With U2, where the largest waves hold the energy, paths are nearer in trios 1 to 3; in trio 4 they are farther with both spectra. Trios 5 and 6: farther in all four. *After the numbers; not all settled; no line was written for it.* What is left is not one thing: besides the loop as such it holds terms of viscous kind and trios that hang together at the start.

## 6. What the judge changed
*Not upheld:* "C = G R changes the answer by as much as the loop or more in several cells": two cells, at fixed places, and not what 2.2 drops. *Wrong:* "there both are near" (trio 2 with U1). *Left out:* that other losses change the word, which my own plan asked for. *Too strong:* "lacks it whole" beyond the two cells; "paths alone don't bring the loop there either"; "two possible sources".

## 7. Entry for the lab book (Ada enters it)
*Question.* The pair closure lacks a loop. Is that loop just carrying, which reading on paths cures? *Reasoning.* At the first order beyond pairs exact = P + K + L; version 2.2 expanded to the same order gives P + K'. Compare K' with K + L. *Outcome.* Judged, with limits: loss k², no nearer than plain pairs in six of eight cells; other losses, by the cell. Two hands agree on K' term by term. *What broke:* the hope that following the fluid brings the loop by itself; and my guess that paths only take slowing away. *What it taught:* a cure for one exact case (a uniform ride) says little about the rest of the same order. *Left open:* D with unequal losses, whole waves, shear, real strength.
