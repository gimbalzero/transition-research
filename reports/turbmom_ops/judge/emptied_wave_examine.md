# The emptied wave: exact against three forms (Eleonora, examiner, 2026-12-25)

**No cap: FAIL. 1b: FAIL. 1c: FAIL.** Marks unchanged. Each fails for every loaded pair. The miss is there without the cap too.

Energy over the start; stirrers of any polarisation; forms at step 0.025.

| Loaded pair, a t | Total: exact | no cap | 1c | Loaded: exact | no cap | 1c |
|---|---|---|---|---|---|---|
| (1,1,0), 3 | 2.265 | -5% | -13% | 0.180 | +22% | -7% |
| 6 | 7.18 | -22% | -29% | 0.628 | -43% | -49% |
| (1,1,1), 3 | 2.433 | +3% | -6% | 0.104 | +175% | +116% |
| 6 | 7.99 | -17% | -25.1% | 0.696 | -41% | -47% |
| (2,0,0), 3 | 1.641 | +1% | -13% | 0.470 | **negative, -0.076** | -83% |
| 6 | 5.19 | -19% | -30% | 1.115 | -75% | -83% |
| (2,1,0), 3 | 2.016 | -1% | -9% | 0.286 | -54% | -56% |
| 6 | 6.34 | -20% | -26% | 0.347 | -42% | -47% |

**1b equals 1c to 0.0003 everywhere,** so the test doesn't tell them apart. By symmetry both maps are the same for the loaded wave.

**Negative averages** (lowest eigenvalue over the start energy): no cap -0.062 for (2,0,0), -0.015 for (1,1,0), -0.001 for (2,1,0), none for (1,1,1); unchanged when the step is halved. 1b and 1c: none.

## Checks
- Four kinds of waves, one pair of each, round across k (`setup.md`).
- Two sets of 32000 draws differ by at most 0.8% (total) and 1.8% (loaded). Raised from 4000, where some loaded energies differed by 5%, before any form was run.
- Budget closes to 6e-10; two time steps converge to the exponential (2e-5). Sums without draws reproduce the a² parts. The strongest 1% of draws carries at most 4% of the total, but 9.5% for (2,0,0) at a t = 6.
- The four totals, weighted by number of waves, return my first test: g exact 1.898 (then 1.907 ± 0.003; 40000 fresh draws: 1.900 ± 0.001), no cap 1.677.
- Maker's lines agree with `equation.md`. My second program, with its own solution of the least change, gives no cap and 1c to all four printed digits at step 0.1. Halving the step to 0.025 moves the forms by at most 0.0023.

## Unmarked
- **Early times, loaded energy:** at a t = 1 the cap helps: 1c is off by -5, +1, -86, -8%, no cap by -21, -15, negative, -18%. At a t = 2 1c is 26 to 52% off.
- **The cap** acts on the loaded wave from the start to a t of 1.0 to 2.4, then in weaker spells until 4 to 5. Its extra loss rate peaks at 0.9 to 1.3 per unit a t, 3.4 for (2,0,0). It secures non-negative averages but costs 8 to 14% of the total at a t = 6, away from the exact value.
- **The two directions:** at a t = 3, (2,1,0), exact 0.137 along z and 0.149 across; 1c 0.097 and 0.030.
- **Linear polarisation has the same averages but another exact answer:** for (2,0,0) at a t = 6 total 2.26 against 5.19, loaded 0.156 against 1.115. A form that knows only averages can't meet both. All three fail against linear and Gaussian stirrers too.
- **The mark is sharper than in the first test.** There 15% was on the logarithm. The form without cap is linear here, so its first result already implied totals 20% low on average at a t = 6: a pass was out of reach.

## Predictions
Maker: negative without cap (right, three of four); 1c refills 10 to 30% too slowly (it is 47 to 83% low at a t = 6); 1b and 1c within 5% (right). Mine: three failures, 1b = 1c (right); totals of 1c within a few % of no cap (wrong).

## What it doesn't say
Which assumption is wrong: the miss is shared by all three forms. Nothing about mutual action, shear, walls, or 1b against 1c.
