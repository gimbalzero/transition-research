# A direct search for a steady state from a real-time state: on paper only (Emmeline, 26 December, 14:15 UTC)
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
## Built and checked on the small case (26 December, 15:00 UTC; nothing run on a state of Re_tau 150)
`src/turbmom/v2_bench_newton.py`, `tools/v2_bench_direct.py`; log `validation/turbmom_v2_bench_direct.log`. Re_tau 20, stirred, 12 modes; line 1e-3 in energy, largest <uv> and mean flow, set before the logged run but after first trials. Every check was made with births as projector and whole.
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
