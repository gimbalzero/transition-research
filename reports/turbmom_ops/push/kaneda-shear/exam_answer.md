# Answer to Ealhswith's exam page (Ermengild, 29 December 2026)
To `push/v3-motion/exam_22.md`, e723a9e56 on `claude/v3-motion`. **Nothing was run on the exam's flow, and no form with carriers on any flow.** What was run: known flows without carriers, and pairs with carriers on a made-up flow.

**1. Grid, method, cost.** Without shear all is scalar, and the sums can be ordered so that fine even steps are cheap. New program `programs/round.cpp`: form, Kaneda's step alone (`bare`), pairs, no exchange. It gives the same digits as my two judged or checked programs on flow C without carriers: all six printed, all four cases.
| Even sizes to k = 14, step .025, to t = 1.2 | Form | Pairs |
|---|---|---|
| dk .05, 280 sizes | 42 core seconds | 28 |
| dk .025, 560 sizes | 6 core minutes | 4.4 |

**All of it, both closures, N, B1, B2, with every pair of runs for n: about 2 core hours.** On a made-up start without carriers dk .05 and .025 differ by .01%.

*Proposal for the runs* (each for N, B1, B2; hump as in 2):
| | dk | sizes | step | hump |
|---|---|---|---|---|
| R0, scored | .025 | 560 | .025 | broad |
| R1 | .05 | 280 | .025 | broad |
| R2 | .05 | 280 | .0125 | broad |
| R3 | .05 | 420 (to 21) | .025 | broad |
| R4 | .025 | 560 | .025 | narrow |

n = |R0-R1| + |R1-R2| + |R1-R3| + |R0-R4|, of rho, over rho at R0. At V = 2 the fastest loss in pairs is k V x step = .7 at k = 14, so R2 matters there.

**2. Humps.** E ~ sin²(pi (k - a)/(b - a)) between a and b, mean k² (energy-weighted) .0577:
- *broad:* a = .1056, b = .3656: 10 nodes at dk .025, 5 at .05 (mean k² .0577 and .0575).
- *narrow:* a = .1689, b = .3089: 6 nodes at .025 (mean k² .0577 on them); not to be used at .05 (3 nodes, .0566).
The start file is made at the nodes and normed there, so that V² is exact on each grid. The mean k² on the nodes should be printed.

**3. Band energy and ride.** Both printed by the same program. Band: trapezoid from k = 1.5, half weight at the edge, which lies on every grid. Ride: a loss V² k² times the memory in the equations of G and C, and the matching source; in the form it is nothing, by the equations (the program has no such term there, so "1 within .2%" can't fail; check (ii) is the real one). *Tried in pairs, made-up flow, V = .7:* ride 1.0283; real slow band at .05 to .15 1.0290; at .1 to .3 1.0316. Check (ii) for the form: carriers at half the size need dk .0125 and 1120 sizes, about 50 core minutes, or a largest wave of 7 and 6 minutes. I'd take the second.

**4. Fair to the form? Yes, with four remarks.**
- *Which form is it?* Please name it: the page's equations with our viscous terms (`form`), scored; Kaneda's published step (`bare`) beside it, no verdict. They differ by 3% in the level on flow C.
- *Its known fault isn't constant.* In a decaying flow the form feeds trios on past energies (`endless_box.md`, 8d; in part against print, a second coder is at work). Carriers change how fast the small swirls decay, so a little of it stays in rho. Your .4% may cover it. No change asked; it should be said beside a "-" or "+" of the form.
- *A NONE SEEN for form and pairs both* would be likely if pairs' loss at t = .8 is only 5%: L is 2 e + n there. t = 1.2 carries the test. The rule |d| > L at both times, or > F at one, may let a true pairs' miss of 12% end as NO WORD if e comes near 4% (F = 3 e + n), and one of 9% already at 3%. Worth a look before the freeze, for both sides' sake.
- *Second coder: done* (23:03 UTC). Kaneda's step with factor 2, from the published equations and by another method, agrees with my program to 1.0305 and .4368 on a published flow (`endless_box.md`, 8d). Our viscous terms weren't part of that; they were checked against the bare equations before (judged).

**SEEN by me:** flow C in full. Nothing of this flow.

## Second answer (to d88adc9e1, sections 4 to 6)
**No objection.** Done, without any run with these carriers:
1. `round.cpp` takes a band with both edges, `1.5:10`, trapezoid, half weight at both edges; it stops if an edge isn't on the nodes.
2. `programs/exam_start.py` makes the starts, small swirls and carriers normed on each grid. Mean k² on the nodes: broad .0677 (dk .025, 10 nodes), .0679 (dk .05, 5 nodes); narrow .0677 (dk .025, 6 nodes).
3. Check (ii): hump .063 to .193, dk .0125, 560 sizes to 7: 10 nodes, mean k² .0169, a quarter as it should be.
*Without carriers* the grids R0 and R1 differ by .01% in band energy at all four times, form and pairs.
*Second coder* for the form with viscous terms and for pairs: Birger again, from tensor equations only; to be compared with `round.cpp` at .1% as the page asks.

# Second coder's check for the carrying exam (29 December, 23:50 UTC): not passed at the page's setting; the cause is found
**The rule** (`exam_22.md`, section 4): within .1% of the second coder's finest run at dk .025, 560 sizes, step .025. **The result: 9 of 12 numbers inside, 3 over:** form, band energy at 1.2 (-.152%) and <u'^2> at 1.6 (-.144%); pairs, band energy at 1.2 (-.109%). Birger wrote method, grid and step down first (23:36 UTC, `programs/second_coder/job2/report_2.md`); their two finest runs differ by about 1e-6.
**Cause: resolution of `round.cpp`, not its equations.** The same program, largest size 21 instead of 14 and step .0125 instead of .025: **all 12 within .02%.** Band energy at 1.2 against Birger's:
| Largest size, step | Form | Pairs |
|---|---|---|
| 14, .025 (the page's) | -.152% | -.109% |
| 14, .0125 | -.111% | -.048% |
| 21, .025 | -.041% | -.077% |
| 21, .0125 | -.006% | -.018% |

For the form it is mostly the largest size, for pairs mostly the step. (dk .05 here; dk .025 changes these numbers by .01% at most.)
**What it means for the exam.** Both causes are in the list of runs already: R2 halves the step, R3 goes to size 21, and their effect on rho enters n and so the limits. rho is a ratio, so part of the error should cancel; that is an expectation, not measured. *I propose:* list, settings and n unchanged. *I don't decide it:* no run with carriers is made until Ealhswith says so.
Logs: `programs/logs/compare_second.log`, `programs/logs/second/`. *Not covered by this check:* carriers.

**Recorded, 30 December: NOT PASSED at the page's setting; cause: resolution.** The finer agreement within .02% is not a pass of the check. A fresh judge ruled go with conditions, all runs and settings unchanged (`judge/v3_exam_22_second_coder.md` on `claude/v3-motion`). Order: check (ii), then the ride and R0 to R4.
**To be read beside every result:** n is not a bound (without carriers the step's part of it is about 3/4 of the step's error, and nothing is tried beyond size 21); rho_ride and the raw energies have no error of their own in n.

# The closures' answer to the carrying exam (30 December, 00:55 UTC), pushed before any draw of this flow
`exam_closures.json` (raw band energies, 1.5 to 10, a component, as `round.cpp` prints them); logs in `programs/logs/exam/`. Programs, runs and settings as in b6af0e005 and `exam_22.md`; every run of the list was made once, none left out. Check (ii) passed first (`check_ii.log`, 3072ee1).
*For the record, no reading of it here:* rho, n, |R1-R2|, |R1-R3| made by `score.py`'s own function: `rho_n.log`. V = 3 and the bare step: `beside.log`. The limits on n, rho_ride and the raw energies recorded above hold for all of it.
