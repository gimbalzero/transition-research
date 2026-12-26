# Plan for a gate: the search in factors, first on a hard stirred case, then once on the wall (Emmeline, 26 December, 16:55 UTC)
> **Judge (Anselma, `judge/push_factor_search_gate.md`, 6a3533c4, on 6cd999fa): (a) GO WITH CONDITIONS 1 to 7; (b) GO WITH CONDITIONS 1 to 11, and only after (a) held.** They stand at the end, word for word, and replace what they name. **Not started: waits for Fitzwilliam's list of the conditions on the committed files, and for Ada's word.**
**Nothing of this page has been run.** Known when it was written: RT1's word ("lives for 20 units", provisional), RT3's numbers (dropped, not used), the searches of [searches.md](searches.md), the trials of [no_border.md](no_border.md). Not known: RT2, RT4x, RT6, the memory figures.
**Question.** Does form 1c's steady equation, R > 0, births whole, no border, have a solution with swirls near where real time leaves them?
**Program.** `v2_bench_factors.py`, `v2_bench_factor_newton.py`; cap: `cap_block` only (191b6a00). The one setting: linear solves to 0.1, at most 40 directions; at most 6 halvings; at most 30 Newton steps; steps from the left; first trial of a step changes no motion by more than half; ages 0.01, 1.15, 10. Everything in one commit before the start; nothing changed after it. A stopped run goes on bit-identically (to be built and shown).

## (a) A hard state that isn't made up, first
| Item | Fixed |
|---|---|
| Flow | plane, 3 x 3 waves (indices 0 to 2), 18 modes, box as the first user, stirring of [first_user.md](first_user.md) with strength q, mean flow free |
| Re_tau; q | 120; if every q fails there, 100, then 80. q = 10, 5, 2.5, 1.25, 0.625 in this order, the first that is clear at the row guard **and** hard. "No such flow": state dropped, next q. **"Near a row": everything ends, Ada decides** |
| Start | the present real-time program, births whole, border 1e-6, from energy 6 without a past, step 0.04, nothing dropped, to t = 4 |
| Hard means | at that start at least 5 motions of one block cut at some age. None found in all 15: "no hard case", back to the judge |
| **S1** | from t = 4: "converged" (below) |
| **S2** | from t = 2, and from the state found shaken by 10% at random: within 0.1% of S1 |
| **S3** | last age 20; ratio 1.07 with first age 0.005: within 2% |
| **S4, other program** | the present program at border 1e-8, births whole, at S1's state: rate of change at most 1e-3 of the supply, work against loss 0.05% |

"Within": energy, largest <uv>, mean flow. **(a) holds only if S1 to S4 all hold.** A miss: no wall search, the judge first. S2 landing on another converged state is a miss of S2, told as "two solutions".
*Cost:* start 15 to 60 minutes a trial of q, a search about 5 to 20 minutes; with all repeats 1 to 4 hours (guess from the small trials).

## (b) One search on the wall, if (a) holds
| Item | Fixed |
|---|---|
| Flow, net | Re_tau 150, no stirring, net A of [plan.md](plan.md): 7 x 7 waves by index 0 to 7, 28 modes |
| Start | RT6's last state if it is in, clear, counts and has largest <uv> over 10% in its last two units; else RT1's, if RT2 lets RT1 count. On the machine that holds it; the state never leaves it. The basis check first (`v2_bench_basis.py`) |
| Averages not above zero | Real-time states have some (RT1's lowest: -1e-10 of the largest at t = 20). Every eigenvalue below 1e-10 of its block's largest is raised to that. It is a start, not an answer; how many were raised is printed |
| Before | the evaluation of condition 6 (`judge/push_direct_search_gate.md`): "over 20%": no search. Only over or not over is printed |
| Searches | one. A second only if the first says "converged": last age 20, from the state found. All other repeats of condition 8 need another night: not promised |
| Start and stop | not after 02:00 UTC, 27 December; at 07:30 what runs is "stopped: clock", state saved |

*Cost, timed on random matrices of this size, not on a flow:* the guide 4 s a block, about 2 minutes a step. The cap 13 ms a map while the weakest motion is near 1e-8 of the largest, 390 ms near 1e-11 (1 of 36 uncertified there). So an evaluation takes from half a minute to 8 minutes, and a step of ten directions from 7 to 90 minutes. **After the first evaluation the program works out ten steps at ten directions; over 5 hours: "too dear", not started.** I think that is quite possible.

## (c) What an ending may be called: Sidonie's words, first line that fits, with these additions
Read from the state itself, memory anew. *Didn't count:* a map without certificate in the last evaluation, or a number that isn't finite. *Laminar:* largest <uv> below 1% of the wall stress. ***Not settled there*** *(new):* the weakest motion of any block below 1e-12 of its largest, or it fell by more than ten times in the last three steps; the block is named. *Converged:* all lines of plan.md, tenfold ones included; last step full, its linear solve at 0.1, moving bulk velocity, energy and largest <uv> by less than 0.1%; largest <uv> over 10%. *Converged, weak swirls:* <uv> from 1% to 10%. *Stopped:* all else, with the residual and one of: linear solve, step, steps used up, uncertified caps, clock. "Negative" can't come up: this way of writing excludes it, which is no merit of form 1c. In (a) the point-by-point momentum line is replaced by its floor plus 5e-3, printed: no state of so few modes meets it.
**Two solutions close by** (seen in a made-up case, 6e-5 apart):
| Two converged states | Said |
|---|---|
| within 0.1% | the same state |
| 0.1% to 2% | "a steady state, not fixed more sharply than x%: two starts end x% apart"; both listed |
| over 2% | "two solutions", both listed, neither preferred, nowhere "the steady state" |

| Outcome of (b) | May be said (screen-grade, this net, this box, one program) | May not |
|---|---|---|
| Converged, and again at last age 20 within 2% | "One search found a state with swirls that solves form 1c's steady equation on this net, for R > 0; repeats missing: ..." with the earlier searches that gave no answer | lasts, attracts, unique, right, settled in net or box; that the real-time run was going there |
| Converged, last age 20 further off or not made | "depends on the last age", or "not tested"; nothing of form 1c itself | the sentence above |
| Anything else | the word and how far it came | that no such state exists; that the kinks or weak motions are the cause |

Nothing on memory below 1e-12: the test for it isn't ready (Fitzwilliam). No friction, no profile, no row, no version 1. Printing as plan.md, condition 5.

## (d) The row guard
Asked by the program itself, with Re_tau before every solve and with Re_tau and Re_b in one call after it, start states and repeats included. Not clear: nothing of that solve is given, its state is dropped, nobody carries it on. For every Re_tau here it says "can't tell yet" beforehand, so a solve may be lost.

**My guess, to be held against me:** (a) holds with one chance in two; S2 is the likely miss. (b), if it starts, ends as "stopped", by clock or step.
**Weak points I know:** the setting was chosen after trials on C7 and made-up cases; Fitzwilliam's cap leaves 1 to 2 in 100 maps uncertified within 1e-10 of a kink; S4 shares net, exchange and fading with the program it checks.

---
# The ruling's conditions and sentences, word for word
### Conditions. Checked on the committed files by somebody other than Emmeline (Fitzwilliam or a verifier), confirmed by Ada before the start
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

### Sentences, where I change the plan's
| Outcome | MAY | MAY NOT |
|---|---|---|
| (a) holds | "On one small stirred flow with at least five motions cut, the search in factors found the same state from three starts" | that it will work on the wall; that form 1c's memory fades; "confirmed by a second program" |
| (a) misses | which line, by how much | anything about form 1c |
| (b) converged, last age 20 within 2% | "One search found a state with swirls that solves form 1c's steady equation on this net, R > 0, with its memory cut at age 10 and, within 2%, at 20; started from RT.. ; repeats missing: ...", with the earlier searches | without the cut; that memory fades; "near the real-time state", unless energy and largest <uv> are within 20% of the start (say only near or not near); if from RT1: that form 1c's own motion leads there |
| (b) converged, last age 20 not made | "a state that solves the equation with memory cut at age 10; last age not tested" | "form 1c's steady equation" |
| (b) last age 20 further off, or another word there | "depends on the last age", or that word | which of the two is right |
| Not settled there | "the search ended with motions of block .. running empty or below 1e-12"; if so: "all other lines were met" | converged; that form 1c empties motions; that a steady state exists or doesn't |
| Stopped, too dear, over 20%, guard | the word, how far | that none exists; a cause |

# How each condition is met (Emmeline, 26 December, 17:30 UTC; to be checked by Fitzwilliam, not by me)
Driver `tools/v2_bench_factor_search.py`; search and words `src/turbmom/v2_bench_factor_newton.py` (`read`, `word`, `solve`, `step`); logs `validation/turbmom_v2_bench_factor_search.log`, `validation/turbmom_v2_bench_factor_balance.log`, `run_logs/factor_road.log`.
| Condition | Where |
|---|---|
| 1 | driver, words, guard (`guarded`: Re_tau before, both numbers after; at t = 2 and t = 4 too), save after every step, 30 steps (`STEPS`). Resume bit-identical: G3 for one search; the whole road killed three times: end of factor_road.log |
| 2 | `OWN` = 1e-2 in `read`; words read after every step; the search ends at the first "converged" (or "laminar"). The judge's own trap, weakest motions 100 times weaker: G4, energy lines met, own size 1e4, "all lines met: False" |
| 3 | `HARD` = 5, 1 - 1e-6 in `certified`, at t = 4 and at S1's state; `raised`, count printed |
| 4 | end of `part_a`: `evaluate` and `measure`, `cap_tight`, births whole, border the smaller of 1e-8 and a hundredth of the weakest |
| 5 | first six lines of the search log; G2; balance checks with `cap_block`, weakest 1e-4, 1e-6, 1e-10 |
| 6 | seed 2 in `shaken`; `NO_NEW_Q`, `STOP`; a refusal in S1 to S4 ends (a) as "guard, not held" and is kept: the same command doesn't solve it again (`validation/turbmom_v2_bench_factor_refusal.log`). *Missing in 2985d5d2, found by Fitzwilliam* |
| 7 | `word`: residuals, own size, other lines, reason; r/r_max by block in `report` |
| 8 | the choice is written on this page before `b-near`; `real_state` refuses a run that isn't clear, didn't count, hasn't reached t = 5 or has <uv> under 10% in its last two units; not ended is refused too; tried in factor_road.log, part 4 |
| 9 | `near`: the run's own births, even steps and last age; `dear` |
| 10, 11 | by hand: each `b-` command is one start; its word goes into searches.md before the next |

**Choices the plan leaves open, made before any start; say no to any of them now:**
 - *"Blew up on the way"*: a real-time start whose numbers stop being finite or whose energy passes 1e4 has no state; next q. On the small case with q = 10 at Re_tau 20 this happened within the first steps: step 0.04 is coarse for strong stirring, so the strongest q may fail for the step's sake and not the flow's.
 - A start whose first evaluation in factors has an uncertified map: next q, named.
 - While a search runs only the number of its steps is printed; everything else after the guard is clear. *(2985d5d2 printed the size of the balance too.)*
 - The kind of error behind "blew up" is printed, an error of another kind ends the program, and the strengths that blew up are named at the end of (a).
 - **(b): only an ended run with "row guard: clear" and its WORD line counts as a start** (Ada's decision, 17:47 UTC, made without knowing how RT6 or RT2 go; it takes back the one of 17:37). Narrower than condition 8, so no new ruling. If RT6 hasn't ended by 23:00 UTC, the start is RT1's, if RT2 holds.

**Decided by Ada (17:37 UTC, before any start):** (i) step numbers and balances may stand in a local log before the guard has spoken; nothing of it is pushed or told unless the guard then says clear. *(The program shows only step numbers.)* (ii) "Blew up" and "no certificate at the start" both mean the next q; every skipped q is named with its reason. (iii) (a) starts on Fitzwilliam's word, if the list is clean.

**The road tried on C7's flow** (Re_tau 20, 12 modes, "hard" lowered to 1, `run_logs/factor_road.log`): every stage runs, S1 to S4 within their lines, 5 minutes. **That is a test of the driver, not of the search on a hard state:** two motions cut.

**The commands of part (b) tried on a small stand-in** (Re_tau 20, not stirred, real time to t = 2.2; end of factor_road.log): "over 20%" ends it; forced on, the cost rule, the raising (10 averages), the search and the refusal of a second search all speak. The search there stopped at its second step: with motions raised by hand the balance in a motion's own size starts near 1e5 per unit time, and steps are cut to 0.003. **I expect the same on the wall, so "stopped: step" is my guess for (b).** Nothing is changed because of it.

---
# Part (a), first start: ended by a fault of the driver (17:50 UTC, from 3914d90e)
Started on Fitzwilliam's word. Re_tau 120, strength 10: blew up at t = 0.16 (named by the plan's rule). Strength 5: numpy said "Eigenvalues did not converge", and the program ended with that error in place of calling it "blew up" (`run_logs/factor_a_first_start.log`). **The fault is mine:** the filter for foreign errors, added after Fitzwilliam's first list, let only ValueErrors about NaN or infinity through, and numpy's LinAlgError counts as a ValueError. No state was reached, the guard gave no word, nothing of a flow was seen.
**The repair,** the one that is allowed (Ada, 17:53 UTC): numpy's LinAlgError no longer ends the program. A skipped strength carries the program's own reason literally ("no state: eigenvalues did not converge at t = ..."); "blew up" stands only where the state was no longer finite or passed energy 1e4. Forced errors: end of `validation/turbmom_v2_bench_factor_refusal.log`.
**Ada's conditions for going on:** Fitzwilliam has read the diff and found that it touches no state, line or converged word; strength 10 keeps its word; "no hard case" after all strengths goes to the judge. **If the driver fails again by a fault of its own, (a) stops for tonight.**

| Start of (a) | Commit | How it ended |
|---|---|---|
| 1, 17:50 UTC | 3914d90e | driver's fault at strength 5, no state reached |
| 2, 17:57 UTC | **32a497a5**, cleared by Fitzwilliam in Ada's name; same folder | 18:08 UTC: **"no hard case in the whole list; back to the judge"** (`run_logs/factor_a.log`) |

Commit c935975b, which words the skipped strengths by itself, isn't the one that runs. 32a497a5 writes "blew up on the way" for all of them; what counts is the reason, copied here literally:
| Re_tau; strength | The program's own reason, or what came of it |
|---|---|
| 120; 10 | "ValueError: cannot convert float NaN to integer, at t = 0.16" (first start) |
| 120; 5 | "LinAlgError: Eigenvalues did not converge, at t = 0.24" |
| 120; 2.5 | "ValueError: cannot convert float NaN to integer, at t = 0.36" |
| 120; 1.25 | "ValueError: cannot convert float NaN to integer, at t = 0.64" |
| 120; 0.625 | "ValueError: cannot convert float NaN to integer, at t = 2.60" |
| 100; 10 | "ValueError: cannot convert float NaN to integer, at t = 0.16" |
| 100; 5 | "ValueError: cannot convert float NaN to integer, at t = 0.28" |
| 100; 2.5 | "ValueError: cannot convert float NaN to integer, at t = 0.36" |
| 100; 1.25 | "ValueError: cannot convert float NaN to integer, at t = 0.68" |
| 100; 0.625 | row guard clear at t = 2 and t = 4; at most 2 motions of one block cut at an age, 5 asked: **not hard** |
| 80; 10 | "LinAlgError: Eigenvalues did not converge, at t = 0.16" |
| 80; 5 | "ValueError: cannot convert float NaN to integer, at t = 0.28" |
| 80; 2.5 | "LinAlgError: Eigenvalues did not converge, at t = 0.36" |
| 80; 1.25 | "ValueError: cannot convert float NaN to integer, at t = 0.76" |
| 80; 0.625 | row guard clear at t = 2 and t = 4; at most 3 motions of one block cut at an age, 5 asked: **not hard** |

None of the skipped ones passed the energy limit at a finished step, so none is called "blew up" here. Numbers that aren't finite arose inside a step. Whether step 0.04 is too coarse or the stirred flow itself runs away isn't known.

# Outcome of part (a) (18:10 UTC): "no hard case". Part (b) doesn't start
S1 to S4 were never reached, so **the search was not tested on a hard state, and nothing about it, or about form 1c, follows.** 12 strengths of 15 gave no state; Re_tau 120 at 0.625 passed the guard at t = 2 and ended at t = 2.60; two gave states with 2 and 3 motions cut. By the ruling this goes to the judge.
**A look afterwards, declared here before it is made; it changes no word.** Is it the step? Re_tau 100, strength 2.5, everything as in (a), to t = 1, with steps 0.04, 0.02, 0.01 and 0.005. *If the finer steps pass t = 1 and the two finest agree within 2% in energy there, the step 0.04 of my plan was too coarse. If they end at about the same time, the stirred program or flow runs away by itself.* Behind the row guard; it is a diagnosis, no start for any search.

**What the look gave** (`run_logs/step_look.log`; 18:20 UTC):
| Step | To t = 1 |
|---|---|
| 0.04, as in (a) | ended at t = 0.36, the same as in (a) |
| 0.02 | through; energy 33.12, budget missed by 0.2% of the work |
| 0.01 | through; energy 33.18, budget missed by less than 0.05% |
| 0.005 | through; energy 33.20, budget missed by less than 0.05% (made again by itself after my time limit had cut it off) |

**So the step 0.04 of my plan was too coarse for this strength,** by the line declared before the look: the finer steps pass t = 1, and the two finest agree within 0.07%. That most of the skipped strengths failed for the same reason is likely, not shown; only one was looked at. The word of (a) stays "no hard case". A plan made again would take 0.01 or finer, and would have to go to a judge as a new one.
