# Does a plane average let a streak feed waves? (Marguerite, examiner; paper test, unjudged)

**Verdict by the fixed marks: KILL.** The exact gain is positive in 12 of 12 cases, but the eighth form is within 25% in **11 of 12** (mark: 10). The seventh form misses in 9 of 12.
The kill rests on the eighth form **with its correlation kept from the start** (T = 0 at release).

Gain D = [energy at St = 2 with streak - without] / start energy. Shell |k| = beta, no viscosity, a Gaussian with the rms given.

| k_x/beta | a beta/S | exact | eighth | seventh | 8/exact | 7/exact |
|---|---|---|---|---|---|---|
| 0.2 | 0.5 | 0.112 | 0.112 | 0.125 | 1.00 | 1.11 |
| 0.2 | 1 | 0.448 | 0.449 | 0.501 | 1.00 | 1.12 |
| 0.2 | 2 | 1.769 | 1.782 | 2.039 | 1.01 | 1.15 |
| 0.4 | 0.5 | 0.058 | 0.056 | 0.126 | 0.98 | 2.18 |
| 0.4 | 1 | 0.248 | 0.233 | 0.515 | 0.94 | 2.08 |
| 0.4 | 2 | 1.122 | 1.043 | 2.223 | 0.93 | 1.98 |
| 0.6 | 0.5 | 0.062 | 0.063 | 0.149 | 1.02 | 2.41 |
| 0.6 | 1 | 0.233 | 0.246 | 0.573 | 1.05 | 2.45 |
| 0.6 | 2 | 0.980 | 0.914 | 2.124 | 0.93 | 2.17 |
| 0.8 | 0.5 | 0.057 | 0.060 | 0.112 | 1.06 | 1.98 |
| 0.8 | 1 | 0.194 | 0.228 | 0.425 | 1.18 | 2.20 |
| 0.8 | 2 | 0.612 | 0.769 | 1.506 | **1.26** | 2.46 |

## Other readings (within 25%, of 12)
| Reading | eighth | seventh |
|---|---|---|
| streak's direct work instead of gain | 12 | 3 |
| streak a Gaussian field (Rayleigh amplitude) | 12 | 3 |
| broad wave spectrum (coarse grid, not converged) | 12 | 3 |
| present state for the past one, lag since the start | 12 | (its own rule) |

- **Seventh form as written** (endless lag) has no finite value without viscosity: motion with v_z = 0 never fades. With nu beta²/S = 0.01 and 0.003 it is 5 to 20 times too high in the 4 cases finished before the time limit; the other 8 weren't run.
- **Eighth form with lag reaching back before the start:** tried after the numbers above were known. Results change by orders of magnitude as the lag grows. So item 3 as literally written gives no answer here; only the kept-memory equation, which the judge named as its equivalent, can be tested.

## Smallest strength, no mark
At 0.5 the eighth form agrees within 6%. As a goes to 0 it equals the exact a² coefficient (0.2545 at k_x = 0.6). The seventh doesn't (0.603): it is not a correct second-order closure under shear, because shear is missing from its memory. Without shear all three agree (0.3200).

## What the kill does and doesn't mean
- **The test hardly touches the fading.** With fading switched off the eighth form gives nearly the same (0.772 instead of 0.769 in its worst case; also 11 of 12). Even the exact gain nearly follows a²: scaled up from 0.5 it is within 25% in 7 of the 8 stronger cases. St = 2 mostly tests second order with exact shear.
- The kill says a plane average *can* let a streak feed waves at St = 2. It doesn't support the fading rule.
- The eighth form makes slightly negative averages even here: down to -0.03 of the start energy on the shell, about -1 of a wave's own start energy in the broad spectrum.

## Later times (Ada's addition, no mark)
Ratio to exact, eighth / seventh, finer runs:

| k_x | a | St = 4 | St = 8 |
|---|---|---|---|
| 0.2 | 0.5, 1, 2 | 0.97, 0.94, 1.05 / 2.0, 2.1, 2.6 | 1.24, 1.56, (2.1) / 12, 15, (19) |
| 0.4 | 0.5, 1, 2 | 1.06, 1.03, (0.45) / 5.3, 5.1, (2.2) | 1.22, 1.255, (0.2) / 7.8, 7.3, (1.9) |
| 0.6 | 0.5, 1, 2 | 1.09, 1.18, 0.63 / 4.0, 4.1, 2.2 | 1.38, 2.03, 1.51 / 9, 11, 11 |
| 0.8 | 0.5, 1, 2 | 1.14, 1.47, 2.13 / 3.9, 4.8, 7.4 | 1.55, 3.1, 7.1 / 11, 18, failed |

- **The eighth form drifts off:** within 25% in 8 of 12 at St = 4 and in 2 of 12 at St = 8, mostly too high.
- Brackets: the exact average is not converged there. Rare very strong streaks carry it, and it rose 33 to 68% with a longer tail. Several others move 3 to 8% between resolutions, over the 2% limit. "Failed": program unstable.

So agreement at St = 2 says little about the memory.

## Checks
- Energy budget 4e-9. No streak: Townsend's solution to 1e-9. No shear: v_z = 0 motion keeps its energy (3e-11).
- a² coefficient against a separate expansion: equal to four decimals, wave by wave.
- Fading: formula against a general program 2e-16; round stirrers give Kaneda's k p J(p/k) E, all digits.
- Two resolutions, the 12 cases: exact 0.03%, eighth 0.4%, seventh 0.6%.

**Predictions:** eighth 5 to 8 of 12: wrong. Seventh mostly missing: right.

Scripts and logs beside this file.
