# What a blown-up removal run means (Calliope, 26 December 2026; proposal, a judge rules before it is used)
**What happened:** `SWx_0` (streak-wave exchange at weight 0, grid A, second machine) gave no finite numbers after 12 units, 11:15 UTC. Left as it is; nobody repeats it.
**What I have seen:** grid A's 17 marked runs, read at 08:44 UTC. Nothing of any control or removal, and nothing of this run but its state.

## What the frozen plan says
- E3 covers a x 0.7 or x 1.3 run, "all" and the base: that class becomes "can't tell", no repeat. `SWx_0` is none of these, so SWx's word is untouched: it comes from its two weights near 1.
- Section 2 ranks no weight-0 run; the judge's page says they "decide nothing". "Died" is defined, "blew up" at weight 0 is **not**. That is a gap in my plan.
- **Until the ruling:** `SWx_0` is told as "blew up after 12 units: no answer". It isn't "a large effect", and it isn't evidence that a flow needs this exchange.

## Can the weighted equations themselves run to infinity? No
Every class keeps energy exactly, so for E = half the integral of u² over the height (mean flow included, units of h and u_tau)

    dE/dt = int U dy - loss,   int U dy <= 2 sqrt(E),   loss >= 2 nu (pi/2)² E   (no slip at both walls)
    so E falls whenever E > (4 / (nu pi²))² = 3695 at nu = 1/150: starting below that, it stays below.

This holds for the finite set of waves too, if step and heights are fine enough. So the numbers broke, not the equations. What the equations may do is go to a state
**so fast or so thin that step 0.003 or 73 heights can't follow it**. The numbers alone can't say which, and a run that lives isn't proof either, if energy is being made. Hence:

## The test (`blowup.py`, about 1.5 h of one core)
`SWx_0` again from the same start state for 24 units, twice its life, in five settings: frozen (0.003, 73 heights), half step, quarter step, 97 heights, half step with 97 heights.
Each prints only how long it lived, and the energy from nowhere: |change of E - work of the force + loss|, largest up to the end, as a share of the work.
A setting **holds** if it lives 24 units with under 1% from nowhere. On the true flow (2 units) all five give 0.01 to 0.16% ([log](blowup_selftest.log)).

| Outcome | What is said |
|---|---|
| frozen blows up again; half or quarter step holds, 97 heights alone doesn't | the time step |
| 97 heights alone holds, no smaller step alone does | the heights |
| both kinds hold alone | the program was at its limit; either helps |
| only the two together hold | step and heights |
| frozen lives this time | chance of rounding: told, no cause named |
| none holds | "no answer" stays, cause not found |

## What follows
- **If a setting holds:** one run of the plan's full length (15 + 80 units) with the cheapest one that holds. Its curve is shown beside the other removals, marked "smaller step (or more heights) than the plan,
  after the planned run blew up; not a true flow; no word". Both runs are told. The base isn't repeated: the two grids already compare it at another step and other heights.
- **If none holds:** it stays "no answer". No other settings are tried.
- **The same rule for all ten removal runs,** set now, before any is read: whichever blows up gets this test and nothing else. "Died" stays an answer as the plan has it.
- **Never for a x 0.7 or x 1.3 run, an "all" run, the base or a control:** E3 holds there (a blown-up control means "control not available", and the class's word gets "not checked for bands / box").
- No word, mark, ranking or sum check changes through any of this. No other control or removal is read before the ruling.

**For the judge:** is the ceiling on E right? Is 1% a fair line? May the repeated run be shown at all, or only its cause? **Where:** the second machine, after its 19 have ended.
