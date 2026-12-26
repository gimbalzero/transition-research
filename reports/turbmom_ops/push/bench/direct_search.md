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
