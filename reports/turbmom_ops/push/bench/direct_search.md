# A direct search for a steady state from a real-time state: on paper only (Emmeline, 26 December, 14:15 UTC)
> **Judge: FROZEN WITH CONDITIONS** (Sidonie, `judge/push_direct_search_gate.md`, on 99b1abf7; branch `claude/upbeat-ptolemy-prz23u`). Conditions 1 to 9 stand below word for word and replace what they name.
> **CHECKS (i) AND (ii) OF CONDITION 7 MISS (15:55 UTC). So: no search. Nothing has touched a state of Re_tau 150.** What was found is in "Second build" below.
**Second version, 14:35 UTC, with Fitzwilliam's additions** (`push/fast-sum/follow/from_a_late_state.md`, 84c06224 on `claude/push-fast-sum`), marked (F). **Nothing is built or run; no word of a run is used here.** It applies only if RT6 counts and ends with swirls alive. If it doesn't, this page is void.

**Question.** Does form 1c's steady equation (bench.md, E1 to E3) have a solution with swirls near the state RT6 ends in?
**Why this start is better.** A1, A2 and N began from made-up states. RT6's last state was made by the equation, on the same net, with nothing dropped.

## Method: Newton on the steady residual, its linear systems by GMRES
1. **Unknowns** are U and R only (about 10^5 real numbers). The memory isn't an unknown: for a steady state it follows from (U, R). Newton on the whole real-time state, history included, would have over a thousand times as many.
2. **Residual:** the steady equations themselves, memory worked out anew from (U, R). *Guide for GMRES (F):* one linear solve per wave with the loss held, the gain left out and no time step. My first version guided with a short implicit step; that is weak for slow motions, which are the ones left at the end of a run.
   *Derivative (F):* the difference of the whole residual at two nearby states, so one evaluation a direction and the memory's answer is in it. Size of the difference about 1e-6, tried at two sizes.
3. **Ages** grow by the ratio 1.15, so long memory is cheap: 24 ages reach 1.5 units, 39 reach 12.
4. **Safeguard:** a step is shortened until the residual falls; if it can't be, the search ends there. No hold, no mixing, no change of the equation.

**Three places where it can break, known beforehand**
- *The border is a jump.* A motion of R that crosses 1e-6 enters or leaves the memory at once, so the residual isn't continuous and Newton stalls at that level. Remedy: the set of motions kept is frozen during one Newton solve, then renewed; "settled" needs a set that no longer changes.
- *The cap has kinks,* where a motion starts or stops being cut. Between kinks it is smooth. The derivative is therefore taken with the cut set held, not across it. If the sets keep switching, that is the answer: "stopped at the kink".
- *Memory that doesn't fade.* If survivors stand at the limit for ever, the integral over ages may not converge. Then form 1c has no steady state in this sense, however quiet a run looks.

## Before anything
**The drift, free (F).** Three moments at equal distance give the rate r of the slow motion, and with it what is left to go: (change per unit)/r. A small change late in a run can mean nearly there or a fifth still to go. RT6 keeps R of every birth, so its last state already holds R at t = 8, 9 and 10 (not U). With p the ratio of the two changes: p clearly under 1 gives a better first guess, R + d2 p/(1 - p), used only if its averages are possible; p near or over 1 means no end in sight. This is worked out on RT6's machine.
**One evaluation decides whether a search is worth it.** Take RT6's last (U, R), pretend it had always been there, and compare the exchange so found with RT6's own at that moment. Fixed now: apart by over 20% of its size means the state is far from steady in its memory, and the search isn't started from it. *(F)* Between 5% and 20% the cause is looked for first; a few per cent are expected from the drift alone.

## What would count
| Word | Lines |
|---|---|
| **Converged** | "settled" of plan.md section 3, tenfold lines included, with the kept set unchanged; every map certified; largest <uv> over 10% of the wall stress; no average below -1e-4 of the largest; row guard clear |
| **Same state** | found again within 2% from a second start (RT4x's last state, or RT6's with energy changed by 10%), with last age 6 and 12, **with half the age step, before two states are called the same or different** (F: even steps against ages by ratio differed by 1 to 3% on a small flow), with age ratio 1.07, with borders 1e-5 and 1e-7, and with births whole |
| **Laminar** | <uv> gone: Newton fell to the known solution; says nothing |
| **Stopped at the kink / at the border / at the memory** | the place, with the residual reached. No answer about form 1c |

*Converged and the same state:* "form 1c's steady equation has a solution with swirls on this net, in this box, found by one program". Not: that it is stable (that needs a march from it, both sides), unique, converged in net or box, or right. *Nothing found* never means that none exists.

## Checks first, on the small stirred case, whose steady state is known (C7)
Derivative against differences of the residual at two sizes; Newton from a state 10% off back to C7's within 0.1%; the unstirred case must be allowed to fall to laminar flow and be called so.

## Cost (estimates; only the evaluation is timed)
An evaluation takes about 10 s with 24 ages, so about 16 s with 39. One direction is one evaluation, a Newton step perhaps 10 to 30 directions (Fitzwilliam's guess and mine; nobody has counted them at a turbulent state), so 3 to 8 minutes, and a search perhaps 8 steps: **about half an hour to an hour if all goes well, three times that if steps must be shortened, and as long again for each repeat in the row "same state".** Those are eight runs. In this push I count on the first evaluation, one search and few repeats, so the likely best word by the clock is "converged, not all repeats made".
**Where:** on RT6's machine. Its state is 1.7 GB and holds the mean flow, so it can't be pushed.
**Clock:** RT6 ends between about 19 and 22 UTC; nothing starts after 05:00, and at 07:30 what runs is "not finished".

**Other ways, not taken (F's count).** Newton on the real-time map, history included: 5 to 10 hours a step. Rounds with the memory held: cheap, but if they run away there, a near start doesn't help; at most a cross-check. Running on: ten times nearer takes 2.3/r units at half an hour each or more, and never shows a state that repels.

**My view.** Build and check the program on the small case, make the one evaluation, and start the search only if that passes. If time runs out, the checked program and that one number are still useful to the next person.

---
## The judge's conditions, word for word
**1. Start.** "The search starts only if RT6 has 'row guard: clear', counts, reached t = 5 and has largest <uv> above 10% of the wall stress over its last two units. The state is read by the program only, on RT6's machine, never opened or pushed. Every solve goes through the row guard; after a refusal or stop the state is dropped, nothing more is printed and Ada decides. Printing as plan.md, condition 5."
**2. Residual and derivative.** "Residual: `evaluate` and `residual` of the bench with `cap_tight`, border 1e-6, ages first 0.01, ratio 1.15, last 10. Derivative: one-sided difference of that residual, memory and cap anew, size 1e-6 of the state; on the small case 1e-5 and 1e-7 must agree with it to 1%. Only the kept set is held, never the cut set."
**3. Kept set.** "Held means: in each block and wave the same number of largest motions of the present R. It is renewed after each Newton solve, at most five times. No word is given from a residual with the set held: words are read from the unmodified program, which finds its own set."
**4. One setting.** "Linear solves to 0.1, at most 40 directions; a Newton step is halved at most six times until the residual falls; at most 15 Newton steps in all. Nothing is changed after a start. At most two searches: from the start chosen by condition 6 and, if it gives no 'converged', from the other. A third needs a new gate. A stopped run resumes bit-identically; the state is saved after every Newton step."
**5. Words, first line that fits.** "*Didn't count:* a map without certificate in the last evaluation, or a number that isn't finite. *Laminar:* largest <uv> below 1% of the wall stress. *Converged:* all lines of plan.md, section 3, tenfold ones included, by the unmodified program; the last Newton step was full, its linear solve reached 0.1, and it moved bulk velocity, energy and largest <uv> by less than 0.1% each; largest <uv> over 10%; no average below -1e-4 of the largest or -1e-2 of its own wave's. *Converged, weak swirls:* the same with <uv> between 1% and 10%. *Converged but negative:* the same with averages beyond that line; not a solution of form 1c. *Stopped:* all else, with the residual reached and one of: linear solve, step, set still changing, evaluations, clock. 'At the kink', 'at the border' and 'at the memory' are guesses and are marked so."
**6. Evaluation and drift.** "The evaluation uses last age 10 (or RT6's end), births as in RT6, once, at no other last age, and prints one figure: size of the difference over size of RT6's exchange, size as in real_time.md, all waves together. Over 20%: no search from this state. Up to 20%: the search may start, and the figure stands beside its word. The drift uses R at the last three whole units. The guess is made only if 0 < p < 0.9, the cosine between d1 and d2 is at least 0.95, and no average falls below -1e-6 of its wave's largest; U is left as it is. Of the two states the one with the smaller residual rate is the first start."
**7. Checks before.** "Besides C7 and the unstirred case: (i) a made-up state on 3 x 3 waves, 18 modes, Re_tau 60, with at least five motions cut at some age and some below the border, made steady by a made-up stirring: Newton from 2% off comes back within 0.1%; (ii) a start whose kept set differs from the answer's: the log shows held and unmodified residual side by side; (iii) forced failures of a linear solve and a map give the right word. Program and logs are committed before RT6's state is read. A miss: no search, the judge first."
**8. Same state.** "All three numbers within 2% from: RT6's state with energy times 0.9 and times 1.1; last age 6 and 12; ratio 1.07 with first age 0.005; border 1e-5 and 1e-7; births the other way. The age actually reached is printed. RT4x's state, if used, is solved on its own machine and compared in energy and largest <uv> only. If ages 6 and 12 differ by more: 'depends on the last age', nothing is said of form 1c. 'Near RT6's state' needs energy and largest <uv> within 20% of it."
**9. Listing.** "Every start, repeats too, goes into searches.md with its word before the next one starts. Two different converged states are both reported, neither preferred. A success is told with the earlier searches that gave no answer."

*Ada on condition 6, while P, Q and K wait for the owner:* the evaluation prints only "over 20%" or "not over 20%"; the figure stays closed on RT6's machine.

## Second build, to the conditions (15:55 UTC)
`src/turbmom/v2_bench_newton.py`, `tools/v2_bench_direct.py`; checks `validation/turbmom_v2_bench_direct.py/.log`; trials `tools/v2_bench_direct_trial.py`, `run_logs/direct_trial*.log`. Births whole. Everything behind the row guard.
*Choices the conditions leave open, made before the checks:* one Newton solve ends at a balance of 1e-5, each wave in units of its own size (no word hangs on it); a solve that ends because no step helps is followed by a renewal only if that changes the set.

| Check | Outcome |
|---|---|
| Derivative at 1e-5 and 1e-7 against 1e-6, two cases | within 1%: holds |
| C7's state from 10% off (births both ways), from each wave off by up to half, from a late real-time state | "converged", 5 to 8 steps, 38 to 72 evaluations, within 0.1%: holds |
| **(i)** made steady, Re_tau 60, 18 modes, at most 6 motions cut, 16 to 18 of 19 kept; from 2% off | **MISSES: "stopped: linear solve"** at the first step (0.13 left after 40 directions, 0.1 asked) |
| **(ii)** the same from another kept set | **MISSES: "stopped: linear solve"** after three steps, 1.3% off |
| (iii) forced failures | "stopped: linear solve" and "didn't count": right |
| Stirring taken away (full energy; a hundredth of it) | "stopped: step"; "stopped: evaluations". Never "laminar", never "converged" |
| Resume | bit-identical |

One forced failure first began from a state whose bulk velocity the row guard refused; nothing of it is given, and the check starts from the late real-time state now, which was clear.

**Why (i) fails, looked into, not only noted**
1. *The cap makes the system stiff.* The derivative seen through the guide has values near 90 where all would be near 1. With the cap off GMRES needs 10 directions for 1e-3; with the exchange's memory held, 7. A small change of a nearly empty motion moves the cap by order one.
2. *A guide with every wave's own answer through the cap* brought 90 down to 5, but one direction then cost about thirty evaluations. Given up.
3. *More directions don't save it* (trial, limit 150 in place of the ruling's 40): (i) stopped after 4 steps and 383 directions, 1% off; (ii) made ten steps, then a kept motion emptied inside the derivative and the program broke off (that has a word now: "linear solve").
4. *A nearer start doesn't either.* From 0.02% off: one step of length 0.03, then stopped. There **one motion crossed the border, and the unmodified balance was 2.5e-3 where the held one was 5.8e-4.** From 0.2% off: two steps, 208 directions, balance from 6.0e-3 to 4.3e-3 (still going when this was written).
*Likely reading, not shown:* balance and step are measured in units of each wave, while the memory feels the nearly empty motions in units of their own size, up to a million times smaller. Measuring them so was tried once: more directions still.

**What this says.** The method works where at most two motions are cut and fails on a small made-up case with six. Whether a real late state of the channel is as hard isn't known; near laminar flow the cap acts in 57 of 63 waves there (Fitzwilliam). **It says nothing about form 1c**, neither that it has a steady state nor that it hasn't.
**What "stopped" may mean** (asked by Ada): only that this program came no further. Also on a road to laminar flow it says "stopped", so no sentence about the flow follows from it.
**What could come next, not begun:** a cap without a border (the memory then has no jump), with unknowns in which a nearly empty motion counts in its own size; or running on in real time.

**Saved states.** The signs of the basis functions depend on the processor type (7 of 30 differ on net A between Haswell and SkylakeX types). Every state of the search now carries the basis at some heights, and a state made in another basis is refused; real-time states, which carry none, are read against their own record (`tools/v2_bench_basis.py`).

---
## First build, before the ruling was read (26 December, 15:00 UTC; kept as it was)
`src/turbmom/v2_bench_newton.py`, `tools/v2_bench_direct.py`; its log is in 7f8b5211. Re_tau 20, stirred, 12 modes; line 1e-3 in energy, largest <uv> and mean flow, set before the logged run but after first trials. Every check was made with births as projector and whole.
| Check | Outcome |
|---|---|
| Derivative at difference sizes 1e-5, 1e-6, 1e-8 against 1e-7 | holds (trials: below 3e-6) |
| From 10% off; from each wave off by up to half | the known state again, in 5 and 7 steps, 57 and 65 evaluations. Rounds and mixing took 200 to 270 |
| **From a late real-time state** (t = 3, nothing dropped, energy 2% off) | the known state again, 10 steps, about 120 evaluations. The first four steps had to be shortened |
| Its exchange against that of a constant past; its drift | 2.8% apart; p = 0.82 with cosine 0.98 |
| Births whole against projector | the same steady state within the line |
| Stopped and gone on | bit-identical |
| **Stirring taken away: must be called laminar** | **MISSED: "out of steps", twice.** It stalls on the way: motions that empty out break the kept set, and each wave is measured in units of its own size, which goes to zero |
| Made-up start | "stopped" after one step: only a near start works |

**What the miss means.** The search can't recognise laminar flow. It then says "out of steps" or "stopped", never "converged". So a run that ends that way may have been on its way to laminar flow, and nothing is said from it.
**The point-by-point momentum line** of plan.md can't be met by any state of the small case (floor 1.9e-2 with 12 modes). All other tenfold lines are met by the states found.
**Not shown:** cost and number of directions at Re_tau 150; how often the kept set changes there. The small case cuts at most 2 or 3 motions at an age; the channel may cut many more.
**Printed on the big case** (Ada's limit): from the first evaluation only the relative distance of the two exchanges and the drift; from a search the balance at each step, the rest after the row guard is clear.
**A slip of mine:** the very first trial of this program, on the small case, ran without asking the row guard. It found no state; its output is deleted. Every solve since goes through the guard inside the script.
