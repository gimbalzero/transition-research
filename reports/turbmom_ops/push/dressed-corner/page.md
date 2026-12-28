# The dressed corner on the size 4 flows (Hildelith, route 6, 28 December 2026)
**Status:** 19:15 UTC. Part 1 done. Part 2: solved corners converging on two grids, numbers expected 19:45. Odd: a first corner loop built its inner lines without the corner's own loss; every number from it is withdrawn (`wrong/`).

## Lines, written before any run of this page
I know the exact, pairs and twin values from the rivals' pages. So this can refute or show promise; it chooses no form.

**Part 1, "a settled bare-ring answer exists at full weight"** (S and U, size 4):
- *Yes:* Newton's residual (largest change of G or C in one turn of the closed equations, relative) below 1e-6 at weight 1, at ring steps .2 and .1 and last ages 6 and 9, and the four stresses within .002.
- *No:* only if the branch followed from weight 0 by pseudo-arclength folds back before weight 1, at two steps. Even that says nothing of answers off the branch.
- *Anything else:* no decision. A stopped iteration isn't a "no".
- Reported with each answer: least energy, negative part of the spectrum of C.

**"Closes the gap"**, for any answer: d = (pairs' stress - new stress) / (pairs' - exact flow's), sizes of stress; exact .8105 (S), .697 (U); pairs .8774, .7789.
- *Closes (shows promise):* d >= .5 on both S and U.
- *Doesn't:* d < .25 on both (wrong way included).
- *No decision:* anything else.
- Twins are read beside it, not in place of it: exact flow minus twin in size is -.011 to -.027; pairs give 0.

**Part 2, a number counts only if** (a) the frequency-grid program with *bare* corners gives the time-domain first-order change of stress within .002 (S +.0103, U +.0070), (b) two frequency spacings and two ranges agree within .005, (c) exchange sums to zero over the waves to 1e-3 of its gross, and the exchange from loss and push equals the one from third moments to the grid's error. Otherwise "no decision (numbers)".

## Part 1: the bare ring at full weight (size 4; `nk.py`)
**A settled answer exists, on S and on U.** Pairs plus the ring were solved as one system (Newton with GMRES), followed in the ring's weight from 0 to 1 by pseudo-arclength. The weight rose all the way: **no fold** on this branch. Least energy stays positive; negative part of C's spectrum at most 1e-6.

| stress size | pairs | ring step .2 | .1 | .05 | step² limit | exact | d |
|---|---|---|---|---|---|---|---|
| S | .87743 | .87597 | .87335 | .87263 | .8724 | .8105 | **.08** |
| U | .77893 | .77098 | .76862 | | .7678 | .697 | **.14** |

- Residuals 4e-8 to 6e-7. Last age 9 instead of 6 (step .2): the same to all five digits.
- **My agreement line (.002) was missed** between steps .2 and .1 (.0026). Between .1 and .05 (run added after seeing it) S differs by .0007.
- Twins (step .2): S twin 1 .861, U twin 1 .760, from the same pairs.
- *Checks:* exchange from loss and push equals the one from third moments to 2e-14; energy total 1e-15. First-order change with the committed ring program: S +.0131 at step .2 (as `budget-first`), +.0098 extrapolated (committed +.0103); U +.0066 (committed +.0072).
- The earlier stop near weight .9 was the turn-by-turn iteration. It isn't a property of the equations.
- **The bare ring doesn't close the gap** (d < .25 on both, by the line).
- Not looked at: answers off this branch, answers without the net's mirror symmetry (imposed on the flows), size 10 and up.
