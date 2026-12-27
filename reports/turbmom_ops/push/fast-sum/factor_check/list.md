# The search in factors: conditions 1 to 11 on the committed files (Fitzwilliam, checker, 2026-12-26)
Files: commit **2985d5d2** of claude/push-bench, read and run from a clean checkout. Conditions: `judge/push_factor_search_gate.md` (6a3533c4). I built none of it but the cap inside (`cap_factor.py`, the same file as mine at 362e0e99). Both validation logs (search, balance) replayed by me on another machine: every line the same. My own tries: [words.log](words.log), [program](words.py.txt).

**In short: condition 6 is not met. So (a) may not start on this commit.** 1 to 5 and 7 are met, with small faults in 1. For (b), 8 needs one repair; 9 is met in the code; 10 and 11 can't be met yet.

| | | Evidence |
|---|---|---|
| **1** | **met**, three small faults below | search log: "clock: word 'stopped: clock'", "G3 stop and resume bit-identical: True"; road log, end: seven states "True" after three kills; "t = 2, row guard clear", "t = 4, row guard clear"; `STEPS` = 30. Words no log shows (laminar, weak swirls, not settled there, steps used up): tried by me, all as in the plan |
| **2** | **met** | "G4 ... energy lines met: True; own size of the balance 1e4; all lines met: False"; road log prints it with its block, words read after every step. At the edges the lines switch where the plan says (mine) |
| **3** | **met** | `HARD` = 5, 1 - 1e-6, ages (0.01, 1.15, 10), at t = 4 and at S1's state; road log: "at t = 4 at most 2 motions of one block cut", "averages raised 0". The sentence "DIDN'T TEST A HARD STATE" makes (a) fail (read, no log) |
| **4** | **met** | road log: "S4: the present program at S1's state, border 1e-08 ... maps without certificate 0". `cap_tight`, births whole, border the smaller of the two, uncertified means missed (read) |
| **5** | **met** | the six "condition 5" lines, G2 within 1%, balance log at 1e-4, 1e-6, 1e-10. *The cap is mine: for its failures I go by these logs only.* The trial case is forced on the whole evaluation, not on one map; the first two are forced on maps |
| **6** | **NOT MET** | "a guard refusal then ends (a) as 'guard'". **The word isn't given** (it says "S1 didn't converge, or row guard"), **and the end isn't kept: the same command, given again, solves the refused flow again** (words.log: guard asked twice for S1). The rest is met: weak swirls count, q isn't changed, seed 2 in the commit, no new q after 23:00, stop at 07:30 |
| **7** | **met** | `report` and `word`: residuals, own size, "all other lines met / NOT met", "ended by", r/r_max by block. The word itself tried by me |
| **8** | **not yet; one repair** | choice and RT2's line: by hand, not due yet. `lines_of` asks for the run's WORD, which comes only at its end: **RT6 at t = 5 but still running is refused, though the condition allows it.** Either repair it, or Ada says that only an ended run counts |
| **9** | **met in the code** | `near`: the run's own births, steps and last age; only over or not over printed; `dear`: 10 x (guide + 12 evaluations), over 5 h not started, for the second search too, both only before 02:00. Road log, part 2: "over 20%: (b) ends", "ten steps 0.1 h" |
| **10** | not due | S1 to S4: mine to read after the run |
| **11** | not due | by hand; the program doesn't ask for it |

**Small faults in 1**
- On "blew up" and on "near a row" the guard is never closed; its own text in the road log says "NEVER CLOSED: stops ... may have passed unseen". Close it on every way out.
- Step numbers and the size of the balance are printed before the guard has spoken. Section (d) says nothing of a refused solve is given. The page declares it openly; Ada should say yes or no.
- Real time saves every 5 steps, not every step. It comes back bit-identical, so I count it as met.

**The open choices**
- *"Blew up" means next q:* I say yes. It can't make (a) hold wrongly. It makes the case found less hard, so the q that blew up are named in (a)'s sentence. One risk: any error of kind ValueError or LinAlgError on the way is also called "blew up". The kind of error should be printed.
- *No certificate at the start means next q:* yes, on the same terms. The cap is mine, so Ada should decide this one.

**Not checked:** (a) and (b) at their real sizes; memory and time of `near` for a run with 500 ages (its fields alone are about 2.6 GB by my count, beside the state); the comparison script behind the seven "True" isn't in the repository.

# The new commit, 3914d90e (17:50 UTC): what changed. **Conditions 1 to 7 are met.**
Only the driver, its plan page and logs changed; search, words, cap and balance are the same files as in 2985d5d2.

| | | Evidence |
|---|---|---|
| **6** | **met now** | turbmom_v2_bench_factor_refusal.log: "(a) ended: guard, not held (in S1)", "not solved again", "solves asked for: 0", the same in S2; replayed by me, every line the same. My own mock refusal, with a stand-in guard that raises inside the driver ([log](refuse.log), [program](refuse.py.txt)): both kinds of refusal kept, the second command asks the guard nothing |
| **1**, small faults | **mended** | guard closed on refusal, on an error and on blowing up (mine, all four ways). Before the guard speaks only "step 3" is printed: road log, part 3. The comparison script is there; the road again bit-identical, seven times "True" |
| Open choices | as Ada decided | kind of error printed ("ended by ValueError: cannot convert float NaN to integer, at t = 0.44"), other kinds end the program, the skipped strengths listed at the end |
| **8** | narrower than ruled | "only an ended run counts": Ada confirms or not, before (b) |

*One case left open, no fault:* if the guard says it can't compare, the program ends with an error and keeps no mark. That is no refusal, but the command shouldn't be given again before somebody has looked.
**So (a) may start on 3914d90e,** by Ada's word of 17:37 UTC. (b) not: S1 to S4 first, then 8 to 11, then Ada.

# 76ddd21c (17:55 UTC): part (a) unchanged since 3914d90e. **Conditions 1 to 7 stay met; (a) may start on it.**
Read as a difference against 3914d90e: only `real_state` (for the wall search), the page and logs. My mock refusal repeated: the same lines.
**Condition 8** as narrowed by Ada at 17:47 UTC (only an ended run with "row guard: clear" and its WORD line): **met in the code.** factor_road.log, part 4: "not ended; condition 8: NOT met", "it hasn't reached t = 5", "largest <uv> was under 10% in the last two units", then "met" with lowered limits. This settles the repair asked for above. By hand, not due: RT2's frozen line, and the choice written down before the evaluation.

# 32a497a5 (18:00 UTC), after (a)'s first start ended by a fault: **clean; conditions 1 to 7 met. Going on is Ada's to say.**
**I missed the fault too.** I had read the filter for foreign errors and tried an error of another kind, not a LinAlgError; numpy's LinAlgError is a ValueError, so a real blow-up ended the program.
- **What changed** since 76ddd21c: one condition in `begin`, the page and logs. S1 to S4, words, limits, guard: untouched.
- **Tried:** the refusal log with its five forced errors replayed by me, every line the same (two kinds of LinAlgError and NaN: "blew up"; a shape error and a KeyError end the program); my mock refusal the same.
- **What had been seen when the repair was made:** strength 10 blew up at t = 0.16, strength 5 ended in a numerical error in its first units. No state, no number of a flow. So the repair can't have been steered by a result. The rule it restores ("blew up" means next strength) was fixed before the start.
- **To watch:** two of the strongest five blow up within the first steps at step 0.04. If the list ends without a hard case, that says something about the time step, not about the flow or form 1c.

**Ada's question (17:53 UTC): can the diff 3914d90e to 32a497a5 touch a state, a line, or any word but a skipped strength's? No.** In `src/` nothing changed. In the driver the new condition stands in the branch that is reached only after an error has ended a start, and its only ways out are "next strength" and "the program ends". `real_state` and its two limits are called by `near` and `wall_search` alone, never by part (a). So the word to go on is given, by Ada's leave.
**Words of skipped strengths** (Ada): the program's own reason, literally. The program's list says "blew up on the way" for every numerical error; on the page that word stands only where the state wasn't finite or passed the energy limit. Strength 5 is so far "LinAlgError: Eigenvalues did not converge".

# c935975b (17:59 UTC): **clean; the second start of (a) is from here.** It replaces 32a497a5.
Read against 3914d90e. Touches no state, no line, no converged word: the change stands in the branch after an error, and the words that steer the list ("clear", "hard", "near a row") aren't compared with the new reasons. New: the program itself now gives a skipped strength's reason literally ("no state: eigenvalues did not converge at t = 0.08 (LinAlgError)"); "blew up" only where the state wasn't finite or the energy passed 1e4. turbmom_v2_bench_factor_refusal.log with seven forced endings replayed by me: every line the same; my mock refusal the same.

# Part (a), read by the checker (18:10 UTC): **"no hard case in the whole list" stands. (b) doesn't start.**
Log factor_a.log at 02dd04d2, run from 32a497a5 (strength 10 at Re_tau 120 from the first start).
- **All 15 strengths, in the fixed order:** 13 gave no state at t = 4, each with the program's reason on Emmeline's page as in the log. Two reached t = 4 behind a clear guard: Re_tau 100 and 80 at 0.625, with 2 and 3 motions cut where 5 were asked. One of the 13, Re_tau 120 at 0.625, passed t = 2 and ended at t = 2.60. *(I first wrote 12 and counted that one among them; 13 and 2 make 15.)*
- **S1 to S4 weren't reached,** so conditions 10 and 11 have nothing to read. The search in factors is untested on a hard state. Nothing follows about it or about form 1c.
- The program's log says "blew up on the way" for all 13 (strength 10 in the first start); the page words them literally, as Ada ruled.
- **A remark, no finding:** the ends come at about the same time at all three Re_tau (0.16, 0.24 to 0.28, 0.36, 0.64 to 0.76 for strengths 10, 5, 2.5, 1.25), so after 4 to 19 steps of 0.04. On the first user, in real time, a step of 0.1 ran away and 0.05 didn't ([three answers](../cap/three_answers.md)); the flows here are stirred harder. So a step that is too coarse is possible, not shown. *(First version, and my message to Ada, said 0.05 ran away: that was in the search's own time, not in real time.)* Emmeline's look with finer steps, declared before it is made, can tell.
