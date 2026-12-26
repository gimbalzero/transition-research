# Why does the inner linear solve fail near state 15 of net A? (Fitzwilliam, 2026-12-26)
**Seen before net A's word. Changes no line, touches no run.** Allowed by Ada: a copy, one process, state 15 only, no state solved or continued, row guard as it is. A better guide found here isn't put into net A.

## Written before anything was computed
The system: linear(d) = -b for the change d of the averages, memory held. It holds a wave's own motion and loss, the change of the gain F and of the loss S with d, and the mean flow's answer to d. The guide solves a wave's own motion with the loss held. Right sides: the stirring Q1, and what is left of the balance. 45 inner steps each.

| Suspect | What would point to it |
|---|---|
| **A. Nearly singular system** | one or a few values of the guided system under 1e-2 of the middle ones, apart from the rest; the residual stands still, then falls once they are found. Then the softest direction is tried again with half the age step, and with twice the last age: if it stays soft within a factor 2 it isn't made by the ages. Whether the net makes it can't be told here |
| **B. Poor guide** | values spread without a gap; the residual falls slowly and steadily; leaving one part out of the system (mean flow, or gain, or loss change) makes it quick, and names the part the guide misses |
| **C. The map isn't linear** | F is quadratic, but the program takes a one-sided difference (step 1e-3 of the averages' size). In waves holding 1e-4 of the energy that step isn't small. Sign: linear(a + b) differs from linear(a) + linear(b) by over 1%, and the solve gets quick with the two-sided difference, which is exact for a quadratic |
| **D. The cap** | the memory is held, so its kinks can't enter directly. Sign: with the cap off in the memory, the same system is solved in half the steps or fewer |

More than one can hold. If none of these signs shows, the answer is "not found".
*Limit:* the failed solve was at the state after 15, at its first or second round. If state 15's system is solved without trouble, that too is said.

## Found so far (12:55 UTC; logs `inner_look_*.log`)
- **State 15's own system is solved without trouble:** to 0.1 in 10 steps (stirring) and 6 (rest of the balance), to 0.01 in 15 and 11. Net A allows 30. So the failing system isn't this one, but one met on the way to the next state.
- **A: not by my line.** Smallest stretch of the guided system 0.04 against a middle of 0.9, about 1/20, with no gap. It is the longest streak, (0, 4), and stays soft with half the age step (0.35e-3 against 0.13e-3, a factor 2.8, so not within 2) and with twice the last age (1.6).
- **C: real, but small here.** The solver believes 0.0008 is left; the answer really leaves 0.023. With the two-sided difference both are 0.0008. The number of steps is the same, so this isn't what makes a solve fail at this state.
- **D: the opposite of the sign.** With the cap off in the memory the same system is much harder: 27 steps to 0.1 against 10. It is nearly singular by A's line: smallest stretch 0.0011 against a middle of 0.94, apart from the next (0.045); the residual stands near 0.3 and then falls. Softest direction: the longest streak, (0, 4). There the one-sided difference (C) does real harm: 0.25 is left where the solver believes 0.0007 ([log](inner_look_c.log)). Whether the ages make this direction soft is being tried ([program](inner_soft.py)).
- Left out: the cases without mean flow, gain or loss change. They were to name what a poor guide misses, and the guide isn't poor here.
