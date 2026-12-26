# The route by following: does form 1c keep swirls in a channel when the stirring is taken away? (Fitzwilliam, 2026-12-26)
**When this page was frozen nothing of it had been run on the channel at Re_tau 150.** Tried only on the first user (stirred, Re_tau 20): [first_user.log](first_user.log), [trial.log](trial.log). Program: [run.py](run.py), `src/turbmom/v2_follow.py`; its words are tested on made-up tracks (`run.py words`). Equations, net and box: `push/bench/bench.md` and `plan.md`.

**Question.** A1, V-A1 and A2 looked for a steady state of form 1c from made-up averages and gave no answer. Stirred flows settle quickly. So: settle a stirred channel, take the stirring down to nothing, and see where the state goes.

## 1. How a state is solved
0 = L[U] R + h.c. + X(R) + q Q1, and the mean-flow equation. One round: memory (fading and cap) from the present state, held; then U, R and q together in one linear solve, gain and loss, mean flow and stress included (GMRES to 1e-2). **No hold, no mixing, no pseudo time.** Averages may go negative; they are reported, never lifted.
**The swirls' energy E is prescribed and q is solved for.** So where a branch turns back in q, the solve doesn't break down: a turning back is a smallest q with solved states on both sides. (It would break where E itself turns; then the word is "the search stopped".)
Residuals are always taken from the state itself, memory recomputed. On the first user this takes 11 to 12 evaluations where the bench's search takes 199 to 266, and 2 to 3 for each further state.

## 2. The run, everything fixed now
| Item | Value |
|---|---|
| Flow, net A | plane channel, Re_tau 150, box pi x pi/2, 7 x 7 waves, 28 modes, ages of plan.md, border 1e-6, mirror symmetries |
| Stirring | Q1 = `start_stirring` of the bench: exp(-e/e5) in the viscous motions of each wave. It only gives (all eigenvalues >= 0), prefers no direction. Scaled to supply 1; q its strength |
| Start | plan.md's strong start scaled to E = 12, twice A1's |
| 1 | without the cap at E = 12. Fails: E doubled, at most twice |
| 2 | the cap on, same E |
| 3 | E taken down by 0.85 a step, each state from the last scaled by the step. A step that fails is halved (in ln E), at most 4 times |
| 4 | end of the path: q <= 0 reached; or E below 1% of the first; or a step fails after 4 halvings |
| 5 | if q crossed zero: q = 0 exactly, E free, from the last state before |
| Solved means | sizes of all eigenvalues of dR/dt, summed, <= 1e-3 of the supply (production + stirring), mean flow's own residual <= 1e-3 of the driving, E to 1e-3, every map certified, within 25 evaluations. At step 5: 1e-4, and plan.md's tenfold lines are printed by the bench's own measure: work against loss 0.05%, own momentum integral 5e-4, point by point 5e-3 with its floor. "Settled" needs all of them |
**Row guard:** asked with Re_tau before and with Re_tau and Re_b in one call after every solve. Before the solve it says "can't tell yet" for Re_tau 150. A refusal at step 1: the state is dropped, E is halved, at most 5 times (rule of [guard_rule.md](guard_rule.md)); later: the run ends, Ada decides. Strong stirring slows the mean flow, so a refusal at E = 12 is possible.

## 3. Conditions of the ruling, word for word (`judge/push_follow_gate.md`, verdict: frozen with conditions, 26 December)
They replace the first version's words, and go before section 2 wherever the two differ.

**1. Section 3, words:** "Read from the start of the path. *Turns back:* the first state i with q > 0, q the smallest so far, falling over the three steps before it and rising over the three after it, q later on the path (before any q <= 0) more than 2% above it, and stirring there at least 2% of the supply. States i-3 to i+3 are solved again to 1e-4 and must still show it. What the path does later doesn't undo the word. *Reaches zero:* q <= 0 at a solved state AND step 5 settled, with E within 20% of the two states around zero and largest <uv> above 10% of the wall stress (else 'weak swirls'). Step 5 not settled: 'no answer at zero'. If both fit, both are said, in order. Then stopped, runs into, no word, as written." Tested on finding 1's tracks (d = 0.5 to 1.5, first energies 6, 12, 24, steps 0.85 and 0.92), log committed.

**2. Section 2:** "Any exception in a round, a number that isn't finite, or a linear solve that leaves more than 0.1, is a failed solve and is halved like one. Tested once by a forced failure, stop and resume included."

**3. Section 2:** "A step whose state differs from the scaled last one by more than 20% (root of the summed squares, over the new state) is a failed step. If it stays so after the halvings the word is 'the search stopped, at a jump'."

**4. Section 3, negative averages:** "At a state beyond the line for negative averages the cap's demand can't be met; the program leaves those motions without memory. Such a state isn't a solution of form 1c. The path goes on, and a word that rests on such a state (i-3 to i+3, the last two before zero, or step 5) is given as 'of the program's extension', whatever the repeats say."

**5. Row guard:** "'No such flow' at step 1: dropped, E halved, at most 5 times, no doubling afterwards; at any other step the run ends. 'Near a row' at ANY step, step 1 included: the state is dropped, the run ends, Ada decides; no other E is tried. The log says which of the two, without a number; the guard's text goes to the closed file only, tracebacks included."

**6. Files:** "The state settled with the cap at the first energy is kept in its own file, with its hash in the log; every repeat starts from it. All programs, the bench's three files included, stand in one commit, named in the log and on this page."

**7. Before the start, on the first user:** "Step 5 and the bench's lines are run once by the program on any case that crosses zero, made up by hand if need be, and the log is committed. The page says: first energy, way in and predictions were written after A1, V-A1, A2 and the small flow's path were known."

**How the program does it:** words in `word` and `turning` (run.py); logs: words.log, forced_failure.log and forced_failure_resumed.log (halved once, stopped, resumed, bit-identical), zero_by_hand.log (a constant stirring hidden beside q; step 5 settled, all four lines of plan.md hold). The count of halvings eases by one after each solved step. A repeat that misses the first state's energy after the carry is scaled to it.
**Condition 7, said here:** the first energy, the way in and the predictions were written after A1, V-A1, A2 and the small flow's path were known.
**Repeats before a word is used outside this page:** (a) borders 1e-7 and 1e-8, (b) ages "fine", (c) net B1. Same word, and the smallest q, or E at q = 0, within 5%. For "turns back" a second program by somebody else as well.

## 4. What may be said (all screen-grade, "in this box, on this net, from this stirring")
| Outcome | May | May not |
|---|---|---|
| Reaches zero, step 5 settled, no negative average there, all repeats agree | "Form 1c's steady equation has a solution with swirls and no stirring at Re_tau 150, found by following from a stirred flow." | that it lasts, is the only one, is converged, right |
| The same, repeats missing or different | "One net gave such a state; not repeated" / "depends on net, ages or border" | anything about the form |
| Reaches zero, negative there | "The program finds a state with negative averages, where form 1c's cap can't be met. It isn't a solution of form 1c." | "form 1c has a steady state, but with negative averages"; "form 1c has none" |
| Turns back, repeats and a second program agree | "Followed down from this stirred flow, this branch turns back at a stirring above zero." | "form 1c has no steady state with swirls"; "ends" |
| Turns back, no second program yet | "This program sees the branch turn back; unchecked." | the sentence above |
| Runs into the flow without swirls | "This path went down to weak swirls that follow the stirring. No finding." | "form 1c dies", "goes laminar at zero stirring" |
| Stopped, jump, no answer at zero, no word, refused, not finished | "No answer", with E and q where it stopped (after a refusal: the last accepted state) | anything about the form, however close q was to zero |

**Predictions, written now.** Settles at E = 12 or after one halving. Then about even between "reaches zero with swirls" and "turns back"; laminar is least likely. Negative averages somewhere on the path: more likely than not, near small q.
*Read by Emmeline at d4a4c910; four corrections of theirs are in.* **All searches are listed** in Emmeline's `searches.md`: this is the fifth, of another kind (Newton-like, following), started once with these settings whatever it gives.

## 5. Checks before the start, and cost
| Check | Line | State |
|---|---|---|
| Two starts (energies 6 and 60) on the first user, same end | 1e-4 | same to 5 digits |
| Same state as the bench's own search (C7) | energy 0.1% | 1e-6; largest <uv> 5e-5 (`checks.log`) |
| The words on made-up tracks | the judge's tracks, one word each; 15 of the program's own | 6 of 7, the shallow dip (d = 0.9) depends on the step, as the ruling foresaw; 15 of 15 |
| A stop and a resume give the same numbers | bit-identical | 30 of 30 states (killed after 60 s, `checks.log`; again with a forced failure) |
| The cap solver against the bench's | M applied to R within 1e-4 where both certify | 7e-6 on 255 maps with 39 unknowns a block |
| q Q1 only gives | lowest eigenvalue >= 0 | by construction |
Cost, not timed on this net: about 14 s an evaluation (plan.md) and roughly 4 s a sum, so 2 to 4 minutes a state, 30 states in 1 to 2 hours; repeats (a) and (b) the same, (c) about four times that. States are saved after every solve.
**Stop:** what isn't done by 27 December 07:30 UTC is "not finished".
