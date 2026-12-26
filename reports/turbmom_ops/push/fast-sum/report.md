# The sum over partner swirls, and the rounds of a steady solve (Fitzwilliam, 2026-12-26)
Screen-grade; independent check in section 6, no judge. No flow was solved, no number was chosen from a flow. All averages are made up. Lines fixed first: [lines.md](lines.md).

## Answer in five lines
1. **The sum is right to 1% (worst 0.8%, mostly 0.1 to 0.4%) with 14 waves and 28 points a direction, at 0.30 ms per pair of heights and age on one core:** 60 times faster than the old transform (24 and 100: 18.6 ms), at better accuracy.
2. **It is in the bench** ([how](for_the_bench.md)), with the pressure fading of form 1c on the same net (0.1%).
3. **A steady solve needs 3 to 5 evaluations from 10% off, 3 to 15 from bad starts, if only the memory is held** and gain and loss are solved for together. The old renewal, also with the usual accelerators, needs over 100 from at least one start. **These counts hold without the cap.** With it: 11 to 12 from a good start, on one small flow; from bad starts it can fail (section 3).
4. **Timed at Re_tau 180: an evaluation of form 1c takes 0.09 core hours, a renewal 0.26 to 0.36.** Ten rounds would take about 4 (before, counted: 6 to 82, middle 21). Only two rounds were timed, and no full solve.
5. **Not reached: Re_tau 5000,** and at 1000 one extreme average of nine stays at 1.4 to 2.8%.

## 1. Where the old cost came from
Large slow swirls enter gain and loss with big, nearly equal terms. Three separate things turned that into cost, and none is the equation's:

| What | Effect | Cure (all exact) |
|---|---|---|
| The coupling was written (p x q)², a difference of terms 40 times the answer at large swirls | hundreds of per cent off at few points | (k x p)², the same number, with k outside the sum |
| Points and weights set by hand | 24 waves, 100 points | computed: the convolution of any two basis functions is known exactly; points and weights are the ones that reproduce it. They know the wave nodes and a stated smoothness, never an average |
| In a mean flow the loss carries exp(-i k_x U age) | 1.5 to 4% off, whatever the points | shift each pair of heights by age x mean speed; drops out of p + q = k for any shift |

The interpolant matters less: fifth degree in asinh k with a steep envelope taken out needs 14 waves (0.1%).
The same trap sits in the fading: with both derivatives on the pressure kernel, terms (k/p)² times the answer. Two partial integrations put one on each swirl, and every part is positive.

## 2. Accuracy (one setting, 14 waves, 28 points; single precision gives the same digits)
| Test | Worst third | Line | |
|---|---|---|---|
| S1, S3: scalar sum, nine averages | 0.39% | 1% | holds |
| S4: 24 heights, net after the products over heights | 0.16% | 1% | holds |
| S7: full vector sum, no divergence, with uv | 0.55% (36 points: 0.40%) | 1% | holds; energy left over 0.05% |
| S8: inside the bench's channel, against 27 waves | 0.76% (36 points: 0.15%) | 1% | holds; first versions gave 1.5 to 5%, so this line wasn't blind |
| S9: pressure fading; (a) against the bench's form, (b) on this net | 6e-15; 0.06% | 1e-10; 1% | holds |
| C1: Thorvald's transform in my copy | 4.80 and 0.90% | his numbers | same |
| C2: half my points; also 24 points | 3.8%; 3.1% | must miss | misses |
| S5: range for Re_tau 1000, 22 waves, 56 points | 1.36%, single 2.82% (streaks alone); the other eight 0.25% | reported | with limits |
| S5: range for 5000, 27 waves, 64 points | 13%; seven of nine within 1.1% | reported | not reached |

**Energy** balances to 0.3% of what is moved in the bench, 0.1% with 27 waves. It isn't exact, as on an even net.
**What didn't help:** transforms with cubic splines, adaptive partner points (one wave needs 1200 to 2000 points, a transform 28 x 28 for all waves at once), and low rank across heights, which I didn't try: at 64 heights nothing is left to win.

## 3. Rounds
Form 1c in a round field (no cap acts there), stirred at large size. The program gives Kaneda's constant 1.72 (published 1.72) and slope skewness -0.61.
A first run had the net of ages cut short; its counts were thrown away when the constant came out wrong.

| Evaluations until every wave is within 1%; three speeds, a factor 25 apart | 10% off | wrong slopes, energy 10 times off | from a coarse net |
|---|---|---|---|
| **Only the memory held, one linear solve** | **3** | **6 to 15** | **3 to 4** |
| Only the memory held, solved to the end | 3 | 3 to 6; one start of 15 failed | 2 to 3 |
| Anderson mixing | 15 to 39 | 22 to over 100 | 15 to 49 |
| Newton with inner steps | 17 to 68 | 31 to over 100 | 21 to 65 |
| Gain held, loss implicit | 64 to over 100 | over 100 | 57 to over 100 |
| Small steps in time | over 100 | over 100 | not run |

- **Why the usual way crawls:** the loss is far larger than what viscosity takes (up to 1500 times at the largest waves, 2 to 8 times at the smallest), and the gain that balances it is a round old. One round removes 1 to 7% of the error, less at higher speed, slowest at the smallest waves. With only the memory held it removes 83 to 86%, at every speed (`modes.log`).
- **A small residual misleads.** With the gain held it says 1% after 6 rounds, while the answer is right after 64 or more.
- **Price:** each such renewal needs extra partner sums, no memory: 2 to 20 with the bench's present solve as guide, 2 to 12 with half the waves as a second guide.
- **Between walls** (N4: a made-up state made steady by a computed stirring, mean flow fixed, no cap): 5.8% off falls to about 0.6% in 2 to 3 evaluations against 8 to 12, and to 0.08% or less in 5; the usual way has 0.3 to 0.6% left after 13. `renew_together` in `pair_sum_bench.py` does it.
- N1, N2, N3 hold with that method. It was added after the first counts showed the crawl. They don't cover the cap or a moving mean flow.
- **With both** (small flow at Re_tau 20, stirred): renewing cap and memory together failed from bad starts; switched on after a solve without it, or followed from state to state, the cap costs 11 to 12 evaluations against 195 for the bench's search, same state to 1e-6. What was hard was my rounds, not the cap: [three answers](cap/three_answers.md).

## 4. Cost, timed (form 1c with cap, Re_tau 180, 224 waves, 64 heights, 24 ages; core seconds, `cap/ten.log`)
| | Round 1 | Round 2 |
|---|---|---|
| Partner sum | 102 | 108 |
| Pressure fading | 132 | 127 |
| Rest of the memory | 13 | 12 |
| Cap, new solver (6948 and 6186 maps, about 9 ms each, all certified) | 62 | 57 |
| **Evaluation** | **308** | **305** |
| **Renewal** (7 and 9 inner sums) | **939** | **1297** |

- **The renewal is the largest part now, not the cap.** A round takes 0.35 to 0.45 core hours: 5, 10 and 22 rounds would make about 2, 4 and 9. That is carried on from two rounds, not timed. The old count, 0.6 / 2.7 / 15 (`cost.py`), was too low in the middle.
- The run was to time ten evaluations. It was given up after two, to free the machine. Its made-up state isn't steady with the cap, so its distance (5.6%, then 9.5%) says nothing about convergence.
- Re_tau 1000 is still only counted: 6 / 32 / 175 core hours, with the same doubt.
- **The cap's solver** (`cap_newton.py`) is 8 to 24 times faster on fresh maps, 443 of 443 certified; checked by Zelda.

## 5. What I would do next
Make the renewal cheaper: fewer inner sums, or half the waves as their guide. Then the fading, whose program handles one field at a time and isn't tuned.

## 6. Independent check (Barnaby; own averages, own brute force, scripts in `check_barnaby/`)
- **Sum: holds.** Seven new averages, worst third 0.02 to 0.64% (28 points), 0.71% (36). Single precision the same. The drift must be taken out: left in, 9 to 23%.
- **Found a weak spot:** very long streaks, finer in k_x than the first wave (0.36), miss by up to 33%. Cured in k_x with 16 waves on half the scale and 32 points: 25% became 0.09% (`long_streaks.py`, my run). **The bench should use that net;** it takes 3% longer for the sum and 20% for the fading, and is right to 0.46% on my nine averages in both precisions (`advised_net.log`).
- Narrow rings, oblique peaks and very sharp cut-offs miss by 1 to 14%. More waves are the cure there. At single late ages the miss can be larger than in the sum over ages.
- Replays agree with the logs, but for wall times and one energy figure in single precision (0.045 for 0.044%).
- **Rounds: the numbers are right, the comparison needs care.** Anderson and Newton were run on the old renewal. So it shows that the new renewal beats the old one and its usual accelerators, not that no other method could do it. The one-step variant is the one to quote; solving to the end failed from one start of 15.

**Not checked:** real averages from a solved state; averages narrower than about a factor of two in wave number (the 24-point miss was such a case); other flows; Emmeline's program with this renewal in a real solve.
**Files:** `src/turbmom/pair_sum.py`, `_pair_products.cpp`, `pair_sum_bench.py`, `tests/test_pair_sum.py`; here one script and log per test.
