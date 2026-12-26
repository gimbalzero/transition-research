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
| K2a | T2s: open, see below | 1% of the net | open |
| K3 (a), partners are a slip | see `k3.log` | 1e-3 of the single terms | see below |
| K3 (b), the wave is a slip | loss on it / loss on a slope: 2 to 4% at ky = 0.03, falling with ky | none set | reported |
| K4 | ky 5 and 10, gain 0.2%, loss 0.5%, h 0.15%, gain + loss 0.7% of the gain at worst | 1% | holds on the coarse net at B = 100's size; other B, G and viscous loss by themselves not done |
| K5 | left over 0.5% of what moves between bands of ky | 1% | holds on the coarse net |
| K6 | u = 0 at the bottom: I 28% low, K3 36 to 83%; partners unequal: see `k5.log` | must miss | misses |

- **K4's reference** counts wave vectors in three dimensions; its own energy sums to 1e-7. Partners longer than the height feel the wall, so answers and pressures with p y < 4 or so are left out on both sides.
- **K5 is measured against the transfer,** not production: a made-up state isn't steady, so its production means nothing here.
- **T2 as first written** jumps at k_z = 0: 1.8% off with 10 directions, 0.8% with 20. The smooth version: 5e-6 against a direct sum with 7 (gain, single height pairs, `k2a_direct.py` has the method).

## Step 3, begun
**A finding for the plan and T3: h can't be marched.** A partner p > k is older on its own shell, so h at one age needs A at later ages. I repeat h = F[A(h)] instead: 13 repetitions from nothing to 6e-4. From the last round's h it should take few; not tested.
T3 ran once from end to end on a rough net (47 heights, 4 directions, strength 1): every cap problem certified, the cap takes 4.6% at most, just under the 5% rule. Not an answer yet.
