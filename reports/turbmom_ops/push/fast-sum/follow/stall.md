# Why did net A stall? A diagnosis on its kept states (Fitzwilliam, 2026-12-26, asked by Ada)
**What this may do:** read copies of net A's kept states from energy 0.23 on. No state is solved, continued or changed; no other solver setting is tried to get further. It ends at 03:00 UTC, whatever is found. It changes nothing in net A's word: "not finished", no answer on form 1c.

## Written before anything was computed (all of this page up to "Results" was pushed at 22:38 UTC, commit 4d3065e2, before the runs)
**Known already:** state 15's system is solved without trouble ([inner_look.md](inner_look.md)), to 0.1 in 10 steps. From state 21 on net A failed in the first round, from a start within 1e-3 of the last kept state. So the failing system should be there at a kept state. Averages below zero by block were seen too ([negative.md](negative.md)): waves (4, 0) and (4, 4). **My guess, therefore not blind:** the trouble sits there.

System, guide, right sides (stirring; rest of the balance) as in `Follow.round`; up to 60 inner steps, net A allowed 30 and 0.1 left. Program [stall.py](stall.py).

| Test | Line |
|---|---|
| **1. Is it there?** States 23, 20, 19; state 15 as control of the program | there: over 0.1 left at step 30 for either right side. Control: state 15 in 9 to 11 steps to 0.1. If 23 isn't stuck, the cause isn't at the kept states, and this ends with "not found" |
| **2. What isn't reduced?** What is left at step 30, by wave and half, and by R's own motions there: carried (over 1e-6 of the block's largest, so with memory), empty (the others), impossible (below zero) | "sits in few blocks": four of the 126 hold 80% or more of its square. "Empty or impossible motions": 80% or more of it on pairs with at least one such motion |
| **3. Is it those blocks?** The same system with the four blocks of test 2 held (no change there, their equations left out). Control: four other blocks, next in what is left at the start | cause there: held, it reaches 0.1 in 15 steps or fewer, and the control doesn't |
| **4. The guide** | it fails if in any block its own equation is left above 1e-2 (asked: 1e-3), or if a wave's own motion with its loss grows or is within 1e-3 of the block's middle value of not decaying |
| **5. The cap** | the memory is held, so switching can't enter the system. Cap off in the memory, same state: it's the cap if the system then reaches 0.1 in 15 steps or fewer |
| **6. The program's arithmetic** ("basis") | one-sided difference: the two-sided one halves the steps. Directions no longer square to each other: worst product over 1e-6. What the solver believes is left, against what is |
| **7. Would a form in factors, R = A A^H, see the same directions?** First order: a change of A reaches every pair of motions but those where both are empty. For the softest direction and for what is left | "would not see it": 90% or more on pairs empty in both. "Would see it": half or less. Between: open. This says what such a form can reach, not that it would converge |

If none of 3 to 6 meets its line, the cause is "not found"; test 2 is then a place, not a cause.
*Limits:* one program, one net of waves, heights and ages; right sides two; test 3 changes the system, so it names a place, not yet a mechanism.

## Changed after a two-step trial of the program at state 15, before anything ran at states 19 to 23
The trial showed: at state 15, where the solve works, the guide already leaves 0.79 of its own equation in some block, and in 7 blocks a wave's own motion with its loss grows. **So line 4 is met where nothing fails, and can't name a cause.** It is kept as a finding and replaced as a test by:

| Test | Line |
|---|---|
| **4b. The guide, solved exactly.** Each block's own equation (motion and loss, 841 unknowns) by direct solution instead of the inner iteration; same system, same state | the guide's iteration is the cause if the system then reaches 0.1 in 15 steps or fewer |
| **4c. Is a block's own equation itself nearly singular?** Its smallest stretch over its middle one, all 126 blocks, states 15 and 23 | nearly singular: under 1e-5, and at least ten times smaller at 23 than at 15 |

4b is a diagnosis: it makes no state, and nothing it finds is used to carry net A on.
**Seen in the program's second trial (state 15, three steps):** with its own equation solved directly no block grows at all. The "growth" above was a sign of the guide's inner shortcut only, not of the wave. The two guides agree on the first steps.
