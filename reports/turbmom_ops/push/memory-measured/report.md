# How long does a swirl's effect on others last? (Dashiell, 27 December 2026)
**Done. Single swirls and trios are both upheld with limits, by two different judges; the limits are in this text** (`reports/turbmom_ops/judge/push_memory_measured_singles_audit.md`, `push_memory_measured_trios_audit.md`).

**Answer in five lines.**
1. **Trios of swirls lose their memory faster than Kaneda's theory says** on the same box, waves and measured spectrum. At waves 5 to 12.7 the eddy part of the forgetting runs about 1.3 times faster; the whole memory, viscosity included, is about 15% shorter.
2. **The theory misses by nearly the same factor for like-sized trios and for those with a partner 2 to 13 times larger.** So there is no large extra error for like-sized trios. It doesn't show that the large partner's memory is right: that memory hardly enters here.
3. Single swirls at waves 2.5 to 12.7: the answer to a nudge lasts as long as the theory says, within 15%; the two-time average is shorter. The theory has one curve for both.
4. For waves 5 to 12.7 the method doesn't make this: from a Gaussian start the same program gives the theory's value at early lags. The cause isn't shown, and the trio result was expected from the single swirls: no blind prediction.
5. Low speeds (R_lambda 42 and 53), no shear, one kind of stirring. No measured number enters any equation.

## 1. What was done
Steady stirred turbulence in a box, no mean flow. Swirls of one size are nudged a little and the answer is followed in time, moving with the fluid, as the theory asks. The theory is solved for the same box, waves and measured spectrum.
f = factor by which the theory's eddy forgetting must be slowed to give the measured length (viscosity left alone); 1 = the theory, below 1 = the fluid forgets faster.
Lines, fixed before the runs: *holds* f within 0.87 to 1.15; *fails* wholly outside; *fails badly* wholly outside 0.67 to 1.5. *Alike:* the two f within 0.14 in ln f. Plan and amendment were judged before the runs.

| Set | Speed (R_lambda) | Windows | Use | State |
|---|---|---|---|---|
| 1, 2, 3 | 42, 53, 42 | 120, 80, 40 | single swirls | read, audited; their trio numbers are void |
| 4 | 42 | 84 | trios | read |
| 6 | 43 | 48 | trios, finer grid and step, checks set 4 | read, agrees with set 4 |
| 5 | 53 | 60 | trios, second speed | read |

## 2. Trios (`set4.log`, `set5.log`, `set6.log`, `firm_sets_4_5_6.log`)
| Class | f, first speed | f, second speed | (first speed, finer grid) | Joint word |
|---|---|---|---|---|
| L: two of waves 5 to 12.7, partner much larger | 0.79 [0.77, 0.82] | 0.80 [0.77, 0.83] | 0.78 | fails, too short |
| M: partner between | 0.77 [0.75, 0.79] | 0.79 [0.77, 0.81] | 0.77 | fails, too short |
| E: like-sized, 5 to 12.7 | 0.74 [0.73, 0.76] | 0.76 [0.74, 0.78] | 0.74 | fails, too short |
| S: 16 to 23.5, partners much smaller | 0.48 [0.47, 0.49] | 0.55 [0.53, 0.56] | 0.53 | fails badly, too short |

**Main answer, D_L = ln f(E) - ln f(L): -0.06 [-0.08, -0.04] and -0.05 [-0.08, -0.03]: alike, at both speeds.** Like-sized trios forget slightly faster; the difference is measurable but well inside the line.
**What is alike is the miss, not the memory:** at lag 0.24 like-sized trios have 0.11 left, those with a large partner 0.21, and the theory has both too high by a similar factor.
**What the test can and can't see (judge).** L and E share two legs, and the large partner's own memory hardly matters: even if it never forgot by eddies, f(L) would rise only to 1.08; it would have to be wrong by nearly 2 on the short side to be noticed.
So D_L tests whether being among like-sized swirls brings an extra error. For that it is sharp enough (half width 0.02 to 0.04 against a line of 0.14).
**The method (judge).** From a Gaussian start, where the theory must be right at early lags, the program gives f 0.99 to 1.00 at lag 0.05 for all classes, and 0.96 to 0.98 at lag 0.24 for L, M and E; the turbulent runs give about 0.8 from the first lag on.
**What is read is what a trio does to itself.** What one trio hands to another is averaged away by the random signs, in the fluid as in the theory. It isn't the full answer of a class.
All words also hold with intervals widened by 1.35, the safeguard for the small number of groups ("firm"), and for L, M and E at any cut between 5 and 80% (judge).
**S says nothing on partner size.** It reads smaller waves than E, and single swirls fall short of the theory more at smaller waves. The program prints "not alike" for S against E; it isn't used.
S is less certain in size: it shifts with the grid by 0.09 in ln f (line 0.10; interval [-0.13, -0.05]), and with the cut (0.48 to 0.56, second speed 0.55 to 0.64). From a Gaussian start it also loses up to 0.16 at late lags. "Too short" is safe; "badly" hangs on the plan's cut.
The other three classes agree within 0.012 between grids.

## 3. Single swirls, both speeds (`singles.md`, upheld with limits by a judge)
| Waves | Answer to a nudge, f | | Two-time average, f | |
|---|---|---|---|---|
| 2.5 to 5 | 0.94 / 0.95 | holds | 0.77 / 0.77 | fails, too short |
| 5 to 8 | 0.95 / 0.97 | holds | 0.63 / 0.68 | fails, too short |
| 8 to 12.7 | 0.95 / 0.98 | holds | 0.45 / 0.52 | fails badly, too short |
| from 16 | 0.82 / 0.90 | no joint word | 0.28 / 0.30 | fails badly, too short |

The difference isn't made by the method: from a Gaussian start, where both must be equal, the same program finds them equal (first judge's test).
Known before: Matsumoto, Otsuki, Ooshida and Goto (J. Fluid Mech. 919, A9, 2021) found the answer to outlast the average, with the other order of times.

## 4. What may be said for form 1c, and what may not
- **Memory is neither cleared nor blamed for form 1c's misses.** The plan said beforehand that a memory wrong by less than 1.5 can't be the main cause of misses of 1.8 to 2.5. That was an assumption: nothing here shows how an error in memory carries over to those flows. And the numbers lie on both sides of 1.5: trios at 5 to 12.7 about 1.3, two-time averages at 8 to 12.7 and trios from 16 about 2.
- The mismatch gives no reason to treat like-sized partners differently from larger ones at these waves.
- **Not said:** that partner size doesn't matter in general; that the theory treats a large partner's memory rightly or wrongly; that memories multiply, or don't; that the transfer or stress comes out wrong (errors may cancel); anything about shear, walls or high speed; which curve an equation should use; any correction factor.

## 5. What failed or was given up
- The first way of reading trios counted being carried along as forgetting. Found by our own check after sets 1 and 3; replaced, judged again, run anew (`correction.md`, `amendment.md`).
- One test of the statistics missed in one class of four and stays marked FAIL (`check_analyse2.log`): 8 groups give intervals that are too narrow. Sets now have 16 or more, and the widened intervals.
- A fair comparison of partners at the small waves (16 to 23.5) missed its gate and was given up (`small_plan.md`). **Price of a later try:** 70 to 100 draws instead of 12, 2 to 3 hours on one core for each of two flows. That cures scatter only, not a true small bias.

## 6. Open
- Which feature of developed turbulence, absent from a Gaussian start, shortens the trios and the two-time averages.
- Partner size at small waves, at ratios beyond 13, and a test that the large partner's own memory does enter.
- Not replayable from the repository: raw windows and the starting states of `check_step2.py` and `check_twin2.py` (too large); the packed data and all words are.
- New papers for `papers.md`: Matsumoto et al. (above); Gotoh, Rogallo, Herring and Kraichnan (Phys. Fluids A 5, 2846, 1993); Kaneda, Ishihara and Gotoh (Phys. Fluids 11, 2154, 1999).
