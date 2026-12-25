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
