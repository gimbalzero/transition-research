# Which sizes give the roll its push, and which of them do pairs lose? (Vivienne, 1 January 2027)
**Written and pushed before the split is computed in either flow.** Agreed with Ada: once, and the last question grown from a fault; afterwards one physical claim of our own about what the largest swirls do together, or the line is dropped. Known: push K(.5) on the roll (0,0,1) per unit streak, box 3:2:1, net 20: true -.106, pairs -.060, r = .56 ([nudge](../buckling-sheets/nudge/page.md), being judged).

## The split, exact in both flows
The force on the roll is a sum over pairs of waves p + q = (0,0,1). Put each pair in a class by its **larger** leg at the moment of pushing: k^2 up to 2, 5, 10, 20.
- *True flow:* nudge streak or roll, follow the force of each class: F_h. Since answers are linear, K_h = (F~_h G~^-1)_vu at p = .5, lags to 8, and the K_h add up to K.
- *Pairs:* their kernel is a sum over the same pairs; same classes.

Called **large**: both legs up to 5 (classes 1 and 2). r_L and r_S: pairs/true for the large and for the rest.
| | word |
|---|---|
| r_L at .50 or less and r_S at .75 or more | **"the loss sits in the largest swirls"** |
| r_L and r_S within .15 of each other | "the loss is spread over all sizes" |
| r_S at .50 or less and r_L at .75 or more | "the loss sits in the smaller swirls" |
| else | the numbers |

Two errors counted. If a class is below a tenth of the true push, its ratio isn't read. Beside it, no word: K_h per energy of the class. **I stake the first;** reason: the missing feeding sat seven tenths in k^2 up to 5 ([too-round](../too-round/page.md)). No derivation.
**Checks:** classes add up to K within 3% in both; true K within 2 errors of -.106; pairs' settings as in the nudge.

## If it sits in the largest: the box, or the fluid?
Pairs with both legs up to 5 in this box, by count: 180 of 1848 (each counted with its mirror image). Pairs (the closure) are exact when every swirl has endless weak partners.
**By hand, how the error goes with the number of partners n** (energy per size fixed, so each partner's energy goes as 1/n):
- *A trio meeting itself again:* one sum over partners, each term with one more factor of a partner's energy: **falls as 1/n.**
- *Loops through four trios (T1008):* every extra factor of a partner's energy comes with one more free sum over waves: **stays as it is.** T1010 found just that: nonzero in an endless crowd, .03 to 1.7 of pairs' own next term, either sign.

So (a) the box means self-meeting trios, and (b) the fluid means loops.
**Which bigger box?** Twice as *wide* changes two things at once: a longer wave (0,0,1/2) takes over the flow (Ada's wide box: 91% of the energy). Twice as long and twice as *high*, width kept (6:4:1, inside the published range: length at least twice the width, height at least the width, length at most twice the height), keeps the roll the longest wave across the span and gives **four times as many** pairs in every class (736 of 7492 for the large). That is the box to take.

| Box 6:4:1, same shear, viscosity, net | 1 - r now .44 | r predicted |
|---|---|---|
| (a) the box: falls as 1/n, n four times as large | .11 | **.89** |
| (b) the fluid: loops | unchanged | **.56** |

*First order only;* at this strength the series isn't small (T0765), so (a) is a direction rather than a number. Lines for such a run: r .78 or more: "the box"; .67 or less: "the fluid"; else both, by the number. It would also need r_L by itself, since (a) and (b) could differ by size. Cost: about 16 times now, some hours for each of the two flows; a judged plan. **Not asked for now.**

## Run now
True: Ada's nudge program (`ada-day/kicks/mk.py.txt`) with the force followed by class; nudge 1e-5, 64 draws, seed 91, t = 30 to 75, each followed for 8. Pairs: step .15, past 8.1, to 45.
**Can't say:** net 40; why; walls. **Free choices:** the larger leg as label (the smaller one would do as well); the border at 5; .50, .75, .15; p = .5.
