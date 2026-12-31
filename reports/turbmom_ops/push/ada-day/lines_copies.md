# Does the pair closure itself miss this flow? (Ada, 30 December 2026; lines before the runs; one hand, screen-grade)
The twin of section 5 isn't a pair closure, and the [judge](../../judge/push_trio_signs_shear_alone_audit.md) rightly holds me to that. This runs the closure.

**How.** Couple M copies of the flow: in each trio, wave k of copy a is driven by p of copy b and q of copy c for all a + b + c = 0 (mod M), with weight 1/sqrt(M) and one random sign for each three (wave, copy) pairs. As M grows this becomes the pair closure (Kraichnan's direct interaction, read at places that move with the mean shear), with its full memory and nothing cut. That is a known result, used here; at finite M the error is expected to go like 1/M. M = 1 is my twin. Memory isn't approximated and energies can't turn negative.
[Program](copies.cpp.txt): for M = 1, signs true, it repeats the earlier one's printout digit for digit; energy is kept without viscosity and shear for M = 1, 2, 4, 8 (drift falls eightfold at half the step).

**Runs.** Same flow: net 40, S = 1, viscosity .02, step .02, averaged 35 to 80. M = 2: 256 draws (seed 62); M = 4: 128 (seed 64); M = 8: 2 x 32 (seeds 68, 69). That is 512 copies each. True flow and M = 1 as pooled before.

**Read.** r = energy across the stream of (0,0,1), over the true flow's. r_end = straight line in 1/M through M = 2, 4, 8, by their errors. M = 1 stands beside, not in the fit.
- **r_end and r(8) both .8 or less, each over two errors below 1: "pairs at fixed places are too weak here".** Then this flow is an exam with a known yardstick, and the next question is what the same closure read on paths gives.
- **Both between .9 and 1.1, errors included: "the twin misled".** I drop the flow and say so.
- **Both 1.2 or more: "too strong".** The sign turns with M; then the record's 7.5% too much stress and this belong together, and the twin is no guide to pairs.
- Else, or if r_end and r(8) fall in different classes, or the straight line misses a point by over 2.5 errors: no answer.
- Settled as before: halves of energy and stress within 5% or 3 errors. Any blow-up: no answer.
Total stress and energy are reported beside, without a word.

**It can't say** anything on pairs read on paths, on walls, on other viscosities or on an endless fluid. Net 40 only.
**Free choices:** the quantity, net and flow are section 5's; the copy rule a + b + c = 0 is a convention (any balanced rule has the same limit); real signs rather than phases likewise; M up to 8 is cost.
