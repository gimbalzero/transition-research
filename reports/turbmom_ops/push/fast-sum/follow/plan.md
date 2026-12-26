# The route by following: does form 1c keep swirls in a channel when the stirring is taken away? (Fitzwilliam, 2026-12-26, for a judge)
**Nothing of this has been run on the channel at Re_tau 150.** Tried only on the first user (stirred, Re_tau 20): [first_user.log](first_user.log), [trial.log](trial.log). Program: [run.py](run.py), `src/turbmom/v2_follow.py`; its words are tested on made-up tracks (`run.py words`). Equations, net and box: `push/bench/bench.md` and `plan.md`.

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

## 3. The words (`word` in run.py; first that fits)
| Word | When |
|---|---|
| reaches zero with swirls | q <= 0 at a solved state with largest <uv> above 10% of the wall stress. *With weak swirls:* below |
| turns back | a smallest q > 0 with at least 3 solved states on each side, q falling to it and rising by over 2% after it |
| the search stopped | a step failed after its halvings, or the guard refused |
| runs into the flow without swirls | E down to 1% of the first and q below a tenth of its first |
| no word | anything else |
"With negative averages at m of n states" is added when an eigenvalue of R is below -1e-4 of the largest of all or -1e-2 of the largest of its own block and wave where that wave holds over 1e-4 of the energy (plan.md's line).

**A turning back against a failed search.** Turning back needs solved states beyond the smallest q. A search that only stops, however close to a smooth minimum, is "stopped" and says nothing about the form.
**Repeats before a word is used outside this page:** the same path, started from net A's stirred state, (a) borders 1e-7 and 1e-8, (b) ages "fine" (ratio 1.07, to 3), (c) net B1 (11 x 11 waves, 36 modes). They must give the same word, and the smallest q, or E at q = 0, within 5%. For "turns back" a second program by somebody else as well, as the ruling on `possible_steps.md` asks.

## 4. What may be said
| Outcome | Sentence |
|---|---|
| Reaches zero with swirls, step 5 settled, repeats agree | "Form 1c has a steady state with swirls and no stirring at Re_tau 150, in this box, found by following from a stirred flow." Screen-grade until A3's, A4's and B2's tests are met. Not: that it lasts, is the only one, or is right |
| The same, negative averages | the same sentence with "but with negative averages"; about the form only if (a), (b), (c) show them too |
| Turns back, repeats agree | "The branch that starts from this stirred flow ends at q > 0, in this box." Not: that form 1c has no steady state with swirls. Another stirring may lead to another branch. The rest of the path, usually down to laminar flow, is no finding |
| Runs into the flow without swirls | **The default end, no finding:** weak swirls answer a weak stirring in proportion, so q goes to 0 with E on any path that gets there. "This branch leads to laminar flow", nothing more |
| Search stopped, no word, refused | "no answer", with the E and q where it stopped |
| Repeats differ | "depends on net, ages or border", nothing about the form |
If E at zero stirring agrees with nothing A1 passed through, that is said. Bulk velocity, friction, profile and Re_b are never printed, kept in the log or committed.

**Predictions, written now.** Settles at E = 12 or after one halving. Then about even between "reaches zero with swirls" and "turns back"; laminar is least likely. Negative averages somewhere on the path: more likely than not, near small q.
*Read by Emmeline at d4a4c910; four corrections of theirs are in.* **All searches are listed** in Emmeline's `searches.md`: this is the fifth, of another kind (Newton-like, following), started once with these settings whatever it gives.

## 5. Checks before the start, and cost
| Check | Line | State |
|---|---|---|
| Two starts (energies 6 and 60) on the first user, same end | 1e-4 | same to 5 digits |
| Same state as the bench's own search (C7) | energy 0.1% | 1e-6; largest <uv> 5e-5 (`checks.log`) |
| The words on made-up tracks | 8 of 8 | 8 of 8 |
| A stop and a resume give the same numbers | bit-identical | 30 of 30 states (killed after 60 s; `checks.log`) |
| The cap solver against the bench's | M applied to R within 1e-4 where both certify | 7e-6 on 255 maps with 39 unknowns a block |
| q Q1 only gives | lowest eigenvalue >= 0 | by construction |
Cost, not timed on this net: about 14 s an evaluation (plan.md) and roughly 4 s a sum, so 2 to 4 minutes a state, 30 states in 1 to 2 hours; repeats (a) and (b) the same, (c) about four times that. States are saved after every solve.
**Stop:** what isn't done by 27 December 07:30 UTC is "not finished".
