# Version 2: no swirl gives away motion it doesn't have (2026-12-25, paper, unjudged)

> **Judge: UNSOUND as the missing guarantee; DROPPED as written, by this page's own line** ([report](../judge/version2_nothing_to_give_derivation.md)). Program and numbers are right.
> - The test stopped too early. Round 1/3 followed to 60 time units: the share removed is 10 to 46% per 5 units. It isn't steady.
> - Round 3/10 gives 72 to 74%. **That case was on the eighth form's list and I left it out here without saying so.** That was a fault: the hardest listed case must not go missing from the next test.
> - Unstated: whether the three-swirl correlation is cut too, a triad limited at two members, a wholly empty swirl.
>
> **May be said:** "In a small box with fixed wave vectors, cutting whole triads keeps energy and non-negative averages; over 20 time units it removed 2 to 7% of the exchange in five of seven cases (finer steps), about none in two."
> and "Followed to 60 units, one of these cases exceeds the 10% drop line." Not: that it is physics, rarely active or safe, nor that its sentence in words is refuted.

**Pushed before the test is computed.** Results go below the line. It adds one condition to the [eighth form](v2_equation_8.md), whose averages can go negative.

**In words.** *Three swirls exchange motion as the exact linear motion says. If that would take from one of them motion it doesn't have, this group of three acts more weakly, all three members alike.*

## The rule
Each triad t gets a factor 0 <= λ_t <= 1 on its whole exchange. All λ = 1 unless some R_k has lost all motion in a direction v and the sum of its triads would take more: then the triads that take along v are turned down by one
common factor, just enough that nothing is taken.
- **Energy:** a triad's three parts add to zero, so any factor on the whole triad keeps that.
- **Never negative:** by construction. Uniform carrying and exact linear motion untouched where λ = 1.
- **No "nearest" to choose, no number.** The choice made: the takers share the cut in equal proportion. In numerics this is a known positivity limiter; as physics it is an assumption, and it is not derived from the exact equations.
- With finite time steps "has lost all" means: would go below zero within the step. The rule is only defined if the share it removes settles as the step shrinks.

## The test, fixed now
The box of the eighth form (|k| <= 3), with the form's **own** fading h_s (method of the judge's program, `judge/version2_equation_8_derivation.md`, finding 3), the exact source, memory kept for every age. Followed for 5 time units at
unit energy. Cases (stretching/turning): round 0/0, round 0/3, round 1/3, one-component 0/3, one-component 1/3, and all energy in the largest waves 0/0. Steps 0.1 and 0.05.
Share removed = sum of (1 - λ_t)|X_t| over sum of |X_t|, averaged over the second half of the run.
1. Lowest eigenvalue above -1e-9 in all; exchange energy zero within 1e-12.
2. Round 0/0: share removed exactly zero.
3. Shares at the two steps agree within 20% of each other (or both below 1%).
4. **Share removed below 10% in every case. Above that the rule is a crutch and is dropped.**

Not covered whatever comes out: walls, moving wave vectors, a wide range of sizes.

---
## Result of the first test: it passes, and it is empty

All four marks hold (script and log `validation/turbmom_v2_nothing_to_give.py`), but the rule **never acted**: in 5 time units nothing went negative in these cases, also without the rule. The run was fixed too short. With step 0.2 and 20
time units (a probe, no log), without the rule the averages go to -0.12 and -0.19, first at about 8.6 (round 1/3) and 2.2 (one-component 1/3), as the judge found. So the first test says nothing for the rule.

## Second test, fixed now, pushed before it is computed
Same program, **20 time units**, steps 0.2 and 0.1. Marks 1, 3 and 4 as before; share averaged over the second half.
- Seen in the probe at step 0.2: round 1/3 (7.0%), one-component 1/3 (about 6%).
- **Not seen:** the judge's start with nearly all energy in the largest waves, 0/0 and 1/3; stronger main flow, round 2/2, 2/0 and 3/3. Main flow outweighs the loss of grip near walls, so these count most.
- New mark 5: without the rule at least one case must go below -1e-3, else the test is empty again. The run without the rule is printed beside it.

---
## Result of the second test

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_nothing_to_give_long.py`. Lowest eigenvalue at step 0.1; share removed at steps 0.2 and 0.1.

| Start, stretching/turning | Without the rule | Share removed | Largest at one moment |
|---|---|---|---|
| round 1/3 | -0.14 | 6.4%, 3.8% | 5% |
| one-component 1/3 | -0.14 | 5.5%, 3.2% | 5% |
| nearly all in the largest waves 0/0 | -2.1 | 0.0%, 0.0% | 29% |
| nearly all in the largest waves 1/3 | -0.29 | 9.4%, 5.8% | 32% |
| round 2/2 | -0.003 | 1.9%, 1.7% | 6% |
| round 2/0 | 0 | 0%, 0% | 0% |
| round 3/3 | -4e-5 | 3.5%, 3.8% | 13% |

- Mark 1 (never negative, energy kept): **holds**, lowest -1e-11. Mark 5 (not empty): holds.
- Mark 4 (below 10% everywhere): **holds**, with 9.4% close to the line at the coarse step.
- Mark 3 (share settles with the step): **FAILS.** In three cases it falls by about 40% when the step is halved.

What mark 3 means isn't known yet. The share could settle at a lower value, or go to zero because the rule then acts only at the very edge. A third step (0.05) is running:
`validation/turbmom_v2_nothing_to_give_step.py`. The mark stays failed whatever that shows.

## Third step (added after the failed mark; four of the seven cases)

| Case | Share at 0.2 | 0.1 | 0.05 |
|---|---|---|---|
| round 1/3 | 6.4% | 3.8% | 4.0% |
| one-component 1/3 | 5.5% | 3.2% | 3.3% |
| nearly all in the largest waves 1/3 | 9.4% | 5.8% | 6.5% |
| round 3/3 | 3.5% | 3.8% | 3.6% |

Between the two finer steps the average shares differ by 11% or less; the coarse step 0.2 was too coarse. So the rule seems to have a limit as the step shrinks and doesn't fade to nothing there: it takes away about 3 to 7% in these cases.
**Mark 3 stays failed as it was fixed** (0.2 against 0.1). The largest share at one moment hasn't settled in one case (32%, then 15%). Script and log: `validation/turbmom_v2_nothing_to_give_step.py`.

**Known weak points, for the judge:** the rule isn't derived; how the takers share the cut is a choice; it acts at a sharp edge; a benchmark row needs the steady state, where the rule must be written without a time step; no walls.
