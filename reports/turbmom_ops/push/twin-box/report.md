# Are a swirl's partners strangers, in a stirred box? (Anneliese, 2026-12-26)
**Judged: upheld with limits (Fabrice), [audit](../../judge/twin_box_result_audit.md).** Four sentences corrected by the coordinator in the judge's wording.

**Word: no decision.**
- Box A, no shear: **no decision.** With guarded random signs, the loss in the unstirred waves differs from the true run by as much as multiplying all true couplings by exp(X) would change it, to first order; X is +0.034 to +0.055 at the four points that count. Their intervals leave out zero. The plan attached no word to that; it describes this one reading in this box and decides nothing. The lines were 0.10 for "they matter" and 0.05 for "small".
- Box B, weak shear: Small here, as the plan defines it: no change of -uv was measured, Y = +0.01 with 0 inside both intervals and no end beyond 0.023. Y isn't in units of coupling and can't be set beside X. Put-back ends a trio's life after about 6 time units, which may itself push Y to 0.
- The joint word needs both boxes, so it is "no decision". By the plan nothing in our work changes, no second box of this kind is run, and the question goes back to paper.
- All checks before and during the run passed. One run, as frozen, nothing rerun.

## What was run
The [plan](../../ideas/round_4/twin_box/plan.md) with W1 to W9 and the program judge's C1 to C3 (`judge/twin_box_program_gate.md`, on the coordinator's branch at 62a821b).
[Program](../../ideas/round_4/twin_box/program/README.md) at 8b430a8; [log](run.log): file hashes, all checks, 888 record hashes, readings. 14 minutes on 4 cores, checks included.

## Box A: X, positive = the twin hands down more
| Net, Re | X guarded | 95% interval | Scatter between sign draws | Counts |
|---|---|---|---|---|
| 1, 4 | +0.036 | 0.026 to 0.046 | 0.014 | yes |
| 1, 8 | +0.055 | 0.044 to 0.066 | 0.013 | yes |
| 1, 16 | +0.043 | 0.020 to 0.067 | 0.027 | no |
| 2, 4 | +0.034 | 0.026 to 0.043 | 0.007 | yes |
| 2, 8 | +0.042 | 0.026 to 0.059 | 0.015 | yes |
| 2, 16 | +0.039 | 0.008 to 0.072 | 0.020 | no |
| side, 8 | +0.049 | -0.000 to 0.100 | 0.045 | no mark by plan |

**Why no decision:** no interval lies beyond 0.10, and at Re 8 those of both nets reach past 0.05.

| No mark hangs on it | X or difference | 95% interval |
|---|---|---|
| Plain signs, net 1; net 2, Re 8 | +0.045; +0.043 | 0.032 to 0.058; 0.027 to 0.059 |
| Plain less guarded, net 1; net 2 | -0.010; +0.002 | -0.024 to 0.005; -0.013 to 0.016 |

## Box B: Y = ln(-uv twin / -uv true), plain signs by birth label
| Net | Y | 95% interval | Scatter |
|---|---|---|---|
| 1 | +0.009 | -0.006 to 0.023 | 0.020 |
| 2 | +0.010 | -0.003 to 0.023 | 0.026 |

-uv does feel the coupling (Z large enough on both nets), so "small" isn't empty. Put-back took under a quarter of the loss.

## Checks in production
| Check | Result | Limit |
|---|---|---|
| Renamed twin, X, 99% | +0.002 (-0.016 to 0.022) | holds 0, inside +-0.05: pass |
| Step halved, change of X, 99%, Re 8 | -0.005 (-0.025 to 0.013) | inside +-0.05: pass |
| the same, Re 16 | -0.008 (-0.049 to 0.035) | pass |
| Step halved, change of Y, 99% | -0.002 (-0.030 to 0.026) | inside +-0.10: pass |
| Energy budget, worst draw | A 2e-6; B pass | 1% |

## Read against the plan's rivals (no word follows from this)
- Box A: no decision. With guarded random signs, the loss in the unstirred waves differs from the true run by as much as multiplying all true couplings by exp(X) would change it, to first order; X is +0.034 to +0.055 at the four points that count. Their intervals leave out zero. The plan attached no word to that; it describes this one reading in this box and decides nothing.
- Its direction is the other way from the plan's guess: the twin hands down more, not less.
- Plain and guarded signs gave no measurable difference at Re 8, the only strength compared; no mark. Carrying by swirls of nearly like size is in both and stays a possible cause.

## Always said (W7)
0.10 was chosen after the six-swirl result and isn't that card's 0.20. In B waves get as short as 0.84 k0 and as long as 2.45 k0 in wave number, so some are less than half as long as others. Agreement of the two nets tests the number of waves only.

## What may not be claimed
- That it was "nearly" either word, or that strangers are proved or excluded.
- That squares-only forms are right, wrong or underivable; anything about form 1c.
- That rings, and not carrying by swirls of nearly like size, cause the effect.
- A size for real flows, walls, long carriers or a long range of sizes. X is no correction factor.

## What changed on the way, all before any flow number
- Four of my own checks were wrong at first; the program wasn't. Percival's second reading led to five fixes (program README).
- The judge raised the draws for the step checks to 512, since noise alone could have failed them; made a failed step check bar "small" in A; and had B's budget printed without its size.

## Not checked
Other processors; whether 20 time units is a long enough start at Re 16 (which doesn't count); one shear and one strength in B. Percival hasn't read the last changes; the judge has.
Records are sealed in this machine only (mode 0600, not encrypted, outside the checkout). If the machine goes they go; hashes, seeds and program stay. Nobody opens them except through `words.report`.
