JUDGE REPORT  mode=GATE  item=push/bench/factor_search_plan.md  commit=6cd999fa  (Anselma, 2026-12-26)

# VERDICT: (a) GO WITH CONDITIONS 1 to 7. (b) GO WITH CONDITIONS 1 to 11, and only after (a) held
The idea and the order are sound. But the driver, the words and the resume aren't built, "converged" has a hole, and several choices are open. If the conditions are met as worded, no new ruling is needed. A miss of any: no start, the judge first.

## Findings
1. **[decides] "Converged" doesn't look at weak motions in their own size.** All its lines are energy lines. At C7's steady state I made the weakest motion of every block 100 times weaker: rate 5e-4 (line 1e-3), budget 1.2e-4 (5e-4), momentum 3e-7 (5e-4), all tenfold lines met, while a motion's energy changed at 1.6e4 times itself per unit time. In (b) motions are *put* at 1e-10 by hand, so a state still carrying that number could be called a solution. Condition 5 of the no-border ruling isn't met. The program's own stop (own-size balance 1e-8) isn't in the plan, so two readers stop at different places.
2. **[decides] Not in the repository:** a driver for (a) or (b), the row guard in it, the words, the clock and cost rule, save and resume. `Newton.STEPS` is 15, the plan says 30.
3. **[decides] An uncertified map isn't handled as said.** Forced on C7's net: in the first evaluation the program breaks off with an error; in a difference it says "linear solve", not "uncertified caps". In a trial step it is halved and counted, as it should be (read, not run).
4. **[decides] "Hard" is open:** by which evaluation, which limit for "cut"; and it is asked at the start only. If the state found has two motions cut, (a) passes without testing anything hard.
5. **[decides] S4 isn't fixed.** "Rate of change" can mean the steady residual or a real-time step. The cap solver isn't named; the bench's default one was found unfit (direct-search ruling, finding 2). Motions below its border have no memory there: at C7's state a border above some of them alone raised the rate from 1e-10 to 6e-4 and 6e-3 (line 1e-3). So S4 can miss without a fault in the search.
6. **[decides] The start of (b) is open.** Nothing says when RT6 is no longer waited for, or what follows if one start gives "over 20%". For RT1 the evaluation of condition 6 isn't defined: its exchange ends at 1.5 units, the ruling compares at last age 10.
7. **[decides] (a) has no clock:** up to 15 starts at 15 to 60 minutes. Nor does it say what a guard refusal *after* a search, or <uv> under 10%, means for S1.
8. [limits] The frame test and the comparison with the present program were logged with the stand-in cap, not with `cap_block`, which the search uses.
9. [limits] S3 compares last ages 10 and 20 in one small stirred flow. It would show an answer that shrinks as 1/(last age). It doesn't show that memory fades. Enough to allow a search, not for a sentence.
10. [limits] S4 shares partner sums, fading, linear part and ages with the search, and both caps begin with the same solver. It checks the writing in factors, not the equation. Enough for this purpose.
11. [limits] The question says "near where real time leaves them", but no line for "near" is left, and RT1 is form 1c with memory cut at 1.5.
12. [limits] The table's "two starts end x% apart" can't come from (b): it has one start.
13. [minor] "Changes no motion by more than half" is |E| <= 0.5: energy by a factor of up to 2.7.

## Answers
**1.** Order of Re_tau and q: fixed. Hard, S4, clock, start of (b): not (4 to 7). **2.** (a) can fail: S1 by "stopped", S2 by another state. With condition 3 a pass is enough for *one* search whose failure says nothing; it doesn't make success on the wall likely. **3.** Births whole, no border: yes. Certificates against each motion's own size: yes. Own-size measure drives Newton: yes. Uncertified maps: partly. Guard: only in the trial tool. **4.** Raising to 1e-10 is harmless as a *start*, but not a small change: a motion that had no memory now has one of order one. The answer is then a solution of the discrete equation for R > 0 only with condition 2. "Not settled there" stands before "converged" and "stopped", so it can hide both a state that meets every other line and the reason for a stop. RT1's lowest averages are near -1e-10, so this word is likely.
**5. No-border ruling:** 1 met on the small cases; 2 and 3 shown only with the stand-in (my check below supports 2 at C7); 4 nearly (print per block); **5 not met;** 6 met by S4 once fixed. **Direct-search ruling:** 1 changed openly (RT1 allowed, "reached t = 5" lost); 2 not shown for the new derivative; 3 no longer applies; 4 changed openly (30 steps), resume missing; 5 replaced; 6 undefined for RT1; 7 (i) replaced by (a), (iii) and the unstirred case not shown; 8 only the last age, said openly; 9 not on the page; 10 and 11 kept.
**6.** Mostly; changes below. **7.** No (6, 7); with conditions 6, 8 and 9 yes.

## Conditions. Checked on the committed files by somebody other than Emmeline (Fitzwilliam or a verifier), confirmed by Ada before the start
**For (a) and (b)**
1. **Built and committed with logs:** driver, words, guard before every solve and with both numbers after it (states at t = 2 and t = 4 too), save after every step, stop-and-resume bit-identical on C7, 30 steps in the code.
2. **Own size.** "*Converged* also needs: the largest size of an eigenvalue of A^-1 (balance) A^-H, over all blocks, at most 1e-2 per unit time, at the state itself; printed with its block. Words are read after every step; the search ends at the first 'converged'." (1e-2 is my number, chosen without a result.)
3. **Hard.** "At least 5 eigenvalues of M below 1 - 1e-6 in one block at some age, in the factor program's evaluation (ages 0.01, 1.15, 10), at the start **and** at the state S1 finds. Not at the latter: '(a) didn't test a hard state', the judge." The raising rule of (b) holds in (a) too, with the count printed.
4. **S4.** "`evaluate` and `measure` with `cap_tight`, births whole, border 1e-8 or a hundredth of the weakest motion, whichever is smaller; every map certified. Uncertified: S4 isn't held."
5. **Failures shown on C7:** an uncertified map in the first evaluation, in a difference and in every trial gives the plan's words; a failed linear solve does; with the stirring taken away the word isn't "converged". Differences of 1e-5 and 1e-7 agree with 1e-6 to 1%. The balance checks are run again with `cap_block`, weakest motion 1e-4, 1e-6 and 1e-10.
6. **(a), loose ends.** "'Converged, weak swirls' counts for S1. Once a search has begun, q isn't changed: a guard refusal then ends (a) as 'guard', not held. The seed of the 10% is in the commit. No new q after 23:00 UTC; (a) stops at 07:30."
7. **"Not settled there"** is always given with the residuals, the own-size figure, whether all other lines were met, and the reason for the stop. Smallest r/r_max is printed per block.

**For (b) besides**
8. **Start.** "RT6's state if by 23:00 UTC it has ended or reached t = 5, is clear, counts and has <uv> over 10% in its last two units; else RT1's if RT2 holds by its frozen line; else no search. The choice is written down before the evaluation. 'Over 20%' ends (b); the other start isn't tried."
9. **Evaluation and cost.** "Condition 6 compares like with like: the run's own births and its own last age (RT1: 1.5). Only over or not over is printed. The cost is 10 x (guide + 12 evaluations), from the first evaluation in factors. The second search also starts only before 02:00 and under the same cost rule."
10. **S1 to S4 are read against their lines by somebody other than Emmeline** before (b) starts.
11. **Listing.** Every start, repeats and "too dear" included, stands in searches.md with its word before the next one starts.

## Sentences, where I change the plan's
| Outcome | MAY | MAY NOT |
|---|---|---|
| (a) holds | "On one small stirred flow with at least five motions cut, the search in factors found the same state from three starts" | that it will work on the wall; that form 1c's memory fades; "confirmed by a second program" |
| (a) misses | which line, by how much | anything about form 1c |
| (b) converged, last age 20 within 2% | "One search found a state with swirls that solves form 1c's steady equation on this net, R > 0, with its memory cut at age 10 and, within 2%, at 20; started from RT.. ; repeats missing: ...", with the earlier searches | without the cut; that memory fades; "near the real-time state", unless energy and largest <uv> are within 20% of the start (say only near or not near); if from RT1: that form 1c's own motion leads there |
| (b) converged, last age 20 not made | "a state that solves the equation with memory cut at age 10; last age not tested" | "form 1c's steady equation" |
| (b) last age 20 further off, or another word there | "depends on the last age", or that word | which of the two is right |
| Not settled there | "the search ended with motions of block .. running empty or below 1e-12"; if so: "all other lines were met" | converged; that form 1c empties motions; that a steady state exists or doesn't |
| Stopped, too dear, over 20%, guard | the word, how far | that none exists; a cause |

**Ran** (t1 to t4 beside this file; C7's net, Re_tau 20, or random matrices of size 13; without the row guard, no bulk velocity printed or looked at). Real time to t = 4, then Newton: found in 10 steps, 52 s; the present program gives rate 1e-10 at that state, border 1e-6 and 1e-8. Random cut maps, weakest 1e-6 to 1e-11: 0 of 6408 uncertified, so I couldn't show that uncertified maps will stop (b).
**Not checked:** anything of (a) or (b); blocks of 29; the plan's timings; `verify_logs.py`; Fitzwilliam's solver2.md, solver3.md and negative.md, and commit 191b6a00: not in this repository's copy, and fetching wasn't allowed. Closed files: none opened. Nothing refused me.
