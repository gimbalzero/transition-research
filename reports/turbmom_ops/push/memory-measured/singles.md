# Single swirls: how long a nudge and a swirl's own past last (Dashiell, 26 December 2026; **upheld with limits**, `reports/turbmom_ops/judge/push_memory_measured_singles_audit.md`, Lisbet, on commit 2ce420c; the limits are in this text)
**Answer in five lines.** In the box, moving with the fluid, the answer to a nudge lasts as long as Kaneda's theory says (within 15%) at waves 2.5 to 12.7, at R_lambda 42 and 53.
The two-time average is shorter than the theory at every size, more so at smaller ones. The theory has one curve for both, so it can't be right for both here. The difference is not made by carrying, the window, the number of runs or the reading.
At the smallest waves (from 16) the answer fails at the lower speed and holds at the higher: no joint word.
Known before: Matsumoto et al. (2021) published that the answer outlasts the average, with the other order of times. Not found published in five searches: the theory's own order, and the comparison on the box's own waves.
Low speeds, one kind of stirring; nothing on trios, shear or any equation.

## 1. Results (`set1.log`, `set2.log`, `set3.log`, `joint_sets_1_2_3.log`; words and lines of `plan.md`, frozen before the runs)
f = factor by which the theory's eddy forgetting must be slowed to give the measured length; 1 = the theory. 95% intervals: 40 and 28 groups.

| Waves | Answer, set 1 / set 2 | Joint word | Two-time average, set 1 / set 2 | Joint word |
|---|---|---|---|---|
| 2.5 to 5 | 0.94 / 0.95 | holds | 0.77 / 0.77 | fails, too short |
| 5 to 8 | 0.95 / 0.97 | holds | 0.63 / 0.68 | fails, too short |
| 8 to 12.7 | 0.95 / 0.98 | holds | 0.45 / 0.52 | fails badly, too short |
| from 16 (to 23.5 / to 31.5) | 0.82 / 0.90 | none | 0.28 / 0.30 | fails badly, too short |

ln f(answer) - ln f(average), no word in the plan (`diff_singles.log`): **+0.2, +0.4, +0.7, +1.1 from large to small waves with the plan's cut; +0.2, +0.3, +0.4, +0.6 when only early lags are used** (judge, cut where the theory is at 80%). Never quote the size without its measure.
The sign is the same in all 12 chains. Below zero the average can't be matched by any curve of the theory: there f is an index of length, not a factor by which forgetting is faster. 'Fails badly' doesn't hang on that stretch (f 0.51 / 0.55 and 0.36 / 0.39 with it set to 0).
Set 3 (finer grid and step) passes the plan's resolution check against set 1 for every curve. From 16 this isn't like with like: the band ends at 23.5 in set 1 and 31.5 in set 3, so +1.1 is good to about 0.1 only.
'Holds' means within 15%, not equal: in set 1 the answer is 2 to 6% short in f, and that is measurable. All sets steady within 2%.
Trio rows in these logs are void (`correction.md`).

## 2. Could the difference be made by the method?
**No. The decisive test is the judge's:** from a Gaussian start field answer and average must be equal at every lag, exactly, whatever flow follows, carrying and window included. My program, given such a start with set 1's spectrum, finds them equal:

| Waves | ln(answer / average), whole-window lengths, moving: Gaussian start | the same, set 1 |
|---|---|---|
| 2.5 to 5 | +0.002 +- 0.008 | +0.128 |
| 5 to 8 | +0.011 +- 0.010 | +0.317 |
| 8 to 12.7 | +0.004 +- 0.009 | +0.558 |
| 16 to 23.5 | +0.015 +- 0.037 (6 draws) | +0.725 |

So the difference comes from the flow being developed turbulence and not Gaussian. One viscosity, a coarser step than the sets.

| Doubt | What there is |
|---|---|
| Carrying by large swirls counted as forgetting | `check_singles.py`: in one steady large flow, lines pushed before the run, 10 draws: f of answer and average 0.92 to 1.06 at all four sizes, ln of their ratio at most 0.03; all 12 lines hold. Limit: there both obey the same linear equation, so it shows that the two readings are alike and free of carrying, not what a swirl's own history adds in turbulence. It also bends f by up to 8%, at the smallest waves |
| Finite window | Lengths stop where the theory's curve is at 5%, inside the window at waves above 8 (in set 2 the theory is still at 7% at the end for 8 to 12.7). Below, the theory still has 11% (5 to 8) and 26% (2.5 to 5) left at the end of the window in set 1: those rows are lengths up to the end of the window. The averages go below zero inside it (to -0.06 at 8 to 12.7, -0.08 from 16, in set 1), and the length counts that as shortness |
| Finite number of runs | 120, 80 and 40 windows; the difference keeps its sign and size in all three sets |
| Particle grid of N/2 points | waves only below N/4; set 3 has the finer grid |
| Reading along nudged paths | `check_run.py`: against pairs of true runs, 0.35%. The answer with paths not nudged is longer still, except at 2.5 to 5 |
| Stirring | acts on waves up to 2.5 only, not on the sizes read |

## 3. What looks odd: not a fault, cause not shown
The two-time average hardly changes when carrying is taken out: length 0.164 in the moving frame, 0.151 at fixed points (set 2, waves 8 to 12.7). The answer does: 0.267 against 0.107.
At fixed points the answer agrees with pure sweeping by the large swirls at 8 to 12.7 (0.107; it is about 10% longer at 5 to 8 and 25% at 2.5 to 5), and the average lasts about 40% longer than that (`sweeping.log`; whole-window areas).
So answer and average differ in both frames, in opposite directions. **A guess, not shown:** at these low speeds part of the small waves belongs to the shape of larger swirls, stays with them at fixed points, and is bent out of shape in the moving frame, while an independent nudge is simply carried.
The judge's test excludes a fault in the reading: from a Gaussian start the average is 0.258 moving and 0.107 at fixed points, in set 1 0.154 and 0.158. The developed state shortens it in one frame and lengthens it in the other. Which structures do that is not shown.
Gotoh et al. (1993) report averages that decay slower when moving with the fluid. Ours are about equal in length; the moving curve is higher at early lags and goes below zero later.

## 4. My own slip
I first took the line "three, moving frame" of `check_carry.log` as support for the single curves. It isn't: 0.747 at the last lag, the theory 0.902. `check_singles.py` was written because of it, and `check_slip.py` found the cause afterwards: the average there still held the large flow, with the weak field at 1e-15 of its energy. Single draws give -0.8 to 3.0; with the large flow taken out the average is 0.977, the theory 0.966. So it was noise.
In turbulence the large swirls are left in as well; there the scatter they bring is in the intervals.

## 5. What follows for a theory that uses one curve for both, and what doesn't
- In a developed flow like this one, answer and average can't be taken as equal. Kaneda's curve on the measured spectrum describes the answer, within 15% at waves 2.5 to 12.7, and not the average.
- **It does not follow** that such a theory gives a wrong transfer, that its errors don't cancel, that two curves would repair it, which curve a closure should use, or that the same holds at high speed.
- Nothing on trios, stress, shear or walls. No measured time enters any equation.
