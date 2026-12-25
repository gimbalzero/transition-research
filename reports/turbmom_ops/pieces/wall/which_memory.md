# Which cheap test tells memories apart? (Emeka, 2026-12-25)
By hand, unjudged. Asked by Ada after the [ruling on the alive test](../../judge/alive_test_audit.md). **Marks and predictions are pushed before anything runs.**

## Why the tests so far can't
- **Alive, -uv/k, shares: ratios.** Let the pressure fading be c times as strong. It ends the grip after a time of about 1/(k sqrt(c R)), so the exchange goes as R²/sqrt(c R). It has to balance S R, which gives **R in proportion to c**, and ratios unchanged. The judge's run says the same: c = 10 gives k 9 times as large (31 against 3.43).
  *Only the level of the energy feels the memory.* In a box that level also depends on the box. Without the exact equations in the same box there is nothing to hold it against.
- **Streak and shear to S t = 2** ([Marguerite](../../judge/streak_feeding_examine.md)): the gain is second order in the streak, and there the exact source alone decides. No fading at all passes as well.
- **Any test at one instant or short time:** the same.

So the test must (1) run past the time at which the grip ends, (2) have an exact answer without a turbulence simulation, (3) not be ruled by rare strong draws, which spoiled S t = 8.

## The test I propose: given stirrers of fixed strength, random phases
Large swirls held steady: the six waves ±x, ±y, ±z of length 1, each with **fixed strength** and random phase and polarisation, rms velocity a = 1 per component. On them all other waves with |k|² <= 5, weak, viscosity 1/50, no shear, starting round with equal energy.
- **Exact:** a linear equation per draw, averaged over a few hundred draws; seconds. Fixed strength bounds the growth of every draw, so no rare ones rule the mean.
- **Form:** the same waves and triads, stirrers' averages held fixed.
- **Measured:** g = ln(mean energy of the weak waves over its start) at a t = 6. The grip should end at a t of about 1.5 to 2 (by hand: loss exponent of the three about (a s)²/2 for waves of length 2), so three to four times that has passed.

**It tests** how given, steady, larger swirls end the grip of weak ones. **It doesn't test** swirls that act on each other both ways, stirrers that change, shear, or walls. A memory that passes isn't thereby right.

## Step one, now: can the test tell memories apart at all? (forms only, no exact number)
Fading times 0, 1/2, 1, 2, 10, both forms.
- **Q1. It qualifies if g at factor 1/2 and at 2 differ by at least 25% of g at 1, for both forms.** Also reported: the same for the lone streak of test 1 at its peak (k_x = 0.6), and g at a t = 3.
- If Q1 fails, the test is dropped and nothing exact is computed with it.
- **Predictions:** many stirrers: qualifies, g falls as the fading grows, difference about 40%. Lone streak: doesn't qualify, 10 to 20%, because only motion along the streak's gradient fades.

**Step two, by somebody else, if step one holds:** the exact average and the marks for it, fixed before it is known. My proposal: g within 15% of exact at a t = 3 and 6; the forms' factor 1 only, no other factor is ever chosen by it.

## Corrections run beside it
Fading over all p as the form is written, net 2.5, seventh form: viscosity 1/20 from start 1, and 1/100 from start 0.1. The judge's values are known (alive, k 2.5, -uv/k 0.32, put-back 16%; alive, k 3.43, 0.234), so this checks my repaired program and predicts nothing. **Mark: k within 5%, -uv/k within 0.01.** 1/20 with my old sum beside it.

---
## Result of step one (after the push of everything above)
Script and log `validation/turbmom_v2_alive_which.*`, 4 seconds. Unjudged, screen-grade. **No exact number has been computed.**

| g at a t = 6; fading times | 0 | 1/2 | 1 | 2 | 10 | 1/2 against 2 |
|---|---|---|---|---|---|---|
| Six stirrers, seventh | 29 | 3.76 | 2.53 | 1.61 | 0.31 | 85% |
| Six stirrers, eighth | 3.01 | 2.11 | 1.68 | 1.20 | 0.24 | 54% |
| Lone streak, seventh | 42 | 2.26 | 1.23 | 0.52 | -0.39 | 142% |
| Lone streak, eighth | 0.72 | 0.44 | 0.27 | 0.06 | -0.42 | 138% |

- **Q1 holds: the test feels the memory,** at a t = 3 too (85% and 49%). It also tells the two forms apart. Halving the step (eighth) or doubling the lags (seventh) moves g by 0.001 and 0.03.
- **My prediction for the lone streak was wrong:** I expected 10 to 20%. Its percentages are large partly because g itself is small there; in absolute terms the change is 0.4 for the eighth form, against 0.9 with six stirrers.
- *Decided while writing the program, before any output, and missing above:* the stirrers' own memory is held at one, since they are given and steady. In the forms as written they would fade each other. Fading runs over every stirrer.
- *Small set:* 56 waves and 36 triads. Only triads with exactly one stirrer are kept; the exact average must keep the same ones.

**Step two is ready for somebody else:** `setting("many")` gives waves, triads and strengths. The exact average is a linear equation per draw. Marks proposed above: g within 15% at a t = 3 and 6. A miss may also come from the closure's other choices, such as independent random triads, and not from the fading alone: the test judges the whole exchange under given stirring.

## The corrected fading sum
Script and log `validation/turbmom_v2_alive_full.*`. Seventh form, net 2.5, averages over S t 30 to 40.

| Viscosity, start | k | -uv/k | uu, vv, ww | Put-back, share of the loss | Judge | Mark |
|---|---|---|---|---|---|---|
| 1/20, 1 | 2.57 | 0.313 | 0.51, 0.25, 0.24 | 0.13 | 2.5, 0.32 | **holds** |
| 1/100, 0.1 | 3.29 | 0.233 | 0.41, 0.27, 0.32 | 0.59 | 3.43, 0.234 | **holds** (4% off) |
| 1/20, 1, my old sum | 2.14 | 0.315 | 0.51, 0.25, 0.24 | 0.13 | - | |

At 1/20 the energy is level (cross-flow 0.99 of the ten time units before); at 1/100 it still rises (1.52), so its k isn't a settled value. The program can now do either sum (`every`); the older logs keep the old one, named so on the test page.
**Against the rule:** this run took 8.5 minutes, more than the few minutes allowed, and I didn't switch on its saved progress. It hasn't been replayed.
