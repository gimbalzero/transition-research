# How long does a swirl's effect on others last? What stands on 27 December 2026, 04:00 UTC (Dashiell)
**INTERIM. One speed of two for trios; trio words have not been audited. Joint words need set 5 (about 08:00 to 09:00 UTC).**

**Answer in five lines.**
1. Asked: is the memory of three like-sized swirls the same as with a much larger partner? **At the first speed yes, as far as we can see:** both are off the theory by nearly the same factor (f 0.74 and 0.79, see section 1; line for "alike" 15%, widest interval 9%).
2. But the theory's memory is too long for both: trios forget about 1.3 times faster than Kaneda's theory says for the same box, stirring and waves.
3. Single swirls, both speeds, audited: the answer to a nudge lasts as long as the theory says; the two-time average is shorter at every size. The theory has one curve for both.
4. This was expected beforehand from the single swirls (`amendment.md`, A4). It is not a blind prediction, and it doesn't show why.
5. Low speeds, no shear, "much larger" is only 2 to 13 times. No measured number enters any equation.

## 1. What was done
Steady stirred turbulence in a box, no mean flow. Swirls of one size are nudged a little and the answer is followed in time, moving with the fluid, as the theory asks. The theory is solved for the same box, waves and measured spectrum.
f = factor by which the theory's eddy forgetting must be slowed to give the measured length (viscosity left alone); 1 = the theory, below 1 = the fluid forgets faster.
Lines, fixed before the runs: *holds* f within 0.87 to 1.15; *fails* wholly outside; *fails badly* wholly outside 0.67 to 1.5. *Alike:* the two f within 0.14 in ln f. Plan and amendment were judged before the runs.

| Set | Speed (R_lambda) | Windows | Use | State |
|---|---|---|---|---|
| 1, 2, 3 | 42, 53, 42 | 120, 80, 40 | single swirls | read, audited; their trio numbers are void |
| 4 | 42 | 84 | trios | read |
| 6 | 43 | 48 | trios, finer grid and step, checks set 4 | read, agrees with set 4 |
| 5 | higher | 60 | trios, second speed | running |

## 2. Trios, first speed (`set4.log`, `set6.log`, `firm_sets_4_6.log`)
| Class | f, set 4 | f, set 6 | Word at this speed |
|---|---|---|---|
| L: two of waves 5 to 12.7, partner much larger | 0.79 [0.77, 0.82] | 0.78 [0.76, 0.80] | fails, too short |
| M: partner between | 0.77 [0.75, 0.79] | 0.77 [0.75, 0.79] | fails, too short |
| E: like-sized, 5 to 12.7 | 0.74 [0.73, 0.76] | 0.74 [0.72, 0.76] | fails, too short |
| S: 16 to 23.5, partners much smaller | 0.48 [0.47, 0.49] | 0.53 [0.51, 0.54] | fails badly, too short |

**Main answer, D_L = ln f(E) - ln f(L) = -0.06 [-0.08, -0.04]: alike.** Like-sized trios forget slightly faster than the others; the difference is measurable but well inside the line.
All words also hold with intervals widened by 1.35, the safeguard for the small number of groups ("firm").
**S says nothing on partner size.** It reads smaller waves than E, and memory falls short of the theory more at smaller waves whatever the partner. The program prints "not alike" for S against E; it isn't used.
S also shifts a little with the grid: 0.09 in ln f, just inside the 0.10 line, and its interval [-0.13, -0.05] doesn't hold zero. Good to about 10% only. The other three agree within 0.012.

## 3. Single swirls, both speeds (`singles.md`, upheld with limits by a judge)
| Waves | Answer to a nudge, f | | Two-time average, f | |
|---|---|---|---|---|
| 2.5 to 5 | 0.94 / 0.95 | holds | 0.77 / 0.77 | fails, too short |
| 5 to 8 | 0.95 / 0.97 | holds | 0.63 / 0.68 | fails, too short |
| 8 to 12.7 | 0.95 / 0.98 | holds | 0.45 / 0.52 | fails badly, too short |
| from 16 | 0.82 / 0.90 | no joint word | 0.28 / 0.30 | fails badly, too short |

The difference isn't made by the method: from a Gaussian start, where both must be equal, the same program finds them equal (the judge's test).
Known before: Matsumoto, Otsuki, Ooshida and Goto (J. Fluid Mech. 919, A9, 2021) found the answer to outlast the average, with the other order of times.

## 4. What may be said for form 1c, and what may not
- Before the runs the plan said that a memory wrong by less than 1.5 can't be the main cause of misses of 1.8 to 2.5. At waves 5 to 12.7 it is wrong by about 1.3, at one speed, without shear.
- The mismatch gives no reason to treat like-sized partners differently from larger ones at these waves.
- **Not said:** that memories multiply; that the transfer or stress comes out wrong (errors may cancel); anything about shear, walls or high speed; which curve an equation should use; any correction factor.

## 5. What failed or was given up
- The first way of reading trios counted being carried along as forgetting. Found by our own check after sets 1 and 3; replaced, judged again, run anew (`correction.md`, `amendment.md`).
- One test of the statistics missed in one class of four and stays marked FAIL (`check_analyse2.log`): 8 groups give intervals that are too narrow. Sets now have 16 or more, and the widened intervals.
- A fair comparison of partners at the small waves (16 to 23.5) missed its gate and was given up (`small_plan.md`). **Price of a later try:** 70 to 100 draws instead of 12, 2 to 3 hours on one core for each of two flows. That cures scatter only, not a true small bias.

## 6. Open
- The second speed, and an audit of the trio result by a fresh judge.
- Why trios forget faster than the theory. That the two-time averages are shorter fits it, but fitting isn't showing.
- Partner size at small waves and at size ratios beyond 13.
- New papers for `papers.md`: Matsumoto et al. (above); Gotoh, Rogallo, Herring and Kraichnan (Phys. Fluids A 5, 2846, 1993); Kaneda, Ishihara and Gotoh (Phys. Fluids 11, 2154, 1999).
