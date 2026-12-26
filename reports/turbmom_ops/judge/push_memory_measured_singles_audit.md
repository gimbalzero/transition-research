JUDGE REPORT  mode=AUDIT  item=push/memory-measured/singles.md  commit=2ce420ca6183fcc7e0b0fa50218d0db7d6319f43
Judge: Lisbet. Files named without a path are in reports/turbmom_ops/push/memory-measured/.

VERDICT: UPHELD WITH LIMITS
The answer to a nudge and the two-time average do differ in this box. A fault in the reading is excluded by a test the page did not have. Some numbers and side statements need limits.

DECISIVE TEST (mine; gauss.py, ga.py, gauss96.py, g96.py)
If the start field is Gaussian, integration by parts gives, for any functional A of the start field, <A u_k(0)*> = U_k <dA/du_k(0)>. This is exact. So in a Gaussian start field with a given spectrum, answer and two-time average must be equal at every lag, in both frames. That holds for the full nonlinear flow, with carrying, viscosity, later stirring, nudged paths and a finite window all in. Any fault that bends one reading and not the other shows as a difference.
I ran the project's own Box and Path with set 1's spectrum, viscosity and window, changing only the start field.
Whole-window ln(length of answer / length of average):

| Waves | Gaussian start, moving | Set 1, moving | Gaussian start, fixed | Set 1, fixed |
|---|---|---|---|---|
| 2.5-5   | +0.002 +- 0.008 | +0.128 | -0.023 +- 0.016 | -0.175 |
| 5-8     | +0.011 +- 0.010 | +0.317 | +0.016 +- 0.022 | -0.321 |
| 8-12.7  | +0.004 +- 0.009 | +0.558 | +0.005 +- 0.027 | -0.387 |
| 16-23.5 | +0.015 +- 0.037 | +0.725 | +0.150 +- 0.039 (*) | -0.567 |

First three rows: N 64, step 0.012, 27 draws. Last row: N 96, step 0.009, 6 draws. Errors are one standard error by resampling draws.
(*) From late-lag scatter of the answer with 6 draws. At lag 0.072, where the curve lives, the two are 0.213 and 0.210.
So the difference is not made by the readings. It comes from the start field being developed turbulence and not Gaussian.

RULING BY CLAIM
1. UPHELD. The code does what the text says.
   - The initial slope of both moving curves must be exactly -nu k^2. In set 1 at 8-12.7: -1.59 and -1.64 against -1.59. All bands and sets agree within 5% (one-sided three-point estimate).
   - I rebuilt the theory with my own damping matrix (integral over angles, not the lattice sum) and my own time stepping. All 24 values of f agree with the logs to 0.01.
   - For the Gaussian start, theory and fluid agree to 0.001 at lag 0.072 in the three N 64 bands. That supports the damping kernel independently.
2. UPHELD WITH LIMITS. My own intervals give the same words: set 1 [0.92,0.95], [0.94,0.96], [0.93,0.97]; set 2 [0.93,0.96], [0.95,0.98], [0.96,1.00]. Doubling the resampling blocks changes no word. From 16: fails / holds, so no joint word. Limits: finding 2.
3. UPHELD WITH LIMITS. All words reproduce, 'fails' for 5-8 (fails badly with fails) included. Limits: finding 1.
4. UPHELD WITH LIMITS. Sign and existence are firm in all 12 chains. At the lags I looked at (five, from 0.03 to 0.36) the paired difference is 16 or more standard errors in every band and set. The sizes depend on the cut: finding 1.
5. UPHELD, on the Gaussian test and not on the page's own evidence: finding 3.
6. UPHELD for existence, not for size: finding 1.
7. UPHELD. Chain by chain the difference in set 1 is 0.17-0.22, 0.40-0.43, 0.74-0.75, 1.04-1.12.
8. UPHELD as worded ("for at least one of the two uses", "in this box"). It says nothing about which use, or about a closure's transfer.
9. UPHELD WITH LIMITS. The oddity is described honestly and the guess is marked. "A fault in the reading of the average would look much the same" is now answered: no such fault. One omission: finding 4.

FINDINGS
1. [limits] The size of the difference, and part of its growth with wave number, come from the negative stretch and the cut. f is a match of areas. The theory's family of curves is positive for every f, so no f reproduces an average that crosses zero. For such a curve f is a length index, not a slowing of the theory's forgetting.
   Difference in ln f, set 1 (set 2), my computation:

   | Waves | Plan's cut (theory at 5%) | Negative part set to 0 | Cut at theory = 50% | Cut at theory = 80% |
   |---|---|---|---|---|
   | 2.5-5  | 0.20 (0.21) | 0.20 (0.21) | 0.20 (0.20) | 0.20 (0.20) |
   | 5-8    | 0.42 (0.36) | 0.42 (0.36) | 0.34 (0.32) | 0.31 (0.30) |
   | 8-12.7 | 0.74 (0.63) | 0.62 (0.58) | 0.47 (0.46) | 0.43 (0.41) |
   | from 16| 1.07 (1.12) | 0.84 (0.83) | 0.69 (0.66) | 0.64 (0.60) |

   f of the average with the negative part set to 0: 0.51 / 0.55 at 8-12.7 and 0.36 / 0.39 from 16. As point values these stay below 0.67, so 'fails badly' there does not hang on the negative stretch. The stretch is real: it is there in all three sets, many standard errors deep, and absent with the same program from a Gaussian start. The page says that the length counts it as shortness, but not how much of +0.7 and +1.1 it makes.
2. [limits] What 'holds' means. The plan's 15% comes from the spread of the energy constant. Set 1's three intervals lie wholly below 1, so the answer is measurably shorter than the theory, by 1 to 4% in length and 2 to 6% in f. The word is not special to developed turbulence: with a Gaussian start field of the same spectrum the answer is nearly the same curve (whole-window length at 8-12.7: 0.259, against 0.269 in set 1). The answer with paths not nudged also lies at f 0.91 to 1.05 there, so the test does not tell the two definitions apart.
3. [limits] singles.md section 2, first row. check_singles.py uses first-order fields in one prescribed large flow and reads through trio.Trios, not run.Path. Answer and average obey the same linear equation there, as the page says. Alone it could not carry claim 5 for turbulence. The Gaussian test does, for run.Path itself.
4. [limits] plan.md section 1 cites Gotoh et al. (1993): moving with the fluid, two-time averages by size decay slower than at fixed points. singles.md section 3 reports nearly equal lengths, and in set 1 the moving one is shorter in all four bands (0.396 / 0.442, 0.260 / 0.267, 0.154 / 0.158; from 16: 0.075 / 0.082 to the cut). The page does not mention this tension. In part it is a matter of measure: at 8-12.7, lag 0.144, the moving curve is higher (0.577 against 0.513); its later negative stretch brings the areas together.
5. [limits] The resolution check of the row from 16 does not compare like with like. analyse.py sets that band to min(32, N/4-0.5): 23.5 in set 1, 31.5 in set 3. In set 1, 9% of the energy between 16 and 31.5 lies above 23.5. "Set 3 passes against set 1 for every curve" is not a clean statement there. The average passes at -0.089 [-0.145, -0.035] against a limit of 0.10, an interval that excludes 0. Set 3's own answer there is 'undecided'. The average's 'fails badly' is safe by a wide margin. The number +1.1 is not resolved to better than about 0.1.
6. [minor] singles.md section 2 says the 5% point lies "inside the window at waves above 8". This is wrong for set 2 at 8-12.7: the theory stands at 0.069 at the last lag (set2.log). That row is also a length up to the end of the window.
7. [minor] Section 3: the answer at fixed points "agrees with pure sweeping" only at 8-12.7. In sweeping.log it is 9 to 11% longer at 5-8 and 23 to 26% longer at 2.5-5. The page quotes one band and one set.
8. [minor] Order of work. Plan, cut, words, bands (in analyse.py) and joint.py were committed by 05:46, before the first notice that set 1 was running (05:57); not changed since. The cut was chosen after a trial's scatter had been seen, which the plan declares. diff_singles.py, its factor 1.35 and sweeping.py came after the curves were read; the page says the difference has no word in the plan. check_singles.py had its lines pushed before its first run, but after sets 1 and 3 were read, and the lines fix neither draws nor seed (the log used 10 and 79). I found no line, word or cut of the plan changed after a number was known.
9. [minor] The logs can't be replayed with tools/verify_logs.py as they stand: scripts take arguments, and the json files that joint.py and diff_singles.py read are not committed. I reproduced their single-swirl content independently.
10. [minor] "New here" rests on one paper read in part (plan.md section 1). I did not check it.

THE OPEN QUESTIONS
- Does the difference survive carrying, window and number of runs? Yes, all three, and a fault in the reading of the average too.
- Nearly the same length in both frames: it can be right, and is no sign of a fault. From a Gaussian start the same program gives the average 0.258 moving and 0.107 at fixed points (8-12.7); in set 1 it gives 0.154 and 0.158. The answer hardly moves (0.259 / 0.107 against 0.269 / 0.107). So the developed state shortens the average in the moving frame and lengthens it at fixed points. That the two come out nearly equal is a result, with no reason shown for it. The guess in section 3 fits this but is not proved: the test shows that the non-Gaussian start is responsible, not which structures.
- For a closure with one curve: in a developed flow like this one, equality of answer and average can't be taken as exact, and Kaneda's curve on the measured spectrum describes the answer and not the average. It does not follow that such a closure gives a wrong transfer, that errors do not cancel, that two curves would repair it, or that the same holds at high speed.

WHAT THE RESULT MAY CLAIM
"In a steady stirred box at R_lambda 42 and 53, with labels at the earlier time, the answer to a small independent nudge has the length Kaneda's theory gives on the measured spectrum, within the plan's 15%, at waves 2.5 to 12.7. The two-time average of the flow is shorter than the theory at all sizes read. The two differ, more so at smaller sizes; the difference is not made by carrying, by the window, by the number of runs or by the reading. No single curve fits both here."
Sizes only with their measure: "+0.2, +0.4, +0.7, +1.1 in ln f with the plan's cut; +0.2, +0.3, +0.4, +0.6 when only early lags are used".

WHAT IT MAY NOT CLAIM
- That the theory's forgetting is right in general, at waves from 16, or exact at any size.
- That f of the average is a factor by which real forgetting is faster, where the curve goes below zero.
- Anything on trios, transfer, stress, shear, walls or high speed, or on which curve a closure should use.
- That the cause is known, or that the guess in section 3 is shown.
- Any number for use in an equation.

NOT CHECKED
- analyse.py was not rerun as a whole (about 17 minutes a set, mostly void trio rows); its single-swirl numbers were rebuilt instead. check_singles, check_slip, check_carry, check_box, check_theory, check_step, check_cover and check_analyse were read, not rerun. check_run.py twin was rerun and reproduces 3.5e-3.
- The raw windows and the runs themselves; only the packed files were used.
- The papers (Gotoh 1993, Matsumoto 2021, Kaneda) and the claim of novelty.
- Trio rows (void by correction.md). Files closed to me, amendment.md and small_plan.md included, were not read. trio.py was read because check_singles.py imports it. I listed the commit titles of the directory; a few mention those other curves.
- The Gaussian test ran on one viscosity and set 1's spectrum only, with a coarser step than the sets.

My scripts and outputs are in /tmp/claude-0/s/114099247258/scratchpad/lisbet/ . One process at a time, under nice; only my own processes were stopped. The worktree is unchanged.
