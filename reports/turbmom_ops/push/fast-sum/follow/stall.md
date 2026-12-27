# Why did net A stall? A diagnosis on its kept states (Fitzwilliam, 2026-12-26, asked by Ada)

## Answer (rewritten 27 December, after the judge's audit: `judge/push_net_A_stall_audit.md`)
**Why net A stalled is not found. A place is named, no cause.** All at Re_tau 150, memory held as net A's rounds hold it, one program.
- At kept states 20 to 23, memory held, a round's guided linear system is almost singular (smallest stretch about 0.001 to 0.007, middle 0.94), and the solve for the stirring takes 31 to 35 steps to 0.1, where 30 were allowed.
- At state 23, holding waves (4, 0) and (4, 4) removes the small and negative values reached, and the solve takes 10 steps. This names a place, not a cause or mechanism.
- States 15 to 23 aren't states of possible averages in 2 to 5 of 126 blocks ([negative.md](negative.md)).

Net A's word stays "not finished". Nothing here says anything on form 1c, for or against.

**Withdrawn, and why**

| Said before | Why it doesn't stand |
|---|---|
| "The system passes through zero" | The negative values come two at a time (0, 2, 4), at states 20 to 23 as a complex pair. A pair changes sign without the system being singular. My line 9 was a wrong criterion. Zeros aren't excluded either |
| "Net A stalled because of it" | Nearness to zero doesn't explain the steps. The control at 23 is nearer zero (0.0031 against 0.0065) and needs 20 steps; state 23's other right side 23; state 15 with the cap off (0.0011) 27. States 16 to 19 solve in 21 to 22. State 23 gets there at step 31, with 30 allowed |
| "What cancels is the loss through the partners" | Test 8 misses its line: the softest direction at 23 gives -0.12, limit 0.1. I had called it the second; the one that passes (-0.06) is the second softest. At 16 to 19 the softest gives 0.89 to 1.07: nothing cancels |
| "It is the waves (4, 0) and (4, 4), with the streak (0, 4)" | Holding them removes the small values at one state. Neither was held alone, and the test has no control of its own. With (0, 4) held the four negative values stay. Test 11's line is also met where the solve is easy |
| "Not the cause: the cap, the ages, impossible motions" | Cap: off, the solve at 23 is inside net A's rule (27 steps, 0.020 left at 30): not cleared. Ages: tests 10 and 12 disagree, one state. Impossible motions: what is left doesn't sit on them, but they lie in the two waves held, so they aren't cleared |

**Limits of the numbers**
- The values are those reached in 20 to 44 inner steps from one right side, of the system *times its guide*. "None at 15" means none reached in 20 steps. How many are negative depends on the guide and says nothing on stability. The smallest stretch is an upper bound.
- State 20: with the one-sided difference 0.41 is left where 0.001 is believed, and no two-sided run was made. So its 0.0008 and its pair's sign are unsure.
- Nine states aren't nine samples: 17, 18, 19, 21, 22 and 23 were accepted as predicted, without a linear solve; 20 to 23 are nearly one state. From 19 to 20 the shape jumps 1.4%.
- 10 of net A's 19 failures came before state 20, at trial states nobody looked at.
- **Order.** The first page was pushed before any run. The added tests came after looks at state 23, so they are follow-ups, not blind. For 3, 3b, 8, 10 and 3c I wrote the lines on this page, started the runs and pushed, in this order, in one command. So the logs name the commit before the one with their lines, and the push doesn't prove the order.
- [joint.md](joint.md) had already found that a round's system isn't the equation's derivative: it was regular at a true turning.

**What stands as tested, at the states named:** the guide's own iteration isn't what makes it slow (31 steps with it solved directly, state 23); nor is the one-sided difference (31 with the two-sided one, state 23), though it is a real fault: 0.09 left where 0.0009 is believed; the inner directions stay square within 1e-11. A form in factors, R = A A^H, reaches the same directions to first order: they have no part on pairs of motions empty in both.

## Withdrawn answer (text of commit e41ac981, NOT UPHELD; kept to be seen, not to be quoted)
In its table two more slips: test 8 as said above; test 10 reads "2.4 to 4.5 times".

> **Answer (00:33 UTC, 27 December)**
> **Net A stalled because the linear system of its rounds passes through zero on the way.** With the memory held, as the rounds hold it, the system is regular at state 15 (energy 0.229) and has two negative values from state 16 on (0.243) and four from state 20 on (0.249). Near each passage it is almost singular, and 30 inner steps don't solve it.
> **It is the waves (4, 0) and (4, 4), together with the streak (0, 4) they live on.** With these two waves held at state 23, the system solves in 10 steps, with no negative value, exactly as easily as at state 15.
> **What cancels** is a wave's own motion and loss against the change of that loss through its partners. The gain and the mean flow add under 2%.
> **Not the cause:** the guide, the cap, the choice of ages, the one-sided difference, rounding, impossible or empty motions.
>
> **Not said by this:** whether form 1c itself has a singular point, a turning or a second branch there. That needs the memory to move with the averages, which no test here did. Nothing follows for a state without stirring. Net A's word stays "not finished".
>
> | Test | Line met? | Numbers |
> |---|---|---|
> | 1. Is it there? | yes, at 23 and 20 | left at step 30: 0.14 and 0.40 (at 19: 0.002, no). Control, state 15: 10 steps |
> | 2. Left in few blocks; on empty or impossible motions | no; no | four blocks 0.46 of it; at most 0.09 on pairs with an impossible motion at step 30 |
> | 3. Four blocks with most left held | yes | 9 steps; control 20 |
> | 3b. Wave (0, 4) held | no | 31 steps |
> | **3c. Waves (4, 0), (4, 4) held** | **yes** | **10 steps, no negative value** |
> | 4b. Guide solved directly | no | 31 steps at 23, 34 at 20 |
> | 4c. A block's own equation nearly singular | no | the same at 15 and 23 (2.6e-7, longest streak); no block grows |
> | 5. Cap off | no | 27 steps, three negative values |
> | 6. Two-sided difference; directions square | no; no | 31 steps; within 1e-11 |
> | 7. Would a form in factors see these directions? | "would see it" | pairs empty in both: 0.00 of the softest directions and of what is left, all states |
> | 8. What cancels | loss through the partners | at 23: own +1.00, that loss -1.06 and -1.12, gain -0.002, mean flow 0.001. (Whole -0.06 and -0.12: the second is just outside the line's 0.1) |
> | 9. Along the path | yes; yes | table below |
> | 10. One direction with other ages | "the ages' doing" | how near zero it comes moves by 2.4 to 5 times; it stays under 3.5% |
> | 11. A loop between waves | yes | relative to own energy, at 23: (4, 0) and (4, 4) change 16 to 22 times as much as (0, 4), (4, 8) 8 to 12 times |
> | **12. Whole system with other ages** | **not the ages' doing** | half step: 32 steps, four negative; twice the last age: 31 steps, four negative |
>
> | State | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
> |---|---|---|---|---|---|---|---|---|---|
> | Energy | 0.2289 | 0.2434 | 0.2462 | 0.2484 | 0.2488 | 0.2492 | 0.2492 | 0.2492 | 0.2492 |
> | Negative values | 0 | 2 | 2 | 2 | 2 | 4 | 4 | 4 | 4 |
> | Smallest stretch | 0.040 | 0.016 | 0.025 | 0.026 | 0.026 | 0.0008 | 0.006 | 0.007 | 0.007 |
> | Steps to 0.1 left | 10 | 22 | 21 | 22 | 22 | 34 | 31 | 31 | 31 |
>
> **What Ada asked, point by point**
> - *Which waves and motions:* (4, 0) and (4, 4), then (4, 8), tied to (0, 4); on carried motions.
> - *Near-empty or impossible averages:* not what the solve can't reduce. States 20 to 23 are far milder in them than 18 and 19 and stall harder. But they sit in the same two waves. A forced answer changes sign where its system passes zero, so they may be a **result** of the passage. That is a guess; it doesn't explain why they are there at 15 already.
> - *Cap switching:* the memory is held in a round, so it can't enter; and with the cap off the system is hard too.
> - *Basis:* the inner directions stay square; the states were read on the machine that made them.
> - *Square-root form:* it would see the same directions. It would therefore also meet the same near-singular system; writing R = A A^H alone is no cure.
>
> **A second fault, real but not the cause:** the one-sided difference. At state 23 the solver believes 0.0009 is left and 0.09 is; at state 20, 0.001 against 0.41. With the two-sided one both agree. Kept states aren't touched: their final lines don't use it.
>
> **Corrections of mine.** After the first looks I called the guess (4, 0), (4, 4) wrong, as the softest direction sits in (0, 4). That was by absolute size, which hides weak waves. And in inner_look.md I wrote "cause not found" from state 15, the last state before the passage.
> **For a later search (its own plan and ruling, nothing tried here):** the question to put first is whether the *full* equation, memory moving, is singular near energy 0.23 to 0.25. If so, a branch may start there, with swirls of wave 4 along the flow living on the streak. If not, a solve with the memory's own change in it should pass. Solving for stirring and averages together lifts one zero, not two at a time.
> **Not checked:** a second program; another net of waves or heights; the exact place of the passages; test 3c at other states than 23. Programs: [stall.py](stall.py); every log: `stall_logs/`, named state number less one, case.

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

## Added after the first four looks (state 23 with both right sides and with the direct guide; state 15), before the runs named here
**Seen:** test 1 meets its line at state 23 (0.14 left at step 30; net A 0.13 to 0.15). Test 2 does not: what is left is spread (four blocks 0.46). The *softest directions* do sit in one wave, the longest streak (0, 4), on carried motions. My guess, waves (4, 0) and (4, 4), is wrong. Test 4b does not meet its line: 31 steps with the guide solved directly. As that guide gives the same picture four times faster, all further looks use it.

| Test | Line |
|---|---|
| **3, as written** | held: the four blocks with most left at step 30, (0, 4) both halves, (4, 4) 0, (6, 4) 0; control: (6, 4) 1, (2, 4) 1, (6, 0) 0, (4, 4) 1 |
| **3b. Only wave (0, 4) held**, both halves | cause there: 15 steps or fewer |
| **8. Which part cancels there?** For the softest direction d: d's own motion and loss count as 1; change of the gain, change of the loss by the partners, mean flow, each brought back through the direct guide and projected on d. Their sum is how stiff the direction is | a part makes it soft if the sum without it is over 0.5 away from zero, while the whole is under 0.1. More than one can |
| **9. Along the path** (all nine states, 15 to 23): smallest stretch, values nearest zero with their sign | it softens along the path if states 20 to 23 all have at most a third of state 15's smallest stretch. It passes zero if the number of negative values changes between states |
| **10. Is it the ages' doing?** State 23's softest direction tried with half the age step and twice the last age, cap on and off | the ages' doing if its stiffness changes by over a factor 2 |

## Added after tests 3, 3b, 8, 10 at state 23, before the runs named here
**Seen:** the four blocks held: 9 steps; control 20; wave (0, 4) alone held: 31, so it alone isn't the seat. The softest direction "sits in (0, 4)" only by absolute size, which hides weak waves: that wave has nearly all the energy. What cancels is a wave's own motion and loss against the change of the loss through its partners.

| Test | Line |
|---|---|
| **3c. My first guess held**: waves (4, 0) and (4, 4), all halves | cause there: 15 steps or fewer |
| **11. The softest directions by relative size**: change in a block over the block's own energy | a loop between waves if at least two different waves outside (0, 4) have a relative change as large as (0, 4)'s own |

## Added after tests 3c, 5, 6, 9 and 11, before its runs
**Seen:** waves (4, 0) and (4, 4) held: 10 steps and no negative value, as at state 15. Negative values: none at state 15, two at 18 and 19, four from 20 on.

| Test | Line |
|---|---|
| **12. Is the passage through zero the ages' doing?** State 23's whole system with half the age step, and with twice the last age | not the ages' doing if both have at least one negative value and need over 15 steps; the ages' doing if either has none |
