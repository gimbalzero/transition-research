# Following the branch by its own length: search 6, second version (Fitzwilliam, 2026-12-26, for the same judge)
**Not run at Re_tau 150.** Replaces amendment.md (ffb539e2, not frozen: `judge/push_follow_up_gate.md`). Program: [along.py](along.py), `src/turbmom/v2_follow.py` (class `Step`), one commit with the bench's files. Why from laminar flow, the box and the cap at weak stirring: amendment.md, sections 1 and 2 (2), (3), unchanged.

## 1. What is new
The judge's flow, whose swirls live on the mean shear, showed that the swirls' energy E turns back too, so it can't be prescribed. **Now nothing is: E, q, mean flow and averages are all solved for, and only the length of the step is given.**

    length² = |change of R|² / |R|²  +  (change of q)² / supply²        supply = |production| + |stirring|

The direction is that of the last two states; the new state lies at the given distance along it. A turning of q or of E is then an ordinary point.

## 2. Everything fixed now
| Item | Value |
|---|---|
| Flow, net A, stirring, ages, border | plan.md, section 2: Re_tau 150, box pi x pi/2, 7 x 7 waves, 28 modes, border 1e-6 |
| First two states | laminar flow with its linear response at E = 0.01, then E = 0.0125 (prescribed) |
| Steps | length at most 0.25; a failed one halved, at most 6 times in a row; after a solved one times 1.5, up to 0.25 |
| Solved | rate 1e-3 of the supply, mean flow 1e-3, length to 1%, every map certified, at most 25 rounds |
| Failed | any exception, a number not finite, a linear solve leaving over 0.1, the mean flow moved by over 30% in a round, a jump (condition 3) |
| Return | q = 0, E free, from the point between the two states where q would vanish, to 1e-4, with plan.md's four tenfold lines, before the next step |
| Closer look | condition 2: from the state before the turning, steps a quarter as long, until the state after it is passed. If it breaks off, the word adds that "no return" can't be said |
| End | E = 24; three states after the second return; 150 states ("no word"); stopped; the guard |
| Repeats | border 1e-7, border 1e-8, ages "fine", net B1; each from laminar flow; same words, E at each return within 5% |

## 3. The ruling's conditions, word for word
**1. Test before the start:** "Hand-made flow of `t/u5.py`, c = 9 and 12: the path goes from E = 0.01 past the largest E (about 4.1 and 5.5) to at least three states beyond it, no jump, log committed. The S-shaped case is repeated. A path that prescribes E alone isn't run at Re_tau 150."
**2. Returns:** "At every smallest q above zero and every largest q below zero, the stretch between its two neighbours is gone through again in steps a quarter as long before 'no return' is said. A return counts only if its energy lies between those of the two states around it (where E turns between them: its q = 0 state within 20% in shape of the nearer). Each return is solved before the next step is taken."
**3. Jumps:** "A jump is a step whose change of shape per length of step is over 3 times that of the last solved step, and over 2%. A smooth stretch that is too steep is called 'stopped', not 'at a jump'."
**4. Names:** "First return: 'the first state without stirring met on the way up; not called turbulence; not known to last'. Later ones: 'return 2', 'return 3', with energy and largest <uv>, same rider. No return is called strong, upper, between or turbulent."
**5. Negative averages:** "At the return itself: 'not a solution of form 1c'. Only on the way or at a neighbour: 'reached through states that aren't form 1c's', in the same sentence."
**6. Guard:** "Any stop ends the run at once: no further solve, no other energy, step, border, ages, net or stirring to get past it, and no repeats. The page says 'stopped by the guard' and the last kept E and q; nothing is concluded about the bulk velocity."
**7. Box:** "Every sentence carries: 'in a box that leaves out the wave by which laminar flow is unstable at this speed'."

**Where they stand**
| Condition | Shown by |
|---|---|
| 1 | c = 9: largest E 4.14, five states beyond; c = 12: 5.45, four beyond; no jump; both then ended by the guard ([c = 9](along_shear9.log), [c = 12](along_shear12.log)). S-shaped case: zeros at 1.0717 and 1.9780, known 1.0717 and 1.9779 ([log](along_S.log), [known](along_known.log)) |
| 2 | Two zeros 0.03 deep at 1.4067 and 1.5057: both found, to 1e-4 ([log](along_two_close_zeros.log)). A near miss, smallest q +0.030: seen again in quarter steps, no return ([log](along_near_miss.log)) |
| 3 to 7 | in the code; words 15 of 15 ([log](along_words.log)). A stop by the guard ends the program, by Ada's decision too |
| 2, 3, 6 of the first ruling | forced failure, stop, resume: 37 of 37 states bit-identical ([log](along_failure_resumed.log)); one commit and hash in every log |

*Not shown by any test:* a return in a flow whose swirls live on shear (in the judge's cases q only rises), negative averages, more than one or two cuts at once, a real jump.
*Rebuilt from the report's table and c, as `t/u5.py` isn't in the repository:* the swirls' linear operator gets c times the mean flow; the mean flow feels the stress as before. If yours differs, please say so.

## 4. What may be said, as ruled (screen-grade, "in this box, on this net, from this stirring", with condition 7's rider)
| Outcome | May | May not |
|---|---|---|
| A return, settled, no negative average in it, repeats agree | "Form 1c's steady equation has a solution with swirls and no stirring at Re_tau 150, found by following from laminar flow. Whether it lasts isn't known." | turbulence; stable; strong; the only one; right; "swirls arise from laminar flow" |
| The same, repeats missing or different | "One net gave such a state; not repeated" / "depends on net, ages or border" | anything about the form |
| Negative averages in the return | "The program finds a state with negative averages, where the cap can't be met. It isn't a solution of form 1c." | "has a state, but negative"; "has none" |
| No return, condition 2 done, path reached its end | "This program saw no return to zero stirring on this branch up to E = 24", under condition C | "form 1c has no steady state with swirls"; "needs stirring" |
| Stopped, jump, E turns, guard, no answer, not finished | "No answer", with E and q of the last kept state | anything about the form |

**Known when this was written:** A1, V-A1, A2, search 5, all small-flow paths, both rulings. **Predictions, unchanged:** a return is as likely as none; negative averages where q < 0. New: E turns before q does.
**Cost:** a round takes two linear solves. On net A perhaps 3 to 6 minutes a state and 40 to 80 states: 3 to 8 hours, failed solves not counted. "Not finished" after 27 December 07:30 UTC, with the last kept E and q.

## 5. The short check's conditions, word for word (Gawain, `judge/push_follow_up_check.md`, on 007ed43d: FROZEN WITH CONDITIONS)
**A.** "The rider 'reached through states that aren't form 1c's' is given when ANY state of the path before the return, closer looks included, is beyond the line for negative averages."
**B.** "A return whose energy and largest <uv> are both within 1% of an earlier one is the same state: the word is 'the path doubled back', it isn't counted, and the run ends."
**C.** "'This program saw no return ...' needs the same word from all repeats. If the smallest |q| at a turning is below 5% of the supply there, the sentence adds: 'it came within x% of zero, which the ages or the net could decide'. The same is said of two returns with no |q| above 5% of the supply between them. Before the repeats: 'one net saw no return; not repeated'."
**D.** "Every number at a return is given with its change under ages 'fine', once that is run; until then with 'error of the ages not known'. Agreement within 5% is called agreement, not convergence."
**E.** "Net A stops at a sixth halving, 150 states, 12 hours of running, or 27 December 07:30 UTC, whichever comes first; the last two are 'not finished', with the last kept E and q. State saved after every solve. It is started once. Repeats start only after net A's word, each on its own machine, and none after a stop by the guard."

*How they are met:* in `along.py`; words 28 of 28 ([log](along_words2.log)). Paths repeated at afb733e1, every line as in the logs of section 3: [S-shaped](along_S_AE.log), [two close zeros](along_two_close_zeros_AE.log) (now with the rider of C), [near miss, killed inside the closer look and resumed](along_killed_resumed_AE.log); [time used up](along_hours_AE.log). No test reaches A or B on a path, only in words. I read "at a sixth halving" the strict way: the failure that would call for the sixth ends the run, so section 2's "at most 6" is now 5. A solve under way when the time is up is dropped. After a restart the run goes on from its last finished solve, and the 12 hours go on counting.

## 6. After the ruled repeats: the memory's last age (asked by Ada; it decides no ruled word)
A steady state found with the memory cut at one last age may solve only the cut problem (`judge/memory_under_the_cap_derivation.md`). So `late=1`, a separate command on a finished run, prints for each settled return: survivors over R at the last age by wave, k_x = 0 apart, against three quarters of that age; the share of the exchange from the last quarter of ages; and the return solved again at 2 and 4 times the last age, with the changes of energy, largest <uv> and shape. [Tried](along_late_test.log) on the first user, where the memory fades and nothing changes; that log lists waves outside their group, put right since (printing only).
