# Form W, examined (Solvei), screen-grade

## Form W in round turbulence
Stirrer p, swirl k, q = k+p: C v = p^2 i(a.k) v/q^2. Stirrers <a a^H> = E/(4 pi p^2) P_p, d3p = 2 pi p^2 dp dmu, h's factor 1/2, G_p = A_p^2:

h_k(s) = int dp E(p) [int_0^s G_p] k^2 W(p/k),  W(x) = (x^4/4) int_-1^1 (1-mu^2)/(1+x^2+2 x mu)^2 dmu
G_k(s) = exp(-int_0^s (h_k + nu k^2))

W -> x^4/3 (large stirrers), 1/3 (small), logarithm at p = k (integrable). The same steps on the seventh form's C give (x^2/2) int (1-mu^2)^2/(1+x^2+2 x mu) = x J(x), Kaneda's kernel. Monte Carlo agrees (8 points, within 3 standard errors); an FFT of C's definition to 6e-15.

Prediction written first: Ko below 1.72, about 1.4 to 1.6. Program checks: all known answers came back (part D control skipped: reads data).

## Results (two grids agree within 2%)
| Mark | Asked | Lowest order | Verdict | Next order (p^2/q^2 more in C) |
|---|---|---|---|---|
| A1 viscosity alone | 1e-3 | 5e-12 | holds | no value |
| A2 uniform carrying | ratio > 10 | 9990 (see note) | holds | no value |
| A3 energy | < 1% | 0.0000 | holds | no value |
| A4 out of step | < 1 | 0.70 | holds | no value |
| A5 streaks (extra) | < 1e-10 | 0 | holds | not run |
| A6 never negative (extra) | >= 0 | -5e-16 | holds | not run |
| B1 Ko | 1.45 to 1.79 | 1.560 (house mark: inside) | holds | no value |
| B2 -S, R_lambda 286 | 0.52 to 0.62 | 0.668 | FAILS | no value |
| B3 half time | no mark | 1.27 | reported | no value |
| C1 momentum, memory held | 0.44 to 0.76 | 0.234 | FAILS | no value |
| C2 direction, memory held | 0.12 to 0.28 | 0.092 | FAILS | no value |
| C3 | reported | 0.21 0.12 at all three | reported | no value |
| D, F, walls | - | - | no answer / not examined | - |

## The open choice: the result depends on it completely
With one more p^2/q^2 in C the zeros are the same, but the integrand goes as q^-6 at q = k+p -> 0 (W2 -> 1/(48 (x-1)^4)). The loss of every swirl from stirrers of its own size is infinite in endless space. Leaving out |p/k-1| < d, for E = p^(-5/3): 16.8, 524, 13900, 5.1e5 at d = 0.1, 0.03, 0.01, 0.003 (as d^-3); the lowest order gives 0.60, 0.69, 0.73, 0.74. So no numbers stand beside the first. No cut-off added.

## Not included, and cautions
- Change of memory under shear: NOT run. Part follows at first order (h is linear in the stirrers' state); the rule leaves the mean flow out of A_s, and the program's `tilt` slot takes a loss constant in lag, not a memory curve.
- A2: the program's own output is 1e12 and is not meaningful. Its time grid moves with added energy; for W that noise (1e-4) exceeds the effect and trips its guard. With one grid for both states (a2.py): W 9990 (p^4), Kaneda 99.7 (p^2). Kaneda's printed 577 is affected too; its verdict is unchanged.
- Numerics changed for W only: panels refined towards p = k (row error 3e-5 on a power law); twice the times and more refinement give Ko 1.5600, -S 0.6685, C 0.234/0.092.

Files: scripts and logs beside this report.
