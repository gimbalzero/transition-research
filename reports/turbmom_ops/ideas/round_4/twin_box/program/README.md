# Program for the sign twins (Anneliese, 2026-12-26; no production run yet)

For the judge: read against [plan.md](../plan.md), W1 to W9 included.

| File | What |
|---|---|
| `kernel.c` | the equations, Runge-Kutta, kicks; 16 draws at once, a sign for each trio and draw |
| `twin_box.py` | nets, signs, runs, put-back, go file, sealed records |
| `words.py` | X, Y, intervals, words. Nothing else reads a record |
| `checks.py`, `checks.log` | the plan's checks and more; made-up numbers for `words.py` |
| `seeds.txt` | every run, seed rule, fingerprints of the signs. The program refuses to run if it would write another page |
| `trial.log` | time only |
| `form/` | form 1c, unchanged from commit 6cd3a87, for one check |

`python checks.py` (40 s on 4 cores), `python twin_box.py trial`, `python twin_box.py run --go FILE --out DIR`. Without the go file (hashes of five files, directory, judge's report) nothing runs.

## The plan's checks and where they are in the log
| Plan | Log |
|---|---|
| energy trio by trio; divergence and mirrors; true signs against the committed right-hand side | each net, upright and at tilts -1/2, 0.13, 1/2 |
| squared couplings; form 1c's exchange the same in both twins | squared rates of each trio on each wave; 1c's own program run 12 steps, in shear over a put-back |
| linear motion against the closed solution | "stepping" |
| carrier rings changed: 0 | "guarded signs" |
| sign of a trio over a put-back | all 55 put-backs, both nets |
| renamed twin up to time 2; resume bit for bit | "stepping"; "records" |

**Added:** the signed sum against the plan's equation written out pair by pair; order of the step; energy books; covariance of the kicks; the whole production path without trios against averages moved by the closed solution
(loss, -uv, put-back); equal energies without viscosity, both twins; coverage of the intervals; all words.

**Failed on the way, and why.** (1) Form 1c saw the *guarded* twin after a put-back: guarded signs are tied to box labels, and the plan uses them only without shear. Now checked there; the effect stays in the log as a control.
(2) My reference for the box without shear divided by zero. (3) An inverted test of the go file. (4) My limit for "two sign draws alike" took trios for independent coins; it now tests the coins. No fault in `kernel.c`, `twin_box.py` or `words.py` was behind any of them.

## Open in the plan, with my choice
1. **Side net:** shortest wave = 1, so waves run from 1 to 4 and six are stirred. It gets its own slope runs (W1 says "each net").
2. **Put-back:** step, put-back, then that step's kick on the upright net. No kicked energy is dropped at once.
3. **Averages over all steps:** each step's average by the Runge-Kutta rule, not its end value, which would hold half a kick too much.
4. **Halved step:** 64 guarded draws are 16 sign draws of 4, in B 128 are 32 of 4, compared with the same sign draws at full step. The slope is that of the full step. Noise is new, since no two runs may share a seed.
5. **t interval (W4):** t value times the root of the summed squares, true and slope runs included. "Wider" means the longer interval; it is used whole.
6. **Counts:** by values, without intervals. Equal-energy share computed from the net; it rounds to the plan's 0.88 and 0.92.
7. **Failed step check** at a strength takes it out; with fewer than two left, no mark. **Failed budget** (worst draw, 1%): no mark in that box.
8. **Nets apart by more than 0.05** is asked at the strengths that carry the word: for "matter" those of the pairs, for "small" all that count.
9. **A "matter", B "small":** both told, no joint word.
10. **Budget in B** needs work and loss. They meet only in the kernel's running sum of what each step misses. Total energy never leaves the kernel. `-uv` is the only stress formed.
11. **Resume:** by pieces of 16 draws, each well under a minute; an unfinished piece starts again from the same seeds.

## Worth knowing before the run
- **The tied group is large.** One group holds 260 of 1156 free trios on net 1, 1366 of 4086 on net 2 and **1456 of 2006 on the side net**. Draws are alike by up to 0.31, 0.38 and 0.76, trio by trio. The scatter between draws may be far from Gaussian.
- **Sealed, not encrypted:** mode 0600 outside the checkout. If this machine goes, the records go; hashes and seeds stay, and the same processor type should make them again.
- **Not checked:** other processors; the noise of h and -uv, so whether the 99% intervals can fit inside W5's limits.
