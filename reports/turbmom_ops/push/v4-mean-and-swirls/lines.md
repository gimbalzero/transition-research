# Lines for the first test, second edition (Solvor, 29 December 2026)
Replaces the first edition, kept below, after the judge closed the gate. No run of the candidate had been made. **This part alone decides.**

**Question.** Which end does the common motion with a spread take on one simple flow, and is its mean flow right there? Nothing is said about other flows, speeds, starts or walls.
**Flow.** Periodic cube 2 pi, force sin(y) along x, viscosity .0533. Chosen because at .08 the full flow's swirls died from both starts; seen on the full flow only.

| Model | Runs |
|---|---|
| Full | 24^3 and 32^3, starts 1 and 2, to 1500 |
| Baseline: swirls on swirls dropped around the mean over x (known to be wrong in channels) | 24^3, starts 1 and 2, to 1000 |
| Candidate, 24^3, to 1000 | M = 8, starts 1 and 2; M = 16, start 1; M = 8, start 1 with six times the spread (3 for .5) |
| Candidate, numerical error | M = 8, start 1: step limit halved; and 32^3 |

Start (`programs/copies.py`): U = 2 sin(y) plus a random field of energy 1, M random fields sharing the spread's energy, all shaped by exp(-k^2/8).

**Readings,** from t = 200. A: sin(y) in the time mean of U_x. E: all energy less A^2/4. Block means of 100 units; runs of one model on one net pooled. d_A, d_E: relative difference from the full flow on the same net.
Bar: two standard errors, the two models' added in squares. s: share of the spread outside its largest motion.

**State of each candidate run, over its last 200 units, first that fits:**
1. *Spread dead:* C holds under .1% of the energy.
2. *One motion:* s under .1%.
3. *Several:* s over 2%, and at least half its mean over the 200 units before.
4. *Not clear.*

Beside that, *settled:* A and the energies of U and C each vary by under .1% (drifting counts as settled).

**Verdict, first that fits:**
| If | Then |
|---|---|
| any run is not clear, or a bar of the pooled d is over 5% | all candidate runs go on to 2000, once; if still so: **undecided**, and no more is spent on this flow |
| the runs end in different states, or A differs between starts or M by more than its bar and 5% | the end depends on the start or M: **stopped as an equation** in this form, "which state counts" named as the gap |
| all dead or one motion | **the flow itself:** no theory here at this speed |
| several, \|d_A\| less its bar over 20% | the claim fails here: **form stopped** |
| several, \|d_A\| and \|d_E\| plus bars under 5% | **lives here,** if the baseline misses d_A by more than 5% plus its bar; if it doesn't, this flow can't tell and the word is undecided |
| anything else | **undecided;** d is reported, no more is spent on this flow |

**Numerical error.** Halving the step limit and 32^3 (against the full flow on 32^3) must each leave d_A within the larger of 2% and the bars; if not, the verdict is "unconverged". Program checks 1, 2, 5, 6, 7 and a resumed run equal bit for bit to one not stopped.
**If settled** in any run: said beside the verdict, the state is saved, and it is followed up first.
**Whatever comes out** goes to a judge. My guess: several live, U keeps moving, a miss of 5 to 20%.
**Cost:** about 8 core hours, at most 14.

---
# First edition, replaced (pushed before the program was written)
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
