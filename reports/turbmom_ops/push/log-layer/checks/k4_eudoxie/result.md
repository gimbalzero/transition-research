# K4 on the net of B = 100: result (Eudoxie, 26 December)
**The line is missed in one quantity: the loss at twice the peak (and only there). Gain, h, G (with a remark) and viscous loss hold.** Unjudged. Form 1c wasn't solved; only the made-up field of `../k4.py`.

**The net, as assumed** (not written in plan.md; asked, no answer yet): heights from y0 = 0.02 to y1 = 40, plow 5e-3, AGE as in k4.py.
| | d / step | heights | directions | dp | far | fine |
|---|---|---|---|---|---|---|
| coarse (reproduces `../k4.log` line for line, `repro_coarse.log`) | 0.14 / 0.7 | 112 | 7 | 0.1 | 0.09 | 0.8 |
| fine | 0.1 / 0.5 | 157 | 10 | 0.07 | 0.064 | 0.8 |

**Where the loss peaks**, from the field alone, committed before comparing (`peak.log`): viscous loss ky 7.9, turbulent loss ky 8.4. K4 run at ky 7.9 and 15.9 (nearest nodes: 8.04, 16.07 fine), and at 16.9 (twice the turbulent peak, added afterwards).

## Table: worst over vertical/k = 0, 0.5, 1 (G also 2)
| Quantity | ky | coarse | fine | line | |
|---|---|---|---|---|---|
| gain | 7.9 | 0.20% | 0.20% | 1% | holds |
| gain | 15.9 | 0.09% | 0.11% | 1% | holds |
| gain | 16.9 | 0.16% | 0.16% | 1% | holds |
| loss | 7.9 | 0.08% | 0.08% | 1% | holds |
| loss | 15.9 | 0.98% | **1.09%** | 1% | **misses** |
| loss | 16.9 | **1.46%** | **1.43%** | 1% | **misses** |
| h | 7.9 to 16.9 | 0.05% | 0.05% | 1% | holds |
| G | 7.9 | 0.99% | 0.93% | 1% | holds, close: see below |
| G | 15.9 | 0.04% | 0.02% | 1% | holds |
| G | 16.9 | 0.02% | 0.01% | 1% | holds |
| viscous loss | 7.9 to 16.9 | 6e-8 | 7e-9 | 1% | holds |
| energy held (with viscous loss) | 7.9 to 16.9 | 2e-10 | 4e-13 | 1% | holds |

gain + loss·Q, as a share of the gain: 0.42% at worst (not a K4 line). Logs: `converged_coarse.log`, `converged_fine.log`, `G_*.log`, `visc_*.log`.

## What causes the miss
The program's taper of what a memory answers at the largest waves (`src/turbmom/loglayer.py`, `Pairs.__init__`: `self.top`, a tanh at p / y1 = 0.75, width 0.12; used in `Exchange.tick`, and copied by `k4.answers`). With y1 = 40 it takes 0.3% at p = 16, 4% at p = 23, 12% at p = 28; the loss at ky 16 reaches such answering waves.
- Taper set to 1 (diagnostic, `cause_full.log`): loss at 15.9 and 16.9 falls to at most 0.08% on both nets.
- It does not fall with resolution (coarse and fine agree), so a finer net of the same height doesn't help.

**A second, smaller cause, on the test side:** `k4.answers` builds the partners' memory from vertical wave numbers up to y1 = 40 only. That gives the loss 0.1% too much at ky 16 (`trios_fine.log`, `trios_coarse.log`: 1.10%, 1.04%, as k4.py stands). The table uses 120 (200 gives the same to 0.01%). Proposed repair in `k4.py`, `answers`: `vertical(P.h.y[-1] / 14)` → `vertical(3 * P.h.y[-1] / 14)` with `n` raised from 1200 to 3600, or a uniform net of step 0.1 as in `k4_e.py`. Not tried in that exact form.

**G close to the line at the peak** is the test's window (exp(-((y-1)/w)^8) on the made-up plane waves), not the net: w = 0.6, 0.75, 0.85 give 2.3%, 0.93%, 0.52% on the fine net (`G_window.log`).

## Proposal to Honorine (not adopted, the net is yours)
Raise the top of the net of B = 100 from 40 to 60. With the same d and step, both resolutions, every gain, loss and h number at 7.9 to 16.9 is 0.20% or less (`proposal_y60.log`); peak memory 1.2 and 3.2 GB for the check. G, viscous loss and the run's cost weren't repeated there. The other way, moving the taper, changes the program and wasn't tried. Whether y1 = 40 reaches "where viscosity has emptied the wave" is a separate question that K4 doesn't answer.

## The reference itself (`ref_test.py`, `ref_test.log`)
- Energy sum, wall cut off: left over 8e-8 and 5e-10 of the gain at two resolutions.
- Step: 54/20 against 72/28 points: 0.03% at most. Range of |P| widened (0.01 to 20 Kd): 1e-9.

## Not done, and limits
- G is tested as a matrix that **holds** a given round memory and is read as the program reads it, at partner sizes p = ky. Marching G (dG/ds = (L - h) G, the cap) isn't in it; that is K7.
- Viscous loss is the program's `visc` form on windowed wave packets weighted by the field, not inside a solve.
- Averages (the gain's input) are given to the program as formulas, as in k4.py, so reading them off the net isn't part of this check.
- Nets of B = 200 and 400 not done. The reference is by the same hand as the program, not a second one.
