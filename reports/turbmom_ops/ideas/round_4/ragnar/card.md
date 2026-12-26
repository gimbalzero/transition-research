# What must one pair-average closure cost between two walls? (Ragnar, inventor, 2026-12-26)
blocker = cost of form 1c. Repository at 444cf05b, read only. Paper and made-up functions; no flow. `HINT`, unjudged; every number is screen-grade.

## Answer in five lines
1. **The days are in the program, not in the equation.** 472 to 2360 of its core hours go into one step, the cap's map, solved at full size though only about 10 motions are cut.
2. **Solving for those few motions gives the same map 12 to 17 times faster than the archive's timing at like size,** on made-up averages. My line was met, but barely (0.048 s against 0.05).
3. **At Re_tau 180: 3 to 15 core hours by timed speeds, middle 8; 19 to 116 at the common 1e9 per second, middle 50.** So under 30 only if dense algebra runs at its timed speed. This is a count, not a timed solve.
4. **Growth is what decides.** With heights stored in full the cost grows about as Re². With heights compressed, about Re^0.75 (middle 34 core hours at 1000, 100 at 5000, timed speeds). Nobody has shown that compression works with the cap.
5. **The line for that growth is about 5.5 at 180, so 1c isn't safely under it.** No single factor forbids it. A pair closure without a cap would cost 2 to 7 (9 to 26 at the common speed).

## 1. Where the days go
Archive (`walls.md`, section 4): 500 waves, 64 heights (128 unknowns), 100 ages, 100 evaluations.

| Step, all 100 evaluations | Operations | Core hours |
|---|---|---|
| Exchange and fading: pairs of waves x pairs of heights x ages | 2e15 | 44 at its assumed 1.25e10 per core; 560 at 1e9 |
| Memory carried from age to age | 3e14 | 7; 80 |
| **The cap: 5 million maps at 1.4 to 2 s, timed** | - | **472 (a fifth of the ages) to 2360 (all)** |

- The cap dominates: 90 to 98%. **But without it the archive's count is still 51 (640 at 1e9), above the line.** One saving isn't enough.
- *Pairs of waves* aren't what hurts today. The archive already sums them by Fourier transform on an even net.

## 2. The least each factor needs at 1%
| Factor | Now | Needed at 180; 1000; 5000 | Reason | Kind |
|---|---|---|---|---|
| Cap's map | full size, 1.7 s | about 10 cut motions, 0.05 s per half channel | M = 1 less a part of that rank (their section 2). Any answer can be certified by one matrix test | exact equation; tested on made-up matrices |
| Waves | 500, even | 19², 24², 29² | averages smooth in log wave number: check B | numerics, limit = nodes |
| Partners of a wave | all, by FFT | about 1200 to 2000 points, or a separable transform | large slow swirls cancel only if gain and loss share points | numerics. **No gain at 180:** one transform is 1.8e5 operations against 2.5e5 |
| Heights | 64 | 64; 210; 660 if stored in full | finest size is about 3 wall units mid-channel at 180, 7 at 5000: N ~ Re^0.7. My guess | numerics |
| Pairs of heights | 64² | half by symmetry; then log in height x log in distance: 650; 1150; 1800, times 3 for interpolation | small swirls see only their neighbourhood; the log layer repeats itself in y | symmetry exact (symmetric flows only); compression is numerics, **untested, no gain at 180** |
| Ages | 100 | 30; 36; 45, spaced by ratio | lifetimes span a factor of about 20 to 200 | numerics, limit = step |
| Evaluations | 100, steady state sought directly | 10 to 30 fine ones | do most on coarse nets, polish on the fine one | numerics, **untested: the softest number here** |

**Exact savings:** never store three heights; symmetry about the middle (not with rotation across the span or unequal walls); left-right symmetry across the span (not where the flow spirals); the rank form of M; and one more: carrying by U(y) gives leg k the phase exp(-i k_x U(y) t). At each height where three legs meet the phases multiply to 1, as k_x + p_x + q_x = 0. They can be taken out before products and transforms, so fast carrying forces no fine ages.
**Steady state directly:** exact in what it solves, as marching ends in the same states. The archive's 5 to 25 days already has it; marching would need 26 GB and far more evaluations. *What it loses:* it can't tell a lasting state from an unstable one, and R = 0 is always a solution too.

**These change the equation and don't count:**
- *The memory as a few exponentials with constant rates.* The fading h(age) isn't constant and the cap looks at every age. Exponentials may fit a computed curve; they may not replace the law. In a steady state they save nothing: ages are gone through once anyway.
- Capping only the energy, only at the end, or with coarse steps that weren't refined. The judge showed that "once at the end" is another form.
- Assuming a log law or a slope as a boundary condition. Similarity may choose the nodes, never the answer.
- Leaving out nearly empty motions without showing that the border doesn't matter. It is shown to 1e-6 on one wave; 1e-8 never finished.

## 3. Combined, one solve (`count.py`)
| Core hours | 180 | 1000 | 5000 | Growth |
|---|---|---|---|---|
| Archive | 480 to 2400 | - | - | about 2 to 2.5 |
| Mine, heights in full, timed speeds | 3 to 15 (8) | 130 to 770 | 5000 to 35 000 | 2 and rising |
| **Mine, heights compressed, timed speeds** | **3 to 15 (8)** | **14 to 71 (34)** | **44 to 195 (100)** | **0.75** |
| Same, common 1e9 per second | 19 to 116 (50) | 90 to 570 (250) | 230 to 1400 (630) | 0.75 |
| Without a cap, compressed, timed; at 1e9 | 2 to 7; 9 to 26 | 10 to 29; 38 to 113 | 33 to 100; 115 to 345 | 0.8 |

Low end: 10 evaluations, a third of the ages cut. High end: 30, all cut. Uncertain by a further 3 either way. Timed on one core here: 5e10 per second for matrix products, 2.7e9 for streamed products, 0.045 s per map.

**Is our line sensible?** As a total, yes: 23 000 core hours is 8 machines of 4 cores for 30 days, and 760 solves give 30 each. Three remarks:
- It charges 8 solves per row at full price. A grid at half size costs a quarter to an eighth, and rows can start from their neighbours. About 2.5 full-price solves per row looks nearer.
- 1e9 per second is fair for transforms and streamed products, and 10 to 50 times too low for dense matrices. Timed core hours are fairer.
- Growth of 0.75 allows about 5.5 at 180 (between the table's 13 and 2.4). At 8 the benchmark takes about 43 days as budgeted (16 to 80), or 13 with 2.5 solves per row. At 1e9 per second: 9 months as budgeted.
- *I saw my number before writing these remarks.* So I don't propose moving the line; somebody neutral should rule on it. Different purposes also need different lines: ten flows that tell whether an equation is right can bear far more than a hundred that score it.

## 4. What the cap does to each saving
| Saving | With the cap |
|---|---|
| Few waves | Weaker. The set of cut motions jumps with the wave, so M has kinks and convergence drops to second order there. Check B had none |
| Low rank in height | Kept: it adds a part of rank about 10. Whether the count grows with Re isn't known; I assume cuts per height range stay fixed |
| Compressed heights | At risk: S <= R is asked of the whole matrix, and its nearly empty motions are what compression spoils first |
| Ages | Must be stepped in order; no skipping, no exponentials. The splitting error goes as the step |
| Steady state directly | The residual has kinks, so plain Newton steps can stall. Starting from the last cut set should help |
| Symmetry, phases | Untouched: the map is unique for full-range survivors, so it keeps every symmetry |

## 5. The checks (lines in `lines.md`, written before any number)
**A. The cap by its cut motions.** Minimise tr(S/K) + tr(RK) over K = 1 + V V^H with V of n by p, by Newton steps on V. Certificate: R - MSM >= 0 and no slack on cut motions, which proves the least value of the full problem.

| | Certified | Median | Worst |
|---|---|---|---|
| **n = 48, the marked test** | **10 of 12** (asked 10) | **0.048 s** (asked 0.05) | 0.14 s |
| n = 96 | 12 of 12 | 0.12 s | 0.14 s |
| *Added after, no mark:* n = 48, longer allowance | 12 of 12 | 0.048 s | 0.21 s |
| *Added after, no mark:* n = 48 and 96, S scattered over all motions (meant to be harder, wasn't) | 24 of 24 | 0.03; 0.08 s | 0.18 s |

**PASS, by a hair.** Weakest point: S and R are random and smooth, not from linear motion as in the archive, whose first age took up to 9 s. The 12 to 17 compares different matrices and machines.

**B. Waves per decade** for a made-up exchange, gain and loss together, 2 or 3.5 decades.
- 1% is met with 5 per decade on the short range (0.92%) and 6 on the long one (0.76%). But 7 gives 1.37% there, and 8 gives 0.81%. **PASS by the letter, not clean.** I count with 8.
- *Added after:* each wave needs between 1150 and 2050 partner points, on both ranges (1150 leaves 2.0% and 4.5%; 2050 leaves 0.1% and 0.8%). This sank my first guess of 400, and with it the hope that log-spaced waves save anything at 180. They save growth only.

**Next cheapest, for the examiner:** (i) A on the archive's own one-wave S and R (`turbmom_v2_exact_motion_one_wave.py`): same M, all ages, border 1e-8. Sinks A if any age stays above 0.5 s. (ii) Compressed heights on a made-up R(y,y') with cut motions: does S <= R survive at 1%? That decides 1000 and 5000.

## 6. Does anything forbid it?
Not that I can find. The answer itself is about 1e6 numbers at 180, and touching each once per age, term and transform is about 1 core hour per solve at 1e9 per second. **That is a rough floor by counting, not a proof.** Between 1 and 8 lie constants. What could still sink it: compression fails under the cap (then growth is about 2 and 1000 is out of reach), or a steady solve needs hundreds of evaluations.

## 7. Whom it serves
Any pair closure with a memory: log waves, phases, symmetry, ages, coarse-to-fine, compressed heights. Any closure that caps survivors: A. Not the trio form, which has to store three heights.
**Nothing here says 1c is right.** Its weak-shear miss stands (0.245, asked 0.44 to 0.76); cost is no longer a good reason to drop it, nor a reason to take it up.

**Ours before, in other words** (searched: log-spaced, spaced by ratio, low rank, Newton-Krylov, H-matrix, cost): wall page section 10 names log waves, few strong swirls and the direct steady state, "sizes not computed"; `walls.md` names an iteration on cut motions, "not tried", and the symmetry.
**Papers.** Alfonsi & Jourdain 2025, the map, [arXiv 2506.23981](https://arxiv.org/abs/2506.23981) (through our page). Qi, Shen & Wang 2025, separable low-rank kernels for a like wave sum, [arXiv 2503.12805](https://arxiv.org/abs/2503.12805) (search summary only). Two shallow searches found no cost figure for a wall-bounded pair closure.
**Files here:** lines.md, capfast, capfast_extra, nodes, partners, speed, count (.py and .log).
