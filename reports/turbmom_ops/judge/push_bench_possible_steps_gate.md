JUDGE REPORT  mode=GATE  item=push/bench/possible_steps.md  commit=5f93cba  (Leopoldine, 2026-12-26)
**VERDICT: NOT FROZEN.** Step 3 keeps R possible but isn't harmless: it creates energy, and in my tests it alone turned a calm search into a runaway. The loop isn't in the commit, and "settled" can't be read as written. P1 and P2 don't start; T1 to T3 as listed wouldn't have shown this. Missing: section "Missing".

## Findings
1. [decides] **The hold makes energy.** `inside` lifts each pushed-down motion and takes nothing away elsewhere. My test: form 1c with cap, 3 x 3 waves, 20 modes, Re_tau 60, plan.md's strong start, no stirring, step 0.05, the bench's own `inside`; energy over the start's:

   | Round | 0 | 3 | 6 | 9 | 15 | 21 |
   |---|---|---|---|---|---|---|
   | with step 3 | 1.00 | 1.06 | 2.2 | 20 | 121 | 2435 |
   | without | 1.00 | 0.75 | 0.57 | 0.45 | 0.32 | 0.27 |

   Until round 18 the plain step lowered the energy in all rounds but one; the rise is the hold's. All maps certified.
   Second test, a made-up state that is steady by a made-up stirring (not positive), 2% off: with the hold the energy was 1.7 times the true one at round 20 and 1e8 times at round 50; without, within 1.5% at round 20 (though 18% away in shape, and negative). These are small, coarse nets; at 7 x 7 waves it may be milder. That has to be shown.
2. [decides] **"Kept possible": yes for R, no for energy.** R + d never falls below one fifth of the bordered R, so R >= 0 to rounding. That is all that holds by construction. The page doesn't mention the added energy.
3. [decides] **The condition for "settled" can't be read.** (a) The empty wave (0,0) always counts as held (26 motions in T1, all rounds). (b) Motions are measured against at least 1e-6 of their wave's largest. At my made-up exact steady state 36 of 630 motions lie below the hold's edge, so "zero" fails at a true answer. (c) "Their energy" is the wrong measure: it was 1.0e-5 of the total where the hold gave 2.5e-4 of the production per unit time, and 1.1e-5 where it gave 1.9e-2. What matters is the energy added.
4. [decides] **The hold hides "settled but negative".** That word can never be given under it. If form 1c's steady equation has only a state with negative averages, this search hovers at it, held up. The frozen reading of N (expected to go negative) would be void with it.
5. [decides] **T1 to T3 don't cover what went wrong.** T1: the hold never acted (800 rounds; from energy 60). T2: one motion held, 1 to 3 cut, 14 to 126 maps an evaluation. T3 can't fail, by step 3 itself. T1 and T2 can fail, by slowness: T1 came within 0.1% (largest <uv> 0.11%) only at round 600. No round is named at which they are read. With 12 modes the point-by-point momentum miss stays at 1.9e-2, so plan.md's word can't be tested there.
6. [decides] **The loop isn't committed.** `inside` returns no count; nothing runs P1. Open forks: U renewed with R before or after the hold; "held" with or without wave (0,0); step 0.05 from round 1, or plan.md's growing step; whose end state starts A3, A4, B1, W.
7. [decides] **The arrival test lets a slow drift pass.** The channel's slowest viscous time is about 60 units. At that pace 0.5% in ten units leaves 2.8% to come. The tenfold momentum line catches this for the mean flow, not for the energy. "Moved" may mean end against end, which a swing passes.
8. [limits] **Is it only a search? Yes in equation, net and lines; no in words.** 800 for 400, arrival replaced, "negative" emptied. If a run settles with the hold adding nothing, the state is form 1c's.
9. [limits] **A new search after two without an answer is legitimate.** Residuals recomputed from the state decide, not the search. Repetition can bias which state is found, when one stops, and any "none" or "dies". So every search started is listed, whatever it gave.
10. [limits] **V-A1 used the same hold** (`renew_together` ends in `inside`). "Bends the way, not the end" is right for a settled state only; V-A1's "no answer" may be the hold's doing. So the suspicion against mixing is weaker than the page says.
11. [limits] 0.05 is fair as a start, 800 as a budget: 40 units are less than one viscous time, so "too short" stays a possible cause.
12. [limits] **The cap line can't be met.** On 200 of 394 maps of a made-up state (28 modes, all certified) the two solvers' M differ by over 1e-6 on 118, at most 2.4e-2, in nearly empty motions. M applied to R agrees to 7e-6 (median 5e-9). The solver itself looks sound.
13. [minor] `runs/A1.log` and V-A1's log aren't in the commit (`runs/` is ignored; b0e105b changed only status.md). "After round 12 only while mixing" can't be checked.

## Missing before a new gate
- A step that keeps R possible without making energy, or proof on tests as in finding 1 that what it makes doesn't matter; its loop and word program, committed.
- **Tests, added:** "T4: a state steady by a made-up stirring, with at least five motions cut and some below the border, from 2% off. T5: no stirring, plan.md's strong start, 60 rounds, Re_tau 60. In both the energy added by the hold is printed each round. Line: over any time unit it stays below 1% of the production. In T4 the distance is printed beside that of steps without the hold; growing in both means 'repels these steps' and isn't a miss." "T1 and T2 end by the rule for P1 or at 800 evaluations and are read there, against an answer on the same net and ages; T2 with 18 modes as well."
- **Held:** "Energy added by the hold = half the sum over waves of tr(R after step 3 - R before it), and the same with sizes of eigenvalues, wave (0,0) left out. Settled needs the second, per unit time, below 0.1% of the production in each of the last 20 rounds. If every other line is met and this one isn't, the word is 'held up': no steady state found, averages pushed towards negative. N isn't run with the hold."
- **Arrival:** "Over the last 20 time units each of the three numbers stays within a band of 0.5% (largest minus smallest). With a and b its changes over the first and second ten, b q/(1 - q), q = |b/a|, is below 0.5%; b below 0.02% passes. The run goes on until this holds as well, or to 800. The word is 'settled, steady over 20 units'; it isn't arrival.md's 'arrived'."
- **Cap:** "M applied to R within 1e-4 on all 200 maps, both certified; else the present solver is used."
- **Number of searches:** "Every search started on form 1c is listed with its word, A1 and V-A1 first. After P1 and P2 no further search by steps. One of another kind (Newton, or following a state from a stirred flow) needs its own gate, fixed before use. No state is preferred for its numbers; two different settled states are both reported."

## What each outcome allows to be said
- *Settled:* "A1 didn't settle, V-A1 gave no answer; a third search found a steady state in this box at this net": screen-grade. plan.md's full sentence only with A3, A4, B1 and B2 from P1's state, naming the third search.
- *Didn't settle, held up, died, however often:* "these searches from these starts found none", and what kept moving. Nothing about the form, not even "probably none".
- **"No steady state here"** needs an argument from the equation (a bound or budget no state can meet). "This branch ends" needs a known state (stirred, say) followed until it turns back before the stirring is zero, on two nets, borders and age sets, by a second program too.
- **"One that repels"** needs the state first: found by a Newton search with all residuals below the tenfold lines, then a growing disturbance of the search's own steps, memory recomputed, on two nets and borders. That says "repels this search". "Doesn't last" is about real time and needs W.

NOT CHECKED: A1's and V-A1's logs and states; 7 x 7 waves, Re_tau 150; T2 beyond round 200 (within 20%) and T1, T2 from energy 6; smaller steps with the hold; whether plain steps settle; whether all this was tried before the push; time of 800 evaluations. My tests held no benchmark row. T2 was stopped by my time limit before the row guard's second question. Scripts and logs: `tests/` beside this file.
