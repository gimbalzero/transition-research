# Following with one joint solve: draft for a search of its own (Fitzwilliam, 2026-12-26)
**Draft. Nothing of this runs at Re_tau 150 before a ruling; net A is untouched, and its word is whatever its frozen rules give.** The cause of net A's failed solves isn't found ([inner_look.md](inner_look.md)), so this is no repair of it.

## What is new in a round
| | Old (`along.py`) | New (`Follow(joint=True, fine=...)`) |
|---|---|---|
| Unknowns | two solves, one for the rest of the balance, one for the stirring; then the stirring's change from the length | averages and stirring in one solve, the length as one more line of the system |
| Where that matters | both break down where the system without that line is singular, as at a turning of the stirring | the joint system is regular there |
| Derivative of the gain | one-sided, step 1e-3 of the averages | two-sided, exact for a quadratic; or one-sided with step 1e-6, at no extra cost |

Both ways take the same step wherever both solve exactly. **So I expect no cure for rounds that jump or run out;** only linear solves can gain.

## Lines, written before the first run (small flow of plan.md, Re_tau 20, S-shaped case; answers known beforehand)
| Test | Works if |
|---|---|
| **T1.** The whole path from laminar flow, same first states, steps and tolerances as the old way | both states without stirring within 1e-4 of the known energies 1.0717 and 1.9779; q within 1e-3 of its largest value from the known curve; no more evaluations in all than the old way; partner sums told |
| **T2.** A case where the old way failed: from the state at energy 0.572, step 0.25 ("rounds used up") | settles in at most 25 evaluations. My guess: it doesn't |
| **T3.** One linear system at the largest stirring (energy 0.658), where the old system is singular | at most half the partner sums of the old way to 0.01, and what the answer really leaves is at most twice what the solver believes |

"Works" needs T1 and T3. T2 is told either way. The step 1e-6 replaces the two-sided difference if in T3 it leaves the same within a factor 2.

## Results (one core; logs [T3](joint_turn.log), [T2](joint_step.log))
- **T3 misses its line:** 4 partner sums against 6 for the old way, not half. Step 1e-6 leaves the same as the two-sided difference, at half its price, so it replaces it.
- **My reason for the joint solve was wrong here.** I expected the old system to be singular where the stirring turns. But a round holds the memory fixed, so its system isn't the true derivative of the equation, and it was regular at that turning.
- **T2 fails both ways,** as guessed: old after 25 evaluations, new after 13 (numbers out of bounds).
- **T1 holds** ([path](joint_path.log), [against the known curve](joint_known.log)), with step 1e-6:

| | Old | New |
|---|---|---|
| States without stirring, known 1.0717 and 1.9779 | 1.0717, 1.9780 | 1.0717, 1.9780 (off 1.1e-5, 2.5e-5) |
| Stirring off the known curve, over its largest | 3.0e-4 | 2.7e-4 |
| Evaluations, 43 solves | 168 | 157 |
| Partner sums | 1207 | 657 |
| Failed solves | 5 | 5 |

**Word: not "works" by my lines, since T3 missed.** What it is: the same answers for 46% fewer partner sums, and a better derivative for nothing. What it isn't: a cure. As many solves fail as before, all by rounds that jump or run out.
**Where I would look next** (a guess, not tried): a round computes the memory, holds it and solves the rest. How the memory answers to the change of the averages is left out, and that is what a joint solve can't bring in.
**Not checked:** a flow with long memory, as near laminar flow at Re_tau 150; a failed linear solve, of which the small flow has none; a second program.
