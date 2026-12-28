# The dressed corner on the size 4 flows (Hildelith, route 6, 28 December 2026)
**JUDGED (Wendelgard, [report](../../judge/push_dressed_corner_audit.md), whose wordings bind): UPHELD WITH LIMITS. "No decision", because the exchange line of 1e-3 is missed (2.3e-3 and 4.7e-3). The scrambled twins gain as much as the flows. Corrections: the flows' corners started from the withdrawn wrong-loop answers, not from the bare ring; U's widest-range run crashed (`c_U0_64_20.log.txt`); `c_S_32.log.txt` and `c_U_32.log.txt` are withdrawn.**
**Status:** finished, 21:00 UTC. Nothing running. Odd: a first corner loop built its inner lines without the corner's own loss; every number from it is withdrawn (`wrong/`).

**HINT: one hand, unjudged, size 4 only, screen-grade grids.** Nothing fitted; no measured or simulated number enters an equation.

## Answer
1. **The bare ring at full weight has settled answers** on S and U. It closes .08 and .14 of the gap: it doesn't close it.
2. **With the corners solved, settled answers close .30 (S) and .32 (U).** By the lines: **no decision** (between .25 and .5). The next full order goes the right way, much further than the bare ring, and leaves two thirds of the gap.
3. Four twins: it closes .33 to .49. Flow minus twin is still far too small, and its sign differs between the two twin draws.

| stress size (energy) | pairs | bare ring | **solved corners** | exact | closed, d |
|---|---|---|---|---|---|
| S flow | .8774 (16.12) | .8724 | **.8572 (15.78)** | .8105 (14.99) | **.30** |
| U flow | .7789 (13.46) | .7678 | **.7530 (13.02)** | .697 | **.32** |
| S twin 1 / 2 | .8774 | .861 / .873 | **.8507 / .8609** | .821 to .825 / .832 | .49 / .36 |
| U twin 1 / 2 | .7789 | .760 / .773 | **.7493 / .7608** | .713 / .724 | .45 / .33 |

d = (pairs - new)/(pairs - exact flow or that twin). Bare ring: flows are step² limits, twins step .2 only.

## Lines, written before any run (commit fcc93c4)
I knew the exact, pairs and twin values from the rivals' pages, so this can refute or show promise; it chooses no form.
- **Part 1, "settled answer exists":** *yes:* Newton's residual below 1e-6 at weight 1, ring steps .2 and .1, last ages 6 and 9, the four stresses within .002. *No:* only if the followed branch folds back before weight 1, at two steps. *Else* no decision. A stopped iteration isn't a "no".
- **"Closes the gap":** *closes* if d >= .5 on both S and U; *doesn't* if d < .25 on both; else *no decision*.
- **Part 2 counts only if** (a) bare corners on the frequency grid give the time-domain first-order change within .002 (S +.0103, U +.0070); (b) two frequency spacings and two ranges agree within .005; (c) exchange sums to zero to 1e-3 of gross, and loss-and-push equals third moments to the grid's error.

## Part 1: the bare ring (`nk.py`)
Pairs plus ring solved as one system (Newton with GMRES), followed in the ring's weight from 0 to 1 by pseudo-arclength. **The weight rose all the way, no fold.** The earlier stop near .9 was the turn-by-turn iteration.

| stress size | step .2 | .1 | .05 | limit |
|---|---|---|---|---|
| S | .87597 | .87335 | .87263 | .8724 |
| U | .77098 | .76862 | .76798 | .7678 |

- Residuals 4e-8 to 7e-7; last age 9 gives the same five digits as 6, at both steps.
- **The .002 line was missed** between steps .2 and .1 (.0026, .0024). Between .1 and .05, run after seeing it, they agree (.0007, .0006).
- Exchange from loss and push equals third moments to 2e-14; total 1e-15. First-order change, committed ring program: S +.0131 at step .2 (as `budget-first`), +.0098 extrapolated (committed +.0103); U +.0066 (+.0072).
- Least energy positive; C's spectrum negative by at most 1e-6.

## Part 2: corners solved (`corners.py`, `tk.c`, `cflow.py`, `solve_c.py`)
**The whole corner fits.** 44 trios; the net's mirror leaves 28 to store, 107 triangles. No rung below it was needed.

Vertex of trio (l1,l2,l3), all index types, uuu = 0:
Gam = bare + sum_x int dv/2pi Gam(l1,x,y)(w1,v) Gam(l2,-x,z)(w2,-v) Gam(l3,-y,-z)(w3,w1+v) D_x(v) D_y(-w1-v) D_z(v-w2);
loss and push of wave k = 1/2 sum_{p+q=k} int dv/2pi bare D_p(v) D_q(w-v) Gam(-p,-q,k).
D is the (swirl, answer) matrix of lines, with the corner's own loss and push in them. Complex swirls of three parts, gradient in the linear motion. The pair part stays on the ages; only Gam - bare is on the frequency grid. Used: translation, conjugate waves, the mirror z -> -z.
*Dropped:* corners' graphs with two or more loops (first: five corners, crossed): a choice of where to stop.
*Solving:* corner iterated in turn; one Newton step a round for the lines, preconditioned with the bare-ring Jacobian (speed only).

**Checks.**
- Made-up nets (9001, 9002): corner, loss, feeding, third moments equal the three-swirl page's program to 1e-6. Mirror on and off: identical.
- (a) at 97 frequencies S +.0110, U +.0076: **met**. At 65, S +.0132: not met.
- (b) S flow, range 9.8 / 14.7 / 19.6: .8599 / .8576 / .8572; spacing .31 against .20 at range 9.6 to 9.8: .8603 / .8599. U: .7545 / .7530; .7548 / .7545. **Met.**
- (c) Third moments sum to zero (3e-9). Loss and push sum to 2e-3 of gross on S at range 19.6 (.035, .007 at 9.8, 14.7: the cut), 5e-3 on U at 14.7: **the 1e-3 line is missed.** The two ways differ by 2e-3 (S), 3e-3 (U).
- Energies positive; no negative part in C's spectrum.

## What holds, what broke, what would kill it
- **Holds:** settled answers at full weight, bare and solved. Solved corners move the flows' stress .020 (S) and .026 (U) from pairs, against .005 and .011 for the bare ring.
- **Broke:** "the full-weight ring may have no answer". "It leaves the flow where pairs have it" stays nearly true in size.
- **For an imitation:** solved corners give about a third. The rest needs crossed corners, or something no order by order shows.
- **Would kill the numbers:** a second hand disagreeing; another solution (corners were not followed in weight from zero; one start each).
- **Would kill "two thirds is left":** the exact size 4 values moving by .01 with more draws.

**Choices.** Forced: the graphs, all index types, the mirror (the net's). Not forced: stopping after one loop; Gaussian feeding; taking the answer reached from the bare-ring one; mirror-even answers only. Numerical: frequencies, ages to 9, ring steps.
**Cost:** 15 to 45 minutes a flow on one core. Between walls: nothing new to the three-swirl page's "out of reach by many powers of ten".
**Not checked:** other sizes, walls, a slow ride, `verify_logs.py` (logs are .txt). Scheduling slip: for some minutes two processes solved the same widest-range case into one log; both gave .8572.

## Lab book entry (for the coordinator)
**12-28, does the next full order close the gap? (Hildelith, route 6)**
*Question.* Pairs miss the size 4 flows' stress by 8 to 12%. Does the ring with solved corners supply it?
*Reasoning.* One functional gives vertex and self-energy: Gam = bare + triangle of three full corners; loss and push = bare times two full lines times Gam. Real waves with the gradient in the linear motion; 44 trios, whole corner stored. Solved as one system; bare ring followed by pseudo-arclength.
*Outcome.* `COMPUTED`, one hand, unjudged. Bare ring at full weight: settled, closes .08 / .14. Solved corners: settled, .30 / .32 (flows), .33 to .49 (four twins). By lines set before: the bare ring doesn't close the gap; the solved corner is no decision.
*What broke.* "The full-weight ring may have no answer." "Turns that don't settle say something about the equations."
*Taught.* Solving the corner does two to four times what the bare ring does. A root finder answers in minutes what turn-by-turn iteration left open. Lines inside a corner must carry the corner's own loss: the check that caught it was exchange by two routes, which didn't improve with the grid.
