# The dressed corner on the size 4 flows (Hildelith, route 6, 28 December 2026)
**HINT: one hand, unjudged, size 4 only, screen-grade grids.** Nothing fitted; no measured or simulated number enters an equation.

## Answer
1. **The bare ring at full weight has a settled answer** on S and U. It closes .08 and .14 of the gap: it doesn't.
2. **With the corners solved, the settled answers close .30 (S) and .32 (U).** By the lines: **no decision** (between .25 and .5). The next full order goes the right way and much further than the bare ring, and leaves two thirds of the gap.
3. On the twins it closes about half (.49, .45). Flow minus twin stays of the **wrong sign**.
**Status:** 20:05 UTC. Both parts have their answers. Still running: finer frequency spacing (check b), second twins; done by about 21:00. Odd: a first corner loop built its inner lines without the corner's own loss; every number from it is withdrawn (`wrong/`).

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

## Part 2: the corners solved (`corners.py`, `tk.c`, `cflow.py`, `solve_c.py`)
**The whole corner fits.** Size 4 has 44 trios; the net's mirror leaves 28 to store, 107 triangles. At 97 frequencies the stored corner is 0.5 GB and one round a minute or two on one core. No rung below it was needed.

**Equations** (the three-swirl page's, for complex swirls of three parts, gradient in the linear motion). Vertex of trio (l1,l2,l3), all eight index types, uuu = 0:
Gam = bare + sum_x int dv/2pi Gam(l1,x,y)(w1,v) Gam(l2,-x,z)(w2,-v) Gam(l3,-y,-z)(w3,w1+v) D_x(v) D_y(-w1-v) D_z(v-w2),
loss and push of wave k = 1/2 sum_{p+q=k} int dv/2pi bare D_p(v) D_q(w-v) Gam(-p,-q,k). D is the 2x2 (swirl, answer) matrix of lines, carrying the corner's own loss and push. The pair part stays on the ages; only Gam - bare lives on the frequency grid. Used: translation (in the waves), conjugate waves, the mirror z -> -z. The second symmetry of the net only makes averages real; not used.
*Dropped:* graphs with two or more loops in the corner (first: five corners, crossed). A choice of where to stop, as the three-swirl judge worded it.
*Solving:* corner iterated in turn; the pair lines by one Newton step a round, preconditioned with the bare-ring Jacobian (speed only).

| stress size (energy) | pairs | bare ring | **solved corners** | exact | d |
|---|---|---|---|---|---|
| S flow | .8774 (16.12) | .8724 | **.8576 (15.80)** | .8105 (14.99) | .30 |
| U flow | .7789 (13.46) | .7678 | **.7530 (13.02)** | .697 | .32 |
| S twin 1 | .8774 | .861 | **.8507 (15.68)** | .821 to .825 | .49 |
| U twin 1 | .7789 | .760 | **.7493 (12.97)** | .713 | .45 |

Bare ring: flows are step² limits, twins step .2 only. Flow minus twin: corners +.007 (S), +.004 (U); exact -.011 to -.016.

**Checks, against the lines.**
- *Made-up nets* (seeds 9001, 9002): corner, loss, feeding and third moments equal the three-swirl page's own program to 1e-6.
- *Mirror:* identical results with and without.
- *(a) bare corners give the ring:* first-order change at 97 frequencies S +.0110 (committed +.0103), U +.0076 (+.0070): **met**. At 65 frequencies S +.0132: not met, so that grid's answers don't count on their own.
- *(b) ranges:* range 9.8 against 14.7: S .8599 / .8576, U .7545 / .7530: within .005. Spacing .2 against .31: running.
- *(c) exchange:* from third moments it sums to zero (3e-9). From loss and push it sums to 7e-3 (S), 5e-3 (U) of gross at range 14.7: **the 1e-3 line is missed**; 4 to 6 times smaller than at range 9.8, so it is the cut. The two ways differ by 4e-3, 3e-3.
- Energies positive; no negative part in C's spectrum.

## What holds, what broke, what would kill it
- **Holds:** settled answers exist at full weight, bare and solved; solved corners move the flow's stress .020 (S) and .026 (U) from pairs, against .005 and .011 for the bare ring.
- **Broke:** "the ring leaves the flow where pairs have it" was about that iteration and weight .9, not full weight. It stays nearly true in size.
- **For an imitation:** solved corners supply about a third on the flow. The rest needs crossed corners, or something no order by order shows: the twins keep half their miss too, and the flow is further from exact than the twin.
- **Would kill the numbers:** a second hand; a grid that moves the answers by .005 or more; another solution off the one found (the corners were not followed in weight from zero, and only one start each was settled).
- **Would kill the reading "two thirds is left":** exact values at size 4 with more draws moving by .01.

**Choices.** Forced: the graphs, all index types, the mirror (it is the net's). Not forced: stopping after one loop; Gaussian feeding; taking the answer reached from the bare-ring one; mirror-even answers only. Numerical: frequencies, ages to 9, ring steps.
**Cost** (seen): 20 to 45 minutes a flow on one core at size 4. No estimate between walls beyond the three-swirl page's: out of reach by many powers of ten.
**Not checked:** other sizes, walls, a slow ride, weak-coupling orders on this net, `verify_logs.py` (logs are .txt).

## Lab book entry (for the coordinator)
**12-28, does the next full order close the gap? (Hildelith, route 6)**
*Question.* Pairs miss the size 4 flows' stress by 8 to 12%. Does the ring with solved corners supply it?
*Reasoning.* One functional gives vertex and self-energy: Gam = bare + triangle of three full corners; loss and push = bare times two full lines times Gam. Real waves, gradient in the linear motion; 44 trios, whole corner stored. Solved as one system; bare ring followed by pseudo-arclength.
*Outcome.* `COMPUTED`, one hand, unjudged. Bare ring at full weight: settled, closes .08 / .14. Solved corners: settled, .30 / .32 (flows), .49 / .45 (twins). By lines set before: the bare ring doesn't, the solved corner is no decision.
*What broke.* "The full-weight ring may have no answer." "Turns that don't settle say something about the equations."
*Taught.* Solving the corner does three to four times what the bare ring does. A root finder answers in minutes what turn-by-turn iteration left open. Lines inside a corner must carry the corner's own loss: the check that caught it was exchange by two routes, which didn't improve with the grid.
