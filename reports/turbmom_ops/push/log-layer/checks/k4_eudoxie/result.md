# K4 on the nets of B = 100: result (Eudoxie, 26 December)
**The line is missed in one quantity, at one place: the loss at ky 16.9 (twice the turbulent-loss peak): 1.46% coarse, 1.38% fine.** At ky 15.9 (twice the viscous-loss peak) it holds, 0.98% and 0.88%. Gain, h, G and viscous loss hold. Cause: the program's taper `Pairs.top`; of the settings, only the top of the net y1 changes it. Unjudged. Form 1c wasn't solved.

**Nets:** Honorine's provisional ones (`settings.md`): y0 = 0.01, y1 = 40, lowest partner at the lowest row, crowd 1; coarse 0.14/0.7, 7 directions, dp 0.1, far 0.09, fine 0.75 (117 heights); fine 0.1/0.5, 10, 0.07, 0.065, 0.75 (164 heights). K4 needs no ages. Logs in `run_net/`. (A first pass on an assumed net, y0 = 0.02, is in this folder's other logs; it gave the same verdicts except loss at 15.9 fine, 1.09%.)

**Where the loss peaks**, from the made-up field alone, committed before any comparison (`peak.log`: premultiplied in ln ky at height 1): viscous 2 nu int K^2 E: ky 7.9; turbulent (the reference's loss times Q): ky 8.4. K4 at 7.9 and 15.9, and at 16.9, added after I had seen that the loss missed. Reference numbers for these nets were committed before comparing (`refs.log`, commit d88cd8f).

## Table: worst over vertical/k = 0, 0.5, 1 (G also 2)
| Quantity | ky | coarse | fine | line | |
|---|---|---|---|---|---|
| gain | 7.9 | 0.20% | 0.20% | 1% | holds |
| gain | 15.9 | 0.09% | 0.09% | 1% | holds |
| gain | 16.9 | 0.16% | 0.17% | 1% | holds |
| loss | 7.9 | 0.08% | 0.09% | 1% | holds |
| loss | 15.9 | 0.98% | 0.88% | 1% | holds, close |
| loss | 16.9 | **1.46%** | **1.38%** | 1% | **misses** |
| h | 7.9 to 16.9 | 0.05% | 0.05% | 1% | holds |
| G | 7.9 | 0.98% | 0.92% | 1% | holds, close: see below |
| G | 15.9, 16.9 | 0.05% | 0.02% | 1% | holds |
| viscous loss | 7.9 to 16.9 | 6e-8 | 7e-9 | 1% | holds |
| energy held (with viscous loss) | 7.9 to 16.9 | 2e-10 | 4e-13 | 1% | holds |

gain + loss*Q, as a share of the gain: 0.42% at worst (not a K4 line). Loss and G use plane waves to 120 and 160 on the test side (below); with `k4.py`'s own 40 the loss at 16.9 is 1.31% and 1.36% (`trios_*_asis.log`).

## What causes the miss
One setting at a time, coarse net, ky 16.8 (`one_at_a_time.log`): heights step, directions, dp, far, fine, lowest partner and y0 each leave the loss at 1.44 to 1.47%. y1 = 50 gives 0.24%, y1 = 60 gives 0.08%.

y1 enters through the program's taper of what a memory answers at the largest waves (`src/turbmom/loglayer.py:310`, `self.top`, a tanh at p / y1 = 0.75, width 0.12; used in `Exchange.tick`, copied by `k4.answers`). With y1 = 40 it takes 0.3% at p = 16, 5% at p = 23, 30% at p = 28, and the loss at ky 16 reaches such answering waves. With the taper set to 1 on y1 = 40 (diagnostic, `cause_taper.log`), loss at 15.9 and 16.9 is 0.06% on both nets.

**Test side, smaller:** `k4.answers` builds the partners' memory from vertical wave numbers up to y1 only, which moves the loss by up to 0.2%. Proposed repair in `answers`: a uniform set of step 0.1 up to 120, as `k4_e.py` does with ANSTOP=120 (200 gives the same to 0.01%, tried on the first pass).

**G close to the line at ky 7.9** is the window of my test, exp(-((y-1)/w)^8) on the made-up plane waves, not the net: w = 0.6, 0.75, 0.85 give about 2.3%, 0.95%, 0.5% on both nets (`run_net/G_window.log`).

## Proposal to Honorine (not adopted; the net is yours)
Top of the net 60 in place of 40, same everything else. Coarse and fine then hold gain, loss and h at 7.9, 15.9 and 16.9 to 0.21% (`run_net/proposal_y60.log`); peak memory of the check 1.6 and 3.9 GB, 149 heights coarse. Not repeated there: G, viscous loss, K2a, K3, K5, the run's cost. Moving the taper instead changes the program; only "taper off" was tried.

## The reference itself (`ref_test.py`, `ref_test.log`)
- Energy sum, wall cut off: left over 8e-8 and 5e-10 of the gain at two resolutions.
- Step: 54/20 against 72/28 points: 0.03% at most. Range of |P| widened (0.01 to 20 Kd): 1e-9.

## Not done, and limits
- G is tested as a matrix that **holds** a given round memory and is read as the program reads it, at partner sizes p = ky. Marching G (dG/ds = (L - h) G, the cap) isn't in it; that is K7.
- Viscous loss is the program's `visc` form on windowed wave packets weighted by the field, not inside a solve.
- Averages (the gain's input) are given to the program as formulas, as in k4.py, so reading them off the net isn't part of this check.
- Nets of B = 200 and 400 not done. The reference is by the same hand as the program, not a second one.
- The made-up field fixes where "the loss peaks" (its viscous wave number 6 is a choice of k4.py), not the run's state.
