# The program for the layer without a size (Rosalba, 26 December)
`src/turbmom/loglayer.py`; checks and logs in `checks/`. Unjudged. **I haven't solved form 1c, nor formed a kappa or stress of it.** All averages below are made up. The rounds and K2b are Honorine's (`notes.md`).

## Method
- **Wave.** One shell |k| = 1; unknowns s = v/y and the velocity across the wave; along it u = i dv/dy, so fields are solenoidal. Basis orthonormal in int dy, the same for every direction in the wave's own frame.
- **Heights.** Node number = ln y / d + y / step. Splines of degree 7, weak form. Below the net: constant, y and y ln y through the first three nodes; no condition on u.
- **Partners.** Formed at the height pair (1, y') for all waves at once, a partner p read off the shell's splines at (p, p y'). No net has to match another.
- **Sums.** Products in space: Hankel transforms on a net even in ln p, trigonometric in direction (`crowd` packs directions at k_x = 0 by a smooth map; built, never tested).
- **Ages.** Net even in asinh(age); a common clock at height 1. The first height's carrying phase is taken out of the sums and put back in `collect`.
- **Fading.** One derivative on each swirl, g_q from the net's own Laplacian. h can't be marched: a partner p > k is older on its own shell. h = F[A(h)] is repeated: 12 times from nothing to 6e-4.

## Rules for the nets, each found by a check that missed
| Choice | Rule | If broken |
|---|---|---|
| Step dp in ln p | 0.1 at most; 0.07 for K2a; 0.05 for K3 | newborn memory's loss up to 45% off |
| Step in ln y' far from 1 (`far`) | at most 0.65 d | h gets negative eigenvalues, A grows without bound |
| Rows below y0 (`below`) | both sides of a sum, to y0 exp(-2.5) | the same, at the wall |
| Smallest partner | the lowest row | energy 5% off |
| First shell age | about y0 | energy below ky 0.05 off |
| Top of the net | well above the waves that take the loss: 60, not 40 (Eudoxie) | loss 1.4% off at ky 17 |

## Checks
| | Result | Line | |
|---|---|---|---|
| K1 | J = 1.69054, 0.65665, 0.23333, 0.07441; I = 0.18247, 0.10010; second hand within 1e-5 | 1% | holds |
| K2a (T2s) | y0 = 0.004, dp 0.07, 7 directions: all 30 numbers against the second hand (Honorine's comparison); h within 0.2% | 1% of the net | holds on that net only |
| K3 (a) | partners p y < 0.003, no cut: 8e-4 at dp 0.05, 9e-3 at dp 0.1 | 1e-3 | holds on 0.14/0.7, top 25; Eudoxie finds 0.14 to 0.6% with top 60: **misses there** |
| K4 | my coarse net 0.7% at worst; B = 100's nets with top 60: Eudoxie, holds | 1% | holds |
| K5 | cut 0.03 on all legs: 0.5 and 0.4% of the transfer between bands of ky, which is **1.9 and 1.6% of the production**. No cut: 12% of the transfer (`k5_nocut.log`), 55% of the production | 1% **of the production** (frozen) | **misses**; with the cut it holds only on 1% of the transfer, a line changed without a ruling |
| K6 | u = 0 at the wall: I 28% low, K3 36 to 83%; loss on fewer partners: 200% | must miss | misses |
| K7 (T3) | see below | 1% | **misses against the second hand**; cause traced in part |
- **My error in K2a.** The first log left out the first height's phase in the script's last step; the comparison found it, so K2a isn't blind. Then y0 decided: halving it from 0.03 brought the worst entry from 9 to 3%. dp and directions did little.
- T2 as first written jumps at k_z = 0 (1.8% off with 10 directions); on the smooth T2s single pairs agree with a direct sum to 5e-6.
- K5 was measured against the transfer because a made-up state isn't steady. The frozen line is the production; the judge's figures for it are in the table (`judge/log_layer_report_audit.md`).

## The cut of slow partners: no setting meets K3 and K5 together
q(x) = x²/(x² + c²) on both heights turns R into q R q. On the partners alone it leaves 57% of the transfer over; on the wave's own R in the loss as well, 0.5%. But that turns a uniform slip of the wave into a shear, and the loss then feeds slips near ky ~ c (`cut_and_slip.py`). Any factor of height on the wave's own leg does so. Without a cut slips are safe, but the transforms see p^-2 stop at its largest value; that this causes the 12% is my guess, not tested. A factor of the triangle's shape alone would keep both and doesn't factorise, so it needs another way of summing.

## K7 and T3h
- **K7, my own two nets** (`k7.log`; 0.14/0.7, y0 0.01, 6 directions, dp 0.1, and 0.12/0.6, 0.005, 8, 0.07; 4 steps): h within 0.04%; G R G^H mostly within 0.3% (up to 0.5% for f3 at age 2; at t = 0.1, age 2 up to 16% where almost nothing is left); Y with the cap within 0.6%, but for f5 at t = 1.5 (2%) and f1, f3 at t = 0.1 (2 and 13%).
- The cap takes 5.3% in the limit, so strength 1 stands. **Its step is first order:** from 8 steps between ages to the limit 1.6% at worst (`k7_limit.log`). A march of 8 steps on the fine net was stopped by hand.
- **T3h** (`t3h.log`; 0.14/0.7 and 0.12/0.6): h with A given within 0.034% between nets, J within 1e-5.
- **The reading of the cut isn't K7's gap** (Honorine, after T3h was compared): both programs multiply by the cut and then project, and with A given they agree within 0.13% in h. Not projecting would move h by up to 3.9%. The second hand's small basis is of the right size for the gap in h for f1, for part of it for f5, not for f2 and f3 (`compare/t3h.log`).
- `low=True` (Eudoxie): same printed numbers, 3.2 GB instead of 9.9 on K7's coarse net.
- `lasting()` prints top(0), top(mu) and the survivors against age; tried on a made-up h only.

## Time
Count for B = 100 with 117 heights, 10 directions, 27 ages (`timing.py`): gain and loss 2.9 core minutes, h 5.4 a repetition, G 0.4, cap 5.3; so 19 for an evaluation with 2 repetitions, 73 with 12. Whole evaluations: Eudoxie's `k4_eudoxie/followup.md`; the fine net doesn't fit 15 GB.
