JUDGE REPORT  mode=AUDIT  item=log layer report (report.md + book_entry.md)  commit=f5825867173d42594186133d91ee0c2add8e3edd  (Hedwig)

**VERDICT: UPHELD WITH LIMITS.** Neither text may be used as worded.
What stands: form 1c was not solved, no kappa was computed, and the plan's own rules forbade the solve. What doesn't stand: the summary of K2b, the blame on the cap, and "K5 holds". Each says more than the logs or the frozen lines allow. The limits below are binding. Paths are under reports/turbmom_ops/push/log-layer/.

## Findings
1. [decides] **"Without the cap ... for two made-up states" is false for the first half.** With the plan's rounds on the net that worked, cap off was run for ONE state (T1's push, `checks/k2b_b5_off.log`: 31, 1.4, 0.13, 0.0059). The push that feeds every motion was run with the cap only (`k2b_b5_every_motion*.log`). So its level of 4 to 9 can't be laid on the cap. On the earlier net (B = 20) the plan's rounds without the cap were at 1.9 after two rounds (`k2b_plan_10.log`) and at 5.9, rising from 4.4 (`k2b_plan_40.log`). The report doesn't give these.
2. [decides] **"Settles without the cap" isn't shown (book: "without the cap they do").**
   - The frozen C8 line is a residual below 0.5% and I steady over five rounds. The run reached 0.59%, with I still moving by 1% in the last step, and then the cap was switched on.
   - That state holds negative averages, down to -4.5% of the largest, not shrinking (-4.4e-2, -4.5e-2). So it isn't a possible average. Neither text says so.
3. [decides] **"Swing" and "don't settle" leave out that the swing was dying.** `swing.log` goes on from round 12 of `k2b_b5_first.log`, also with full steps.
   - I: 1.05, 1.28, 1.06, 1.29, 1.10, then 1.27, 1.17, 1.18.
   - Residual, rounds 8 to 15: 1.09, 0.84, 1.01, 0.74, 0.83, 0.62, 0.64, 0.57.
   - It was stopped at about 15 rounds; the plan allows 60. notes.md 14:25 says "falling very slowly"; the report drops it.
   - Half steps had six evaluations. One-fifth steps had 19 rounds, about four full steps' worth. There I confirm no trend.
4. [decides] **K2b as frozen was never run with the plan's rounds.** K2b is: known state r*, start 30% off, come back.
   - With the plan's rounds they only searched for an r*. No log has a return (notes 13:53: "still to come").
   - So no steady state with the cap was known for either push. "The rounds don't settle on a made-up steady state" (report, answer 2; book, Outcome) presumes one. A state with the cap may not exist there.
   - The return was tried only for T3's state, with the first, wrong rounds.
   - "K2b not met" is right. "Rounds return to a known state: MISSES" needs this said.
5. [decides] **"What stands in the way is the cap" isn't separated from the handling of negative motions.** Switching the cap on also drops every motion below 1e-6 of the largest at birth, 44 to 46 of 98 (`loglayer.py`, `Cap.start`). Cap off drops none. The book's "Unsure" line says exactly this, so report answer 3 contradicts it. C6's tenfold change of the border was not tried.
6. [decides] **K5: the frozen line was changed and the report doesn't say so.**
   - plan.md: "1% of the production". The report scores "1% of the transfer".
   - I computed production for K5's state (2I = 3.93) and divided the logged leftovers by it:

   | Run | Of the transfer | Of production |
   |---|---|---|
   | cut, y0 = 0.01, top 30, coarse / fine | 0.50 / 0.41% | 1.9 / 1.6% |
   | cut, top 60 | 0.62% | 2.3% |
   | no cut | 12 / 18 / 21% | 55 / 85 / 102% |

   - **On the frozen line K5 misses with the cut too.** program.md gives a reason (a made-up state isn't steady), first committed together with the result (ba19c4f). It was never judged.
   - C5 asks for K5 on r*. `k5.py` uses T2s's four fields with a made-up eddy-viscosity memory, not T3's r*. It sums over all heights, not "at each height against its flux".
7. [limits] **K7 is worse and less complete than the table says.**
   - C4 asks for three ages. The report gives ages 0.5 and 1. At age 2 the gap is up to 15% (`compare/k7_coarse.log`), where 0.6 to 1.2% of the average is left.
   - C4 also asks for Y summed over ages. The second hand never computed it ("Y NOT computed", numbers.md). Not said.
   - The second hand calls the 5% share of the cap "thin": it falls as the basis grows. Not said.
8. [limits] **"The small basis explains the gap for one field" is an inference about h only.** It comes from runs with A given, not from K7's march. The signs and sizes fit f1 roughly, and f5 in part. For f2 at age 0.5 the basis error is 0.9 to 1.1% but the gap is 0.07 to 0.16%, so basis errors don't carry over simply. Nothing was shown for G R G^H. "0.13%" is right (worst 0.125%, h; J 0.001%).
9. [limits] **Blindness.** K2a is declared. Two things are only in notes.md: T3h was "not fully blind" (Rosalba knew the size and sign of K7's gap), and K7 was set beside an unfinished table at 14:20. K4's reference and program are by the same hand (`k4_eudoxie/result.md`).
10. [limits] **K4's memory pass (0.98%) hangs on the test's own window.** Width 0.6 gives 2.3 to 2.4%, 0.75 gives 0.9 to 1.0%, 0.85 gives 0.5 to 0.6% (`run_net/G_window.log`, top 40). The width 0.75 was in the first commit, so I see no tuning. The dependence is not in the report.
11. [limits] **No single net and setting meets the checks together.** K2a holds at y0 = 0.004; K4 and K5 (with cut) were done at 0.01; K3 is judged without the cut, K5 with it. status.md says this for K3 and K5; the report's table leaves it to be pieced together. So "the one that stopped us is K2b" is too narrow: K3 and K7 miss as well, and the plan stops on any miss.
12. [limits] **Choices made after misses.** B from 20 to 5, cut from 0.09 to 0.03, bottom from 0.03 to 0.01, the push, half and one-fifth steps, the 16:00 limit. notes.md marks them. Section 3 lists most, but not that they were chosen after seeing misses, nor that B = 5 is far from the B = 100 of the run.
13. [limits] **The cut.** The push on slips was measured for one factor, c = 0.09, one state, rough net, cap off. The 0.28 is for the velocity across the wave; u gives 0.09 to 0.14 at ky = 0.08. "Can't" for every height-dependent cut is reasoning (Rosalba): sound for a factor on the wave's own leg, not tested. "Left out, 12 to 21% is lost" is this program's error with unknown cause. The equations without a cut conserve energy exactly.
14. [limits] **Memory.** "Keeps a memory without end" is on the ruling's forbidden list unless last age and net are named. That shell is also fed so that it grows by itself, so it doesn't show the cap at work. The driven box that does is the judge's own.
15. [limits] **"Closures whose memory feels slow velocity have no such solution"** is Theobald's N2. It isn't in check.md's allowed list, and it needs slip energy not zero at the wall.
16. [limits] **1/ln.** "Is forgotten only as 1/ln" drops the conditions of check.md C: first order in b, converging stress integral, an answer that settles in a time ~ y. It isn't the only possible difference from a channel either.
17. [minor] **Replay.** `compare/k7_compare.py` no longer gives its own log (k7.log has grown and it now reads the other net; ages 1 and 2 shift). `k7_levels.py` and `t3h_compare.py` need files that aren't committed, as do `swing.py` and the half-step and one-fifth runs. The memory ruling the report links isn't on this commit (it is at 7867595).

## Claim by claim: widest safe wording
1. **Upheld with limits.** "For form 1c the layer where height is the only size is a closed problem on paper (two routes, one check, no judge on the pages). Partner sums converge by power counting if the wall puts no force on slips. If a solution exists, kappa² = I in the limit. Convergence over ages, existence and uniqueness are open; we found no proof of impossibility."
2. **Table:**
   - K1 holds (replayed).
   - K2a holds on one net of 14, not blind (recounted: 0 of 30 miss there, 3 of 30 on the run's nets).
   - K2b not met; the return to a known state was not run with the plan's rounds.
   - K3 misses.
   - K4 holds with top 60 and y0 = 0.01 only; memory at the line and dependent on the test's window; same hand on both sides.
   - K5 with the cut 0.4 to 0.6% of the transfer, 1.6 to 2.3% of production: **misses the frozen line**, meets a line changed without a ruling. Without the cut it misses on both.
   - K6 fails as it must.
   - K7 not met: 2.3%, 5.4%, 15% at ages 0.5, 1, 2; the sum Y was not compared.
3. **Not upheld as worded.** "For one made-up push at B = 5, on a rough net chosen after misses, the plan's rounds without the cap brought the residual to 0.6% of production in three rounds, with averages negative by up to 4.5%. With the cap, and nearly half of the motions left out because they are negative or empty, the same case was still at 0.6 after about 15 full rounds, swinging less and less. A second push, tried only with the cap, stayed at 4 to 6. Whether the cap or our handling of negative motions is the cause is open."
4. **Upheld with limits.** "In four rounds of one case largely the same motions are dropped every second round (shared space 81 to 85% two rounds back, 66 to 70% one round back). That this drives the swing is a guess."
5. **Upheld with limits.** "The cut we tried, on all three legs, pushes on a slip. By reasoning any factor of height on the wave's own leg does. Without a cut our program leaves 12 to 21% of the transfer over; cause unknown."
6. **Upheld with limits.** "With the fading's input given, both programs agree within 0.13% in h. The second hand's small basis is of the right size for the gap in h for one field, part of it for another, not for two. K7 stays unmet."
7. **Upheld** in the form "a larger wave's slip forgets a no-slip wall only as 1/ln, to first order and under the assumptions of check.md; so a kappa from here may differ from a channel's by, among others, an unknown 1/ln term, possibly zero."
8. **Upheld with limits.** The faults named are true and match the logs. Missing: findings 1 to 4, 6, 7, 9 and 12.
9. **Book entry.**
   - *Taught.* Lines 1, 3, 5 and 7 stand as advice.
   - Line 2: "Ours did so where the net was known to be wrong" holds for the first net only. On the fairer net averages stayed negative (-4.5% without the cap, -1 to -3% with it), and notes.md calls the cause "likely, not shown".
   - Line 4 is right for K2a. Add T3h.
   - Line 6: "cleared three suspects" holds for those three steps with A given. It didn't close K7.
   - *Closed.* "Nothing about 1c" is right. The cut line is right for the factor tried.
   - *Unsure.* Right, and it should govern the report.
   - *Outcome.* "without the cap they do" and "made-up steady states" must go. The labels (HINT for the whole, JUDGED for the memory pages) are right.

## WHAT THE RESULT MAY CLAIM
The question is well posed on paper. The checks before the solve were not met, so form 1c wasn't solved and no kappa exists. The faults and leads are useful to whoever goes on.

## WHAT IT MAY NOT CLAIM
- That the rounds settle without the cap, or can't settle with it; that the cap is the obstacle; that two states were compared with and without it.
- That K5 holds, without naming the changed line.
- That a known steady state was missed with the plan's rounds.
- That K7 is explained, or that its Y was checked.
- That memory lasts "without end"; that no height-dependent cut can work, as a tested fact.
- Anything about form 1c's own convergence, existence, slope or memory, or about real turbulence. I found no sentence that says something about real turbulence. "Real walls" in answer 5 needs the conditions.

## Conditions C1 to C8
C1 to C3 and C7: not reached. C4: Y missing. C5: K4 kept for B = 100 at y0 = 0.01; K5 not on r*, line changed. C6: no step holds R up (code read); border not varied. C8: second-hand numbers were committed before comparison, except the early look at 14:20; "every solve is listed" reads "None yet", which is true for 1c without a push.

## What I ran
- Replayed, same numbers: `k1.py`; `k5.py` with the cut (coarse); `d1_carry`, `d1_regulated`, `d1_wall_layer`, `d2_cap_memory`, `d2_tilt_and_bounds`, `n1_log_mode`, `n1_shift` (only timing lines differ).
- `k2a_compare.py` on all 14 T2s nets in k2a.log. `k7_compare.py`, `k7_levels.py`, `t3h_compare.py`: see 17; the program-against-second-hand part of T3h reproduces.
- Own: I of K5's state on its net (1.9635) and the leftovers over 2I.
I ran the scripts directly, not through `tools/verify_logs.py`.

## NOT CHECKED
K2b, swing, K3, K4, K7 and T3h solves (too long, or start files missing; read from logs). Fine K5 and the runs without a cut (logs only). The derivations beyond reading them with check.md: no new derivation of my own. `d3_*`; prior_art.md's sources; the search of earlier work. No closed file was opened, form 1c was not solved, no benchmark row was solved, the worktree is unchanged.
