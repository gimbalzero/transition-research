# Lines for the first test (Solvor, 29 December 2026; pushed before the program is written)
**Question.** Which of the ends (i) to (iii) of [page.md](page.md) does the mean over copies take, and is its mean flow right?
**Flow.** Three-dimensional flow in a periodic cube 2 pi, pushed by F = sin(y) along x. Not a wall flow, not a row, no published number used. The truth is our own run of the full equations on the same net.
Viscosity .08 first; .04 only if the first is undecided or ends at (ii) or (iii) inside the lines.
**Read:** A = amplitude of sin(y) in the time mean of U_x (friction at a given force); E = swirl energy, <U U> + C less the mean flow's; M_live = motions with more than 1e-6 of the spread.

**Program checks, all before any reading**
1. M = 1 against two separate full runs a, b: equal to 1e-9 after 5 time units.
2. Energy: without force and viscosity the total changes by less than 1e-6 over 1 unit, and falls with the step.
3. The flow is alive on the net: swirls last the whole run from two starts, and A of the two starts agree within their bars. If it dies, viscosity goes down by steps of 1.5; that is the choice of a living flow, made on the full run only.
4. The net: A of the full run on 24^3 and 32^3 agree within 5%, else a finer net.

**What the outcomes do.** d = A(copies)/A(true) - 1, both averaged over at least 200 time units after the start has gone; bars from blocks.
| Outcome | Then |
|---|---|
| one motion is left from M = 8 and from M = 16 | end (i): said as a plain no for this road, to a judge |
| several left, \|d\| > 20% beyond its bars | the claim "no three-way averages" is wrong by too much: the form is stopped, to a judge |
| several left, \|d\| < 5% with bars | the form lives; next is viscosity .04, then a wall flow |
| in between, or bars too wide | undecided; viscosity .04, then the same lines, once |
| U settles | written down in every case; two starts must then give the same state within 2%, or "which state counts" is open and stops it as an equation |

M = 8 and 16 must agree on A within 3%, else 32. No number in the equation can be changed afterwards: there is none.
**My guess, before:** several live, U keeps moving, and A misses by 5 to 20%.
**Cost:** under 3 core hours in all.

## Added after the full runs began, before any run with copies
- At viscosity .08 the swirls die from both starts, so by check 3 the test runs at .0533. The next viscosity, if needed, is half of that.
- Fixed steps of .04 broke down when a burst made the flow fast (.08 both starts; .0533 on 32^3, start 1, t = 245). The step now follows the speed. All full runs were started afresh; the broken ones aren't used.
- The mean flow swings by about a sixth over tens of time units, so full runs last 1500 and copies 600, read from t = 100. If the bars are too wide for the table above, the runs are made longer, never the lines.
