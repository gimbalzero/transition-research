# Version 2, third form of the equation (2026-12-24, screen-grade, not judged, not solved)

> **Judge: UNSOUND as ready to solve** ([report](../judge/version2_equation_3_derivation.md)): noise weight not given, place of the memories in T open, and streaks set each other's fading rate (3.96 of 5.32 in a made-up state; exact 0), so "streaks are passive: holds" is withdrawn. Conservation and positivity sound with conditions; Ko = 2.07 confirmed. The impossibility argument at the end of the demands holds only together with "equal answers in every frame". **Continued in [the fourth form](v2_equation_4.md).**

One equation for 1-D flows with smooth walls, nothing fitted to a flow or an experiment. **No velocity profile has been computed from it.** Assembled from what survived of the [first](v2_equation.md) and [second](v2_equation_2.md) forms.

## The equation
Fields: for each wave k = (kx, kz) along the wall, u(y) is solenoidal with no slip. P: projection on solenoidal fields without flow through the wall. B: the exact nonlinear term with pressure. L: the exact linear operator (carrying and stretching by U, turning of the frame, viscosity, pressure).

1. **Mean flow, exact:** viscous stress − <uv> = the total stress that driving and shape require.
2. **Fluctuations, exact linear part, modelled exchange:**
 du/dt = L u + √2 ∫ds^(1/2) xi_s(t) A_s^T B(A_s u, A_s u),  A_s = exp(−s (H + V)).
 V: viscous decay. xi: white noise (Stratonovich), one for each s and triad, the same for all three members, independent between infinitely many copies.
3. **Averages, exact for 2:** one closed equation for R(y,y') = <u u*> per wave, quadratic in R, two heights.
4. **Fading rate, from R itself:** H = <C^T T C>, C = [ln Λ, M_a], M_a u = P(curl u × a), Λ = (Stokes operator, no slip)^(1/2); a has the statistics R; T = joint memory of swirl, stirrer and result, 1/(h + h + h) taken as the integral of exp(−s(H + V)) over s. H is taken block by block: the part that turns wall-normal vorticity into wall-normal velocity, or back, is left out.

**In words:** *swirls act on each other for as long as they keep their size; they lose the memory of each other at the rate their surroundings change it.*

Without shear, walls and viscosity this is the classical closure with Kolmogorov constant **2.070 as an output** (two independent formulas; measured about 1.5 to 1.7, known beforehand; not adjusted).

## Choices, none of them a number from data
(a) random-coupling motion for the true one; (b) white noise; (c) fading rates of three swirls add; (d) fading = size change; (e) size means length, read by the Stokes operator; (f) logarithm of size; (g) surroundings carry the swirl's circulation; (h) receiver gets the transposed operation; (i) the block rule in step 4; (j) mean shear and turning stay out of the memory; (k) time T in step 4.

## Exact demands

| Demand | Status |
|---|---|
| Exchange neither makes nor loses energy, walls included | holds (judge: sound with conditions) |
| Energies never negative | holds, same conditions |
| Carrying doesn't count | holds, checked; turning about the wall-normal axis and rigid turning by a large swirl: by argument |
| **Streaks are passive:** if nothing varies along the flow, u can't feed v and w (exact for any shear) | plain memory: holds. **Shear in the memory: fails (0.90), which is why (j).** Size-change rate without the block rule: fails (0.03) when the surroundings carry a shear stress, which is why (i) (`turbmom_v2_streaks_passive`) |
| **Spin alone slows the exchange in a round state** | **violated.** The price of (j). Spin still acts exactly on every swirl through L |
| Vorticity source ~ y² at the wall | violated (~ y) |
| Same form in every set of axes | violated by (i); acceptable in 1-D only, not for 2-D and 3-D |

A form with transposed receiver can't have both the shear and the frame's turning in the memory: which part of the motion counts as turning depends on the frame, and streaks stay passive only without the shear. So (j) isn't free with (h) in place.

## Open, in the order it can kill
1. Whether R settles to a steady state in a channel, and at what slope constant: nothing known.
2. The memory length at walls. Earlier wall forms were 3 to 6 times too short.
3. How much the violated spin demand costs in the rotating channels (12 rows).
4. The rate settles slowly with resolution (7.6% from 80 to 160 modes for one swirl).
5. Cost: not measured. Two heights, about 16 values of s, all waves.
6. Rough walls and supersonic heat flux: not contained (20 rows).
