# Tests any memory rule must face (piece 1)

**Pushed before the program exists and before any rule is run through it.** Marks come from the sources named, by the band rule of `b1d/SPEC.md` section 5: the largest of the source's own uncertainty, the difference between independent
sources, and the source against itself. Paper level, screen-grade: passing is an entry ticket, not evidence that a rule is right. Not blind: Ko, skewness and the weak-shear numbers are known to everybody here.

**Who tests.** Never the maker. **No number from this page may be put into a rule.** If a card has several versions, all are run and all are reported.

## What a card hands in
A function: energy spectrum E(k) and viscosity in, memory curve or loss rate out. If it has more: how the loss changes with a weak main flow; the loss as a matrix for any state R; the lumped time for one-point values. Every number inside it with its origin.

## A. Exact demands (a miss is a miss at any size)
| # | Demand | Check |
|---|---|---|
| A1 | Viscosity alone | with E going to zero the triad time is 1/(nu (k² + p² + q²)), within 1e-3 |
| A2 | Uniform carrying | fixed energy put into swirls 30 and then 300 times larger than the one watched: the extra loss must fall at least tenfold (first power of size; a gradient gives about hundredfold) |
| A3 | Energy | the exchange sums to zero within 1% of the stirring |
| A4 | Turning | in the first-order program a pure turning of a round state gives zero, within 1e-6 of what stretching gives. Waves that run out of step must exchange less: triad time at mismatch w = 1/theta(0) below theta(0) |
| A5 | Streaks | a bed of streaks (along x, no change along x) ends nothing in motion that doesn't vary along x: loss below 1e-10 of that in a round bed of equal energy. Only for a loss given as a matrix |
| A6 | Averages | the loss is never negative, for any state |

A5 and A6 for mixed states, positivity of R under the exchange, and strong shear belong to piece 2's tests as well; a card says what it knows.

## B. Box turbulence
| # | Quantity | Mark | Source |
|---|---|---|---|
| B1 | Ko in an endless range | **1.45 to 1.79** | one-dimensional constant 0.53, standard deviation 0.055 over many experiments (Sreenivasan 1995, Phys. Fluids 7, 2778), times 55/18: 1.62 ± 0.17 |
| B2 | -S of the velocity slope, all sizes in, stirred so that R_lambda is 284 ± 15 | **0.52 to 0.62** | 0.569 at R_lambda 268, the better resolved run; ± 0.05, its distance to the same source's 0.519 at 257 (Ishihara et al. 2007, table 2, as read by our judge) |
| B3 | Time for a wave's Lagrangian response, or correlation, to fall to a half, in units e^(-1/3) k^(-2/3) | **reported, no mark** | 1.1 and 0.90, read by eye by the authors, R_lambda 210 (Matsumoto et al. 2021, arXiv:2204.13435); a velocity that evolves in the labelling time, so not every theory's quantity |

**B1 is wider than the house mark of 1.5 to 1.7** that failed earlier forms. That mark has no stated source. The program prints both. Known before this was fixed: Kaneda's theory (1.72) lies between the two, the partner (1.82) and the fifth form (2.03) outside both.
Whether the house mark is replaced is Ada's decision, not mine. B2 likewise: the earlier mark was 0.48 to 0.63; I know that Kaneda's theory gives 0.61, close to the new edge.

## C. Weak uniform shear, like for like
The comparison that was judged unfair set an endless range against a short one. This one copies the simulation instead (Ishihara, Yoshida & Kaneda 2002, Phys. Rev. Lett. 88, 154501): round stirred turbulence at R_lambda 284 is suddenly sheared, S = 0.5, e = 0.0712,
smallest scale 4.30e-3, and looked at after S t = 2, averaged over 4 <= k <= 16. The lopsided part starts from zero, so nothing is assumed at the large end. First order in S. With xi = e^(1/3) k^(-7/3) S:

| # | Quantity | Mark | Source |
|---|---|---|---|
| C1 | momentum, -E12/xi | **0.44 to 0.76** | 0.60 ± 0.16 (their eq. 8). A larger run gives 0.48 (Yoshida et al. 2003, eq. 78), inside |
| C2 | energy by direction, -(1/2)E_ii^12/xi | **0.12 to 0.28** | 0.20 ± 0.04 (eq. 8); the larger run's constants give 0.28, and that difference, 0.076, is the band |
| C3 | the same at S t = 1 and with S = 1 | reported | their figure 2 |

Copied imperfectly, and stated: the round spectrum is the rule's own, stirred to the same R_lambda; the stirring goes on; the box is endless; first order only. C is run with exact linear motion in the triad correlation, twice: with the memory
unchanged by the shear, and, if the card gives it, with its change. The first line is the same for every rule, so differences between rules are differences in memory.

## D. Uniform shear and walls, lumped time (only for rules that give it)
Input: k, <vv>, loss, S, distance to the wall, viscosity, growth rate. Output: T. Compared with [memory across flows](../../ideas/v2_memory_across_flows.md), open flows only.

| # | Flow | Mark |
|---|---|---|
| D1 | channel Re 550, 950, 2000: wall layer, middle, core | each within 10% (channel against pipe at like Re differ by up to 10%) |
| D2 | uniform shear, four experiments and four simulations | each within 15% (experiments at S k/e 4.2 and 4.4 differ by ±15% about their mean) |

A rule that gives only the triad time has no answer to D until pieces 2 and 3 have a state in shear and between walls. "No answer yet" is then the entry, not a pass. A rule with a number chosen to match D is refused.
**Near a wall, by hand, for every card:** points 1, 5 and 7 of [the first page](page.md); is the loss finite at the wall; does it settle with the grid; does it need a length from outside?

## E. Turning
Exact part: A4, and motion that doesn't vary along the axis isn't touched by the turning. Beyond that a card states what turning does to its triad time. Rotating rows are not used.

## F. Free layers: prediction only
The card writes its lumped time, or the sign and rough size of its change from a wall flow to a jet, a wake and a mixing layer, **before** anyone compares. The formula is committed first. Somebody other than maker and tester compares, once, if Ada allows it. These flows may refute; they may not choose, adjust or support.

## How the results are reported
One line per demand: holds, FAILS, no answer, not run. No total score. A failed line kills the form as written, not the claim. Two grids must agree within 2% in B1, B2, C1 and C2.

## The program is checked on known answers first
| Rule | Must come out |
|---|---|
| Kaneda's theory | Ko 1.72 within 1%; -S 0.61 within 2% (own older program) |
| Fifth form | Ko 2.03 within 1%; -S 0.68 within 2% (older program, and a judge's) |
| Classical closure with its one fitted number | Ko 1.62, -S 0.51 (judge's run); its number is fitted, so it is a control, not a candidate |
| Loss by plain carrying, k times the velocity | **must fail A2** |
| First-order exchange | equal to the older weak-shear program on a power law, within 1e-6; exact-motion part equal to `turbmom_v2_timed_family_shear.py` within 1% |

If one of these doesn't come out, the program is wrong until shown otherwise, and no card is tested with it.

---
# The program, and what it gives for known theories (written after the tests above were pushed)

`validation/turbmom_v2_memory_bench.py`, log beside it; about a minute for three rules. Unjudged, screen-grade. **It reproduces every known answer in the table above**, so cards can be tested with it.

| Rule | Ko | -S | momentum C1 | direction C2 |
|---|---|---|---|---|
| asked | 1.45 to 1.79 | 0.52 to 0.62 | 0.44 to 0.76 | 0.12 to 0.28 |
| Kaneda's theory | 1.72 | 0.61 | **0.29** | 0.13 |
| fifth form | **2.03** | **0.68** | **0.25** | 0.16 |
| classical closure, number fitted | 1.61 | **0.51** | **0.42** | **0.05** |

C is with the memory held as it was without shear; none of the three has its change under shear in the program. For Kaneda's theory that change is known and left out, so its C line isn't a verdict on the full theory. Its authors' own estimate for a short
range (A about -0.1, B about -0.3) corresponds to C1 0.34 and C2 0.17: also low in momentum.

**What this shows, and no more.** With the memory held, these three give too little momentum in small swirls.
*Withdrawn, 2026-12-25:* a remark here said that a longer memory gives more momentum and less difference by direction. The [first cards](cards_1.md) contradict its first half: within the classical closure a shorter memory gives more of both, at rates near its fitted one.

**Repairs on the way, none to a mark.** (1) The fifth form's Ko first came out 2.14, then 1.99: its loss has a slow tail towards small swirls, and the range was cut 70 times below the one watched. The endless range now reaches 1000 times to both sides and rates are held to k^(2/3)
in it. (2) The check of the summed exchange first compared a cut range with an endless one (9.6% off); with the same sizes on both sides it is 0.1% off. (3) The check of the older programs at zero order first used equal energies, where everything cancels; unequal now.

**Limits.** One shape of stirring. C: first order, and the round state is held steady while the shear acts. A5 and A6 only on a small box of waves. Part D uses medians over regions. Part F and the wall questions are done by hand.

**To test a card:** subclass `Rate` (one loss per wave) or `Rule` (any memory curve), then `run(MyRule())`. A rule that solves for its own rate calls `box.tidy` inside its loop. The change of memory by the shear goes into `tilt`, the matrix loss into `loss_matrix`, the lumped time into `lumped`.
The tester writes the class from the card's equations; the maker's own program is not used.
