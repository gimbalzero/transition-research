# Plan: form 1c's exchange on one true wall flow (Aurelio, 2026-12-26)
> **Judge: FROZEN WITH CONDITIONS** (Matthias, `judge/push_exact_check_gate.md` on the coordinator's branch, on commit 6cb6b45). C1 to C4 stand below word for word, marked *(C1)* and so on.
**Question.** In a steady channel the exact exchange among swirls is N = -(L R + R L^H). Put the true R and U of a simulated channel into form 1c's own N. Where, and by how much, does it miss?
**A diagnosis:** R and U are given to the form, which should predict them. The answer is only "misses here", "not shown wrong here" or "no answer". It sets no number and chooses no form. Nothing is solved; no bulk velocity, friction or profile comes out.
**No average of any simulated channel has been read, and form 1c has met no true R, when this is pushed.** Timed and tested on made-up fields only.

## 1. The five things to settle
1. **Same waves on both sides: all of them.** Bertrand's box D (pi x pi/2, waves 0..21, +-21, Re_tau 150) is itself a closed set of exact equations. The bench takes that whole net, 484 stored waves, so the form's sum over partners holds every trio D has and no other. Its fading h also uses pressure waves k+p beyond D's last wave, as form 1c is written; D has none there. *(C4)*
   One class differs: the plane average itself wobbles in D, and the form has no such swirl. It is taken out of the exact side trio by trio, and its size is printed.
2. **Two routes to the exact N, from the same snapshots.** *Triples:* <n c^H> + h.c., n the simulation's own products with the plane average removed. *Balance:* -(L R + R L^H) with the momentary mean. They must agree first (E1). The triples are the reference; the balance multiplies noise by L.
3. **The saved pair averages aren't enough** (31 heights, waves to 4 and 8; L needs two derivatives at both ends, on all waves). **Nothing is asked of Bertrand:** D can be made again here with the committed command of `tools/chdns_queue.sh` (about 1 hour), and I take the averages from all its snapshots, in all heights.
4. **Given:** true U, true one-time R, geometry, viscosity. **Made by the form:** everything over time, that is the linear motion G on the true U, the fading h from the true R, the cap against the true R, and the sum over partners.
5. **Lines:** section 3, with controls whose answer is known.

## 2. What runs
| Step | What | Cost here (4 cores) |
|---|---|---|
| S1 | Box D again: t = 0 to 310, the first 10 thrown away as in Bertrand's plan. See *(C3)* below the table | 1 h |
| S2 | R, triples, balance in 20 blocks of 15 time units (`src/turbmom/exact_check.py`) | 10 min |
| S3 | Form 1c: 48 modes for v, ages from 0.0025 by ratio 1.1 to 3, border 1e-6 | about 30 min |
| S4 | *Numerics:* 64 modes; ages from 0.005 by ratio 1.21 on their own path; border 1e-5 and 1e-7 | 1.5 h |
| S5 | *Noise:* five more evaluations, each leaving out one fifth of the time, on the coarser ages | 1.3 h |
| S6 | If the clock allows (start by 26 December 22:00 UTC): the same on box C, twice as long and wide, all its waves | 1.5 h + 4 h |

*(C3)* Made with the committed program and the command for D in `tools/chdns_queue.sh`; `validation/turbmom_chdns_checks.py` passes on this machine first. If the bits differ, it is a second sample of the same flow, and that is said. After the marks have passed, U, rms u, v, w and -uv at Bertrand's heights are compared with his D: a difference above twice the joint 95% interval means no answer until its cause is found. Only 'agrees' or the quantity that doesn't is printed, no bulk speed.

*(C2)* Commands. S2: `sample` with --Nv 48 and with --Nv 64, 20 blocks; every block must hold all its snapshots (60 in D, 40 in C), else it stops. S3: `form --name main`, defaults. S4 and S5 all use --first 0.005 --ratio 1.21: `ages`; `border5` (--border 1e-5); `border7` (--border 1e-7); `modes` (--Nv 64); `left0` to `left4` (--leave 0 to 4). `ages` is compared with `main`, the others with `ages`.
E6: energy summed over the gap and over the other direction, its largest value over that of the last wave, for kx and for kz. S6: the same commands and lines on box C, t = 10 to 210. The words of D and C stand side by side; neither replaces the other.

S1 starts after the judge's yes. **S2 to S6 wait until Bertrand's status page says that the marks have passed.** S1 is not looked into before that, its log prints no flow numbers.
Runs over 15 minutes go through `tools/run_resumable.sh`; sums over 5 MB stay out of git (hash, size, command).

*Departure, 26 December 07:10 UTC, allowed by the coordinator before the run started.* Box C is **made** now, before Bertrand's marks; the frozen text lets all of S6 wait for them. Only the order changes. Why: the marks moved to about 13:10 UTC and the machine is idle until then.
No result was known: neither D nor C has been averaged, no flow number has been read. C is made with the committed command, unchanged; it isn't averaged or looked at before the marks have passed, and isn't used if they fail. D's words come first. Hashes and count of the snapshots are pushed when it ends.

*Departure, 26 December 15:05 UTC, amendment F, judged (`amendment_F.md`):* The coordinator allows D and C although the marks did not all pass (M3 failed, M4 undecided). This replaces two frozen sentences: 'S2 to S6 wait until Bertrand's status page says that the marks have passed', and for box C 'isn't averaged or looked at before the marks have passed, and isn't used if they fail'. Nobody had read an average of D or C when this was decided. All lines and heights stay as frozen.

## 3. What is compared, and the lines (fixed now; the program that gives the words, `tools/exact_check.py`, is committed with this page)
N_f the form's, N_x the exact one. T(k, y): energy handed to wave k at height y. B(y): what N gives to <uv>, all waves.

| Question | Quantity | Ratio r | Distance d |
|---|---|---|---|
| Q1 size and hand-over between waves | T summed over the gap, each wave | sum(N_f N_x)/sum(N_x²) | sum of abs(N_f - N_x) over sum of abs(N_x) |
| Q2 the same by height | T in the bands y+ 0-10, 10-30, 30-60, 60-150 | same | same |
| Q3 what feeds -uv | B(y) | same, integral over y | same |

Also printed, no line: r and d of the whole matrix N(y, y'). (The judge asked to print or strike "d of Q3 over the true production of -uv": struck.)
**Intervals** 95%, by leaving out fifths of the time from *both* sides at once (Student t, 4 degrees). The numerical error is the sum of the changes in S4, and is added to the interval.
*(C1)* For r and d the shift 4 x (mean of the five left-out values minus the value from all the time) is printed, and its size is added to the interval. If the word isn't a miss and the half interval of r or of d, everything added, is above 0.25, the word is 'no answer (too noisy)'.

| Word, for each question | When |
|---|---|
| **misses here** | the whole interval of r lies outside 0.8 to 1.25, or the whole interval of d above 0.25 |
| **misses here by more than twice** | the whole interval of r lies outside 0.5 to 2 |
| **not shown wrong here** | otherwise; r and d are printed with their intervals, also where the difference is clearly larger than its error |
| **no answer** | a check below fails |

The ratio lines are those of `ideas/round_4/marks.md` (2.4, 2.5), written before this job; d = 0.25 is their like. All of Q1 to Q3 are reported, whatever they say.

| # | Check | Line; if missed |
|---|---|---|
| E1 | Two routes agree on Q1 to Q3 | r within 0.02 of 1, d at most 0.05; else no answer |
| E2 | *Control, known answer "right":* exact N of one half of the time against the other half | must read "not shown wrong", d at most 0.10; else no answer for that question |
| E3 | *Control, known answer "wrong":* the exact N without the trios that hold a streak (kx = 0), computed from the same snapshots | must read "misses here"; else the test is blind for that question and says nothing |
| E4 | S4 changes r and d by at most 0.02 each | else "not converged": the numbers are pending, and a word is given only if it survives three times the change |
| E5 | The form's own exchange makes no energy; cap maps certified; the last three ages add little | 1e-4 of what it moves; all in S3, in S4 and S5 all but 1 in 1000 (printed); d at most 0.01; else no answer |
| E6 | D's spectra fall by at least 100 to the last wave | else said beside every number |

**Where it misses.** Table by wave class (kx = 0; else k below 8, 8 to 16, 16 to 32, above) and band: exact, form, joint interval. A cell is named only if its difference exceeds its interval; how many of the 20 would do so by chance is printed (one). No cause is named from it.
**Before any data, on made-up fields** (`validation/turbmom_exact_check_controls.py`): K1 the two programs' bases, mean carrying and shear agree (1e-10, 1e-9); K2 **known answer for the partner sum:** from independent Gaussian fields the true triple products must grow at the rate F(0) + S(0) R + h.c., sampled with the simulation's own products (slope 2%, miss 3%);
K3 linear motion over an age against the simulation's steps (1e-4); K4 my age-by-age program against the bench's own (1e-10); K5 the whole N of form 1c on a small net against a second program written from the equations by somebody who sees neither code (1%). S3 doesn't start before K1 to K5 hold. *At the time of the push K1 to K4 hold; K5 is being written.* *(Later the same day: K5 holds, `second_code/README.md`; the pressure wave on its page had to read k-p.)* K2 and K3 first missed because the test field wasn't resolved (noted in the script); lines unchanged.

## 4. What each outcome would mean
| Outcome | Reading |
|---|---|
| Misses on any question | form 1c's exchange is wrong on this flow, at these waves and heights, by this much. Its own steady state, if any, isn't this flow. Not: that pair equations fail, nor which part of the form is guilty |
| Not shown wrong on all three | no reason here to drop it before a wall solve. **Not** support; and its own solution may still be far off, because small errors in N can move R much |
| Misses on Q3 only, or Q1 only | said so; no trade between questions |
| No answer | the check that failed, and what it would take |

**What else could cause a miss.** Noise in nearly empty motions acting through the cap (border runs, leave-one-out); too few modes or ages (S4); a slip in the bench (K2, K5); the wobbling plane average (taken out, size printed); the small box: D holds about two streaks, so the claim is about D's flow, exact in itself, and S6 asks whether a larger box says the same.
**Prediction, written now.** Misses on Q3 (r above 1.25), because in small boxes without walls the form carried 2 to 2.5 times the exact momentum. Q1: r between 1 and 2. About even odds that Q1 reads "misses".
**Unsaid in every case:** other speeds and flows; anything about a slope; whether the form's own solution exists or is near; a comparison with any other form.
*(C4)* A miss says whether r, d or both crossed the line. After this run form 1c has seen these data. Any form changed or proposed with this table in view is a new idea, says so, and can't use D or C as a test. The table sets no number, picks no term and ranks no form.

## 5. For the judge
- Is making D again here the same run as the judged one, if the bits differ? I read it as a second sample from the same judged program and plan.
- Is it fair to use D, which by Bertrand's plan has no pass mark of its own? I think so: the identity needs the exact equations in a closed box, not a wide box. The marks on A and B vouch for the program.
- Is d = 0.25 fair beside the ratio lines?
