# Lines for the first test, second edition (Solvor, 29 December 2026)
Replaces the first edition, kept below, after the judge closed the gate. No run of the candidate had been made. The second reading ([report](../../judge/v4_loss_and_copies_derivation_2.md)) opened the gate with changes A to G; they are in. **This part alone decides.**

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
1. *The flow itself:* C holds under .1% of the energy, or s is under .1%.
2. *Several:* s over 2%, and at least half its mean over the 200 units before.
3. *Not clear.*

Beside that, *settled:* A and the energies of U and C each vary by under .1% (drifting counts as settled).

**Verdict, first that fits:**
| If | Then |
|---|---|
| any run is not clear, or a bar of the pooled d is over 5% | all candidate runs go on to 2000, once; if still so: **undecided**, and no more is spent on this flow |
| the four main runs end in different states, or A differs between them by more than the larger of its bar and 5% | **no single end:** it depends on the start, or 8 and 16 motions aren't enough. Stopped on this flow, with that gap named; it doesn't show that there is no equation |
| all are the flow itself | **the flow itself:** no theory here at this speed |
| several, \|d_A\| less its bar over 20% | the claim fails here: **form stopped** |
| several, \|d_A\| and \|d_E\| plus bars under 5% | **lives here,** if the baseline misses d_A by more than 5% plus its bar; if it doesn't, this flow can't tell and the word is undecided. In every candidate run the spread must also hold over 2% of E in the last 200 units, and at least half its share in the 200 before; else undecided |
| anything else | **undecided;** d is reported, no more is spent on this flow |

**Numerical error; any miss turns the verdict into "unconverged".**
- Half the step limit and 32^3 (against the full flow on 32^3) are each compared with M = 8, start 1: d_A and d_E agree within the larger of 2% and the two bars added in squares, no bar over 5%, same state as the main runs.
- The full flow on 32^3 and 24^3: A and E agree by the same rule. A pass wider than 2% is called "not converged to 2%".
- No verdict unless every run is there and has reached its length; a run that breaks down is "not run". Program checks 1, 2, 5 to 8.

**Marks nothing forces:** .1%, 2%, half, 5%, 20%, 200 and 100 units. They were fixed before any run, and none enters the equation. The verdict speaks for this force, box, speed, these starts and M only.
**If settled** in any run: said beside the verdict, the state is saved, and it is followed up first.
**Whatever comes out** goes to a judge. My guess: several live, U keeps moving, a miss of 5 to 20%.
**Cost:** about 8 core hours, at most 14.

**After the gate opened (15:09 UTC):** the first runs would have cost over 25 core hours. They were stopped at t = 30 or earlier and set aside; I had seen their first log lines. `copies.py` now stores only the waves that count; equations, starts and lines are unchanged,
and it gives the first program's path to 1e-15 over 2 units (`programs/same_as_first.py`; the first program is `copies.py` at commit 4fd5cde). All candidate runs were started afresh with it. The full runs were made with the first program.

**The net misses its line (15:24 UTC, candidate runs at t = 20 to 90 of 1000; I had seen their latest log lines, no averages).** Full flow, 32^3 against 24^3: A -2.6% (allowed 2.1%), E +0.4% (agrees within its bars). So the verdict on 24^3 can only be "unconverged".
The line stays. The older check's "passed" (5%) doesn't count. Fixed now, whatever comes out:
- If the word behind "unconverged" is *form stopped* or *lives here*, the comparison is made once more on 32^3, with the full flow on 48^3 as its net check, all other lines unchanged. A judge opens that gate first; with it the cost passes 15 core hours.
- If it is *the flow itself*, *no single end* or *undecided*, no more is spent on this flow. It is reported as unconverged, with that word as a hint only.

**Outcome and correction (17:30 UTC, results seen).** `verdict.py` had a wrong bar on E; corrected after the audit, the word is "unconverged (would be: form stopped)". No line above was changed. The repeat on 32^3 isn't run now, a stated departure: [result.md](result.md).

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
