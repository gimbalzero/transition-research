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
| `step_check_power.py`, `.log` | made-up numbers: how often a program without step error passes W5 |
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
4. **Halved step:** 512 guarded draws are 16 sign draws of 32, in B 512 are 32 of 16 (C1), compared with the same sign draws at full step. The slope is that of the full step. Noise is new, since no two runs may share a seed.
5. **t interval (W4):** t value times the root of the summed squares, true and slope runs included. "Wider" means the longer interval; it is used whole.
6. **Counts:** by values, without intervals. Equal-energy share computed from the net; it rounds to the plan's 0.88 and 0.92.
7. **Failed step check** at a strength takes it out; with fewer than two left, no mark; "small" can't be said by A then (C2). **Failed budget** (worst draw, 1%): no mark in that box.
8. **Nets apart by more than 0.05** is asked at the strengths that carry the word: for "matter" those of the pairs, for "small" all that count.
9. **A "matter", B "small":** both told, no joint word.
10. **Budget in B** needs work and loss, so the kernel's running sum of what each step misses holds total energy and S(-uv) at once. By its letter W8 forbids that; I see no budget without it. A record keeps window averages only
   (A: h; B: -uv, viscous and put-back loss), the finished budget ratio and the power put in, and still gives energy away (corrected by the judge):
   the scatter of the power put in over draws tells the stirred energy, and it lies beside -uv. Only the sealing protects it: **nobody opens or summarises a record except through `words.report`.**
11. **Resume:** by pieces of 16 draws, each well under a minute; an unfinished piece starts again from the same seeds.

12. **Sign coins** hang on net and labels, so the two nets' draws are independent.

## The judge's word
**Cleared with conditions** (Casilda, on ec736ca; `judge/twin_box_program_gate.md` on the coordinator's branch at 62a821b). In since, as its code lines say: C1, 512 draws in runs 5 to 12, 32 to 35, 44 and 45; C2, a counting strength
with a failed step check keeps A from "small"; C3, B's budget as pass or FAIL without its size. Nothing else in the program changed. One production run, nothing rerun.

## What the judge was asked to rule on (before C1 to C3)
1. **W5 in A may fail through noise alone**, and at Re 8 that voids A. Found by Percival, repeated in `step_check_power.log` (no step error put in):

   | Halved draws, true and guarded each | slope 0.4, scatter of h per draw 2%; 2.5%; 3% | slope 0.3, same |
   |---|---|---|
   | 64 (the plan) | 0.89; 0.60; 0.14 | 0.43; 0.02; 0 |
   | 256 | 1.00; 1.00; 0.88 | 0.99; 0.73; 0.39 |
   | 512, and 512 at full step too | 1.00; 1.00; 1.00 | 1.00; 1.00; 0.98 |

   The scatter with trios on is unknown and I haven't looked. Without trios Percival found 3.3% for the loss; the gate's slope at Re 8 is 0.40 and 0.36. **I propose 512 draws in each of the four halved runs, and 512 for the true, 0.8, 1.25 and guarded
   runs of A on net 1 at Re 8 and 16; limits and words unchanged.** It costs minutes. No flow number has been seen. Allowed as C1, B included.
2. Choice 10. 3. Choice 7: "small" from the strengths left after one is taken out. 4. Choice 8: strict when both pairs carry and only Re 16 differs.
5. The report prints "-uv above 0 (W2): pass or FAIL" as a check, a sign and no size.

## Second pair of eyes (Percival, on commit 750237b)
Wrote their own slow box from the plan. States agree to 4e-16 to 8e-16 in six cases: A and B, net 1, 2 and side, plain, guarded and true, through a put-back, coupling 0.8 and 1.25, step halved. Their first comparison in B missed (2e-2):
a tie between two kick axes was decided by rounding, and their list held flat trios. No fault in equations, signs, put-back or words.
**Changed since:** ties between axes no longer hang on rounding; the power line prints pass or fail (its scatter gave the energy away, against W8); records as in choice 10, with a hash of their numbers, bound to compiler and processor;
coins by net (all sign tables are new; no run had used the old ones); a budget that isn't a number fails. Percival hasn't read the changes.

## Worth knowing before the run
- **Tied groups are large:** 260 of 1156 free trios on net 1, 1366 of 4086 on net 2, 1456 of 2006 on the side net. Scatter between draws may be far from Gaussian.
- **The checks step the flow with trios on:** short pieces, and in "records" three batches of 16 draws over their whole windows. Nothing of it is read or printed, and it is deleted.
- **Sealed, not encrypted:** mode 0600 outside the checkout. If this machine goes, the records go; hashes and seeds stay.
- **Not checked:** other processors; the noise of h and -uv; whether 20 time units is a long enough start at Re 16 (without trios the slowest waves still hold 8% of it).
