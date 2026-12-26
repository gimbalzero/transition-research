# The program for the layer without a size (Rosalba, 26 December)
`src/turbmom/loglayer.py`; checks and logs in `checks/`. Unjudged. **Form 1c hasn't been solved, and no kappa or I of it was formed.** All averages below are made up.

## Method
- **Wave.** One shell |k| = 1. Unknowns s = v/y and w (velocity across the wave); u along the wave = i dv/dy, so every field is solenoidal. Energy-orthonormal basis, the same for all directions in the wave's own frame.
- **Heights (C5).** Node number = ln y / d + y / step: even in ln y below, even in y above. Splines of degree 7; linear operators in weak form on nodes and midpoints. Below the net: constant, y and y ln y through the first three nodes, weights down to y = 0. No condition on u: zero flux comes from finite dissipation.
- **Partners.** Everything is formed at the height pair (1, y') for all waves at once; a partner p is read off the shell's splines at (p, p y'). So no net has to match another (a shift along an even net doesn't work with C5's graded one).
- **Sum over partners.** Products in space: Hankel transforms on a net even in ln p, trigonometric in direction. p^-2 at small p needs nothing special. Gain and loss use the same matrices.
- **Directions** can be crowded at k_x = 0 by a smooth periodic map (`crowd`); built, not yet used in a check.
- **Ages.** Net even in asinh(age); a common clock at height 1. The carrying phase is taken out at the first height, where U = 0: exact, for any partner.
- **Fading.** One derivative on each swirl, g_q from the net's own Laplacian.

## Choices that turned out to matter (each found by a check that missed)
| Choice | Rule | If broken |
|---|---|---|
| Step in ln p | 0.1 or less | loss of a newborn memory up to 45% off; K3 0.7% at 0.1, 0.3% at 0.07 |
| Step in ln y' far from y' = 1 | at most 0.65 d | h gets negative eigenvalues, A grows without bound |
| Rows below the first height | both sides of a sum down to y0 exp(-2.5) | the same, at the wall |
| Smallest partner | not above the lowest row | energy 5% off |
| Cut length | at least 3 times y0 | energy up to half the transfer off |
| First shell age | about y0 | energy at ky < 0.05 off |

**The cut and energy (C5).** q(x) = x²/(x² + c²) on both heights turns R into q R q **wherever the exchange sees it: both partners, and the wave's own R in the loss.** With the partners alone (T2, T3) 50% of the transfer is left over. For the run I propose the first.

## Checks
| | Result | Line | |
|---|---|---|---|
| K1 | J(0.05, 0.1, 0.2, 0.4) = 1.69054, 0.65665, 0.23333, 0.07441; I = 0.18247, 0.10010. Two nets: 1e-5 | 1% | holds (second hand agrees, says Honorine) |
| K2a | T2s: h 0.2% against the second hand (Honorine); gain and loss: 26 of 30 entries within 1% of the net on the fine run net, four not, see below | 1% of the net | **not held in all entries** |
| K3 (a), partners are a slip | left over / single terms, heights 0.3 < ky < 5, partners p y < 0.003: 0.9% at dp 0.1, **8e-4 at dp 0.05** (1.7e-3 for p y < 0.01); in energy 3e-4 | 1e-3 | holds only with dp 0.05 (heights 0.14/0.7, top 25) |
| K3 (b), the wave is a slip | loss on it / loss on a slope: 2 to 4% at ky = 0.03, falling with ky | none set | reported |
| K4 | ky 5 and 10: gain 0.2%, loss 0.5%, h 0.15%, gain + loss 0.7% of the gain at worst; viscous loss and what the net holds of a wave: 4e-6 up to ky 56 | 1% | holds on a coarse net with top 40; on B = 100's own net it is Eudoxie's |
| K5 | left over 0.5 and 0.4% of what moves between bands of ky, on two nets | 1% | holds |
| K6 | u = 0 at the bottom: I 28% low, K3 36 to 83%; loss on fewer partners: 200% of the transfer left over | must miss | misses |

- **K2a, an error of mine.** The first log lacked the first height's carrying phase in the script's last step; the comparison with the second hand found it. So these numbers aren't blind any more. The program (`Exchange.collect`) had the phase; K3, K5, K7 go through it.
- **K2a, one change at a time** (`k2a.log`), effect on the net:

| | Effect |
|---|---|
| partner step 0.1 or 0.07 against 0.05 | under 1% in all 30, and in 28 of 30 (worst 1.6%) |
| y0 0.03, 0.015, 0.0075 against 0.004 | worst 8.8, 2.8, 3.1%, always at t = 0.3 (over 1% in 6, 4, 1 entries); at t = 1.4 at most 0.6% |
| directions 7 or 10; ratio step 0.09 or 0.065 | 0.3%; 2.3% (over 1% in 4 entries) |
| fine run net against y0 = 0.004 | over 1% only at t = 0.3: age 2 (1,1) 2.8, (3,3) 1.9, (1,3) 1.3; age 0.5 (3,3) 2.1 |
| coarse run net against the fine one | also (2,2) 1.1 to 1.7%, four times: dp 0.1 is too coarse with the top at 60 |

  Gain and loss each stand to a few 0.1%, so entries whose net is 1 to 4% of the gain stay at 1 to 3%. Likely cause of the y0 effect, not tested: the made-up memory turns like y^(-i cos t tau) down to the wall, and my fields are constant below y0.
- **K4's reference** counts wave vectors in three dimensions; its own energy sums to 1e-7. Partners longer than the height feel the wall, so answers and pressures with p y < 4 or so are left out on both sides.
- **K5 is measured against the transfer,** not production: a made-up state isn't steady, so its production means nothing here.
- **T2 as first written** jumps at k_z = 0: 1.8% off with 10 directions, 0.8% with 20. The smooth version: 5e-6 against a direct sum with 7 (gain, single height pairs, `k2a_direct.py` has the method).

## Step 3, begun
**A finding for the plan and T3: h can't be marched.** A partner p > k is older on its own shell, so h at one age needs A at later ages. I repeat h = F[A(h)] instead: 13 repetitions from nothing to 6e-4. From the last round's h it should take few; not tested.
**K7 (T3), coarse net** (0.14/0.7, y0 0.01, top 30, 6 directions, dp 0.1): strength 1 stands, the cap takes 5.3% of the trace at t = 1.5 in the limit of small steps. The capped numbers have an error of first order in the step: 1.6% at worst from 8 steps between ages to the limit (`k7_limit.log`), G without cap none. h needs 12 repetitions from nothing to 6e-4, a factor 3 each. Every cap problem has its certificate. Fine net: running.
`lasting()` prints top(0), top(mu) and the survivors against age (`ages.md`, section 6); tried on a made-up h only.

## Time (B = 100: 117 heights, 10 directions, 155 partner sizes, 228 ratios, 27 ages; CPU of single parts, counted up: `timing.py`)
Gain and loss 2.9 core minutes; h once 4.6, with its survivors 5.4; G 0.4; cap 5.3. One evaluation: 19 with 2 repetitions of h, 30 with 4, 73 with 12. Top 60 and dp 0.07 cost more. A whole evaluation hasn't been timed.
