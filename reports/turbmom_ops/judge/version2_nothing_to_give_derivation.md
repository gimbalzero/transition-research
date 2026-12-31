JUDGE REPORT  mode=DERIVATION  items=v2_nothing_to_give (A), v2_timed_family_shear (B)  commit=45b761a  (Sunniva)

VERDICT
**A: UNSOUND** as the missing guarantee of the eighth form. Its arithmetic and logs are right. **B: SOUND WITH LIMITS.**
Reason for A: in the page's own first case (round 1/3) the rule stays small only until the test stops at 20 time units. After that it removes 10 to 46% of the exchange, far over the page's drop line.

FINDINGS, A
1. [decides] **The test stopped too early.** Round 1/3, page's program, followed to 60. Share removed per 5 time units:

| Step | 15-20 | 20-25 | 25-30 | 30-35 | 35-40 | 40-45 | 45-50 | 50-55 | 55-60 |
|---|---|---|---|---|---|---|---|---|---|
| 0.2 (memory 20) | 7 | 22 | 23 | 7 | 32 | 4 | 43 | 22 | 38 |
| 0.1 (memory 10) | 4 | 14 | 11 | 23 | 17 | 41 | 10 | 46 | 40 |

 The state isn't steady, and without the rule the run blows up. By the page's words ("above that the rule is a crutch and is dropped") this form is dropped, although mark 4 was met as written.
2. [decides] **Stronger turning also breaks the line.** Round 3/10 is on the eighth form's own case list but was left out here. Share 72% and 74% (steps 0.1, 0.05; second half of 10 units); same with memory 16. At times everything is switched off. Caution: one wave pair then holds 83% of the energy, and the average state differs only 4% from the run without the rule. Six other cases stay at or below 7%.
3. [decides] **The rule is incomplete as written.** Unstated:
 - a triad that takes at two empty members (program: roughly the smaller factor);
 - a swirl that is wholly empty, so "the direction v" isn't unique;
 - **whether the three-swirl correlation is cut too.** The program cuts what it delivers but lets it live on at full strength. Cutting it as well lowers the share from 3.5% to 0.6%, and to 0-6% over 60 units. That is another equation.
4. [limits] **Continuous limit.** At an empty direction the linear motion gives nothing at first order, so the condition is on the exchange alone: factor = given / taken. That needs no time step. In steady state: exchange along v is zero, or the factor is one. Factors at a given instant: 400 made-up sets with three empty swirls gave no second solution from random starts. By hand, two swirls that feed only each other allow both "all on" and "all off", so "largest factors" must be written in. Uniqueness of the motion in time, and of a steady state, is unproven.
5. [limits] **It asks less than its own sentence.** If a swirl has no motion along v, every triple average containing that component is exactly zero, triad by triad, givers included. The rule only stops the net loss. In round 1/3, triads still exchanged about 10% of the wave's traffic along empty directions.
6. [limits] **Physics.** In plain words it assumes: when a swirl runs empty, all triads drawing on it weaken at once by the same fraction, also for their other members. Nothing in the equations says so. It is a numerical repair until shown otherwise. Exact simulation would count for it if takers weaken alike near empty directions, against it if unequally or if givers weaken too.
7. [limits] **Who is cut matters.** Shares at step 0.2:

| Choice | round 1/3 | largest waves 1/3 | round 3/3 |
|---|---|---|---|
| page's program | 6.4 | 9.4 | 3.5 |
| takers alike, solved exactly | 3.5 | 5.1 | 2.8 |
| biggest taker first | 4.3 | **15.7** | 1.8 |
| correlation cut too | 0.6 | 1.1 | 0.2 |

 The average state moves by up to 6%, main-flow supply by under 1%.
8. [limits] **Mark 3** fails as written. Cause in round 1/3: at step 0.2 the program cuts too much. Solved exactly the share is 3.5% and 3.8% (steps 0.2, 0.1); at 0.1 the program agrees with it. So the limit reading is fair there.
9. [limits] **The share is a poor measure.** The second-half average hides early action (largest waves 0/0: "0.0%", yet 29% at one moment).
10. [minor] **Holds:** energy (whole triads cut); non-negative (to 1e-11); uniform carrying, also where the factor is below one (the page claims less); round states with all swirls non-empty, and weak shear on them, untouched. Where it cuts, exact linear motion is lost.
11. [minor] **Program right:** fading, both orders of the source (own Monte Carlo: ratio 1.007 +- 0.008), ages, splitting, grouping, mirror waves. Larger box (|k|² <= 14), 16 units: 0.2% and 3.3%, too short.

FINDINGS, B
1. **Rebuilt with own coefficients, motion and grid:** 2.8969 / 6.6863 and 1.1348 / 0.3500. +131% and -69% follow. The half-memory timing is right at first order.
2. [limits] **"No change of timing mends both" is too strong.** True for one common factor. A factor that depends on triad shape can match both numbers (I constructed one, by fitting).
3. [limits] The percentages refer to a partial change. Left out are the shear's change of memory and of the state. Both add equally to the two sides: the absolute gaps stay, the percentages move.
4. [limits] Other memory laws (k^0.5, k^1): +70/-61% and +564/-130%. Never near 10%.
5. **Decides:** this family, half-memory timing, state-blind noise, misses the exact-motion closure in weak shear. Not: that the closure is right, the effect on shear stress, or state-reading noise.

READY FOR A PAPER WALL VERSION? No. Cheapest first:
 1. State finding 3's choices, the correlation above all.
 2. The same box with moving wave vectors and viscosity, to a steady state: does the share stay small?
 3. Between walls a swirl has endlessly many directions, many nearly empty: does the rule have a limit as resolution grows?

MAY BE CLAIMED
- "In a small box with fixed wave vectors, cutting whole triads keeps energy and non-negative averages; over 20 time units it removed 2 to 7% of the exchange in five of seven cases (finer steps), about none in two."
- "Followed to 60 units, one of these cases exceeds the 10% drop line."
- "With half-memory timing, the one-time family misses the exact-motion closure's first-order response to weak stretching by +131% and -69%, memory and state changes left out."
MAY NOT BE CLAIMED
- That the rule is physics, derived, rarely active, or safe in steady or strongly turning flow; that the eighth form is now usable; that the sentence "no swirl gives away motion it doesn't have" is refuted.
- "No change of timing mends both"; that B is a miss against measurement.

RAN (this directory): B replayed (log identical); two long-log cases replayed (agree); rules.py, a1b, a2 to a5, cs, src, uniq, b2, b3. Several took minutes.
NOT CHECKED: the other logs in full; walls; moving wave vectors; viscosity; published limiters; 3/10 at step 0.025 beyond 8 units (45% there, still rising).
