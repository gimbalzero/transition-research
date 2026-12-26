# Plan: like-sized against larger partners at the small sizes (Dashiell, 26 December 2026; draft, not judged, no window run)
**Why:** class S of the plan has its trios at waves 16 to 23.5 and class E at 5 to 12.7. They differ in wave size as well as in partner, so D_S says nothing on partners (judge, `push_memory_measured_amendment_gate.md`, finding 2).
Until this plan has run, S against E gives no word on partners. **Written before any window of sets 4 to 6 was read; it runs whatever they say** (coordinator, 26 December).

## 1. The comparison (`small.py`)
| Class | Legs | Reading |
|---|---|---|
| **T**, like-sized | all three in 16 to 23.5 | energy into 19.4 to 23.5 |
| **s**, partner much larger | two in 16 to 23.5, one in 5 to 8 (the trios of S) | the same |

Same two legs, same reading, only the partner differs: what L and E are at the larger sizes. The reading takes the upper part of the band, since three legs in one band hand it nothing in sum. 19.4 = sqrt(16 x 23.5), as 8 = sqrt(5 x 12.7) for E.
Reading, theory, f, length and cut, groups, draws, words and their lines: as in `plan.md` and `amendment.md`, `firm.py`'s widening by 1.35 included.
**The one answer: D_T = ln f(T) - ln f(s)**, alike inside +-0.14, not alike wholly outside, else undecided; joint only if both speeds agree. s and T also get the plan's words.

## 2. Runs (`run3.py`)
| Set | N, viscosity | Step | Lags | Windows | Use, as set |
|---|---|---|---|---|---|
| 7 | 96, 0.0169 | 0.006 | 20 to 0.24 | @W7@ | 4 |
| 8 | 128, 0.0118 | 0.003 | 20 to 0.24 | @W8@ | 5 |
| 9 | 128, 0.0169 | 0.003 | 20 to 0.24 | @W9@ | 6, resolution of set 7 |

Order 7, 9, 8, after sets 4 to 6. New seeds 71 to 74, 81 to 84, 91 to 94, new spin-ups. Lags are half as far apart, since these trios forget faster: the theory's curves reach 5% at 0.19 (s) and 0.14 (T) at the higher viscosity. At least 20 groups a set.
Windows fixed from a trial of scatter, averages not printed: @TRIAL@

## 3. The weak spot, told beforehand
At these waves viscosity does most of the forgetting. On set 1's spectrum, length / theory would be:

| f | 0.5 | 0.67 | 0.8 | 1.15 | 1.5 | no eddy forgetting |
|---|---|---|---|---|---|---|
| s | 0.824 | 0.913 | 0.957 | 1.021 | 1.051 | 1.099 |
| T | 0.870 | 0.939 | 0.970 | 1.014 | 1.033 | 1.062 |

So "too long" can hardly be told from "holds", and an error of 1% in length is 10% in f for T. T's trios are also weak: their exchange at the start is about 150 times smaller than that of s. The gate is therefore set in f. Set 8, with less viscosity, is the better of the two speeds.

## 4. Gate and checks; lines pushed before their first runs
- `check_small.py`, done: a nudge hands out no energy in sum; the simulation's operators against the theory's sum at lag 0: s 0.996 +- 0.008, T 0.991 +- 0.006.
- `check_small_gate.py`, carrying alone and carrying with viscosity, production's legs, 12 draws, seeds 77 and 78: f and its interval within 0.87 to 1.15, and D_T with its interval within +-0.14. **Any miss: the comparison is given up, not repaired.** @GATE@
- `check_twin3.py`: reading against pairs of true runs in turbulence, 2%. @TWIN@
- Known factor 0.6 put into made-up windows at the planned numbers of windows, 400 repeats: mean f within 2%, and the 95% interval holds the truth at least 90% of the time. @COVER@
- In production: steadiness, k_max eta, set 9 against set 7, halved step on 4 windows, as in section A6 of the amendment.

## 5. What is expected, so that nobody takes it for a blind prediction
If the single memories of set 1 (not audited) simply multiply: f about 0.44 for s and 0.36 for T, D_T about -0.2, T shorter. That estimate is crude; the judge found that the way of multiplying changes f by up to a third at these waves.
Sets 4 to 6 will show S, which holds the trios of s, before these sets are read.

## 6. What each outcome means
| Outcome | Reading |
|---|---|
| D_T alike, both speeds | at the small sizes, the theory errs by the same factor for like-sized and for larger partners; with D_L, the same said at two sizes |
| D_T not alike, both speeds | the theory's error depends on the partner at the small sizes. Not why: a larger partner is a larger wave, with its own memory |
| Undecided, or the speeds differ | said so; no more windows |

May not be claimed: that memories multiply or don't; anything on the far range of sizes, on shear, or for any equation; "holds" on the long side as strong evidence (section 3).
