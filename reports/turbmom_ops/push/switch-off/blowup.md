# What a blown-up removal run means (Calliope, 26 December 2026; FROZEN WITH CONDITIONS by Eluned: B1 to B5 at the end hold wherever they differ from the text)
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

**Where:** the second machine, after its 19 have ended: `python blowup.py all OUTDIR` does B4's check, the tests and the long runs in this order. Tried on the true flow only ([log](blowup_selftest.log)).

# In force on top of the text: the judge's conditions, word for word (2026-12-26, [report](blowup_gate.md))
**B1** "A setting holds if it lives 24 units and the energy not accounted for, gained or lost, stays under 1% of the force's work, both as a running total from unit 1 on and in every stretch of one unit. Both figures are printed with sign. A run that ends before 1 unit prints 'no figure'. 1% is a coarse line, not proof of accuracy; the true flow gives 0.14% over 24 units."
**B2** "The table's right column says what the run lived with, never a cause: 'lived 24 units with a smaller step', 'with more heights', 'with either', 'only with both'. If a finer setting fails where a coarser one of the same kind holds (quarter against half; both against half or 97 heights), it is 'no clear pattern', and there is no long run. For a run that blew up: if frozen lives, or ends in another unit than the planned run did, it is 'not repeated by the same settings', and there is no long run."
**B3** "The long run uses the first that holds in this order: 97 heights, half step, both, quarter step. It prints B1's figures over its whole length. If it blows up, or breaks B1's line, it is 'no answer', its curve isn't shown, and no other setting is tried. What isn't finished by the plan's stop is 'not run'. The program for it is committed before it starts."
**B4** "Before any removal is read, each of the ten that lived is carried on from its last saved field for 10 units with the plan's settings, and B1's figures are printed. One that breaks the line is treated as blown up: 'no answer', and the same test (there frozen is expected to live; it doesn't count as holding). A run that died is only told. Several cases go in the plan's order, each by itself; long runs with different settings aren't compared with each other."
**B5** "A control that dies, blows up or fails the balance gives no word. The class keeps its word with 'not checked for other bands' or 'not checked for a longer box' added. The control isn't repeated."

**How the program reads what the wording leaves open** (settled before any run): "every stretch of one unit" is every window of 33 samples 0.03 apart, sliding, not only whole units. A run over the
ceiling counts as blown up, and is followed to its last finite number so that the units can be compared. If the swirls die in a test, that setting doesn't hold. Unfinished at the stop is "not run".
**Said openly:** energy was not checked in the 17 marked runs of either grid, nor in the controls. **Decided by Ada (26 December 11:32 UTC),
before any figure:** the same 10-unit check from the last fields of the 17 marked runs (A first, then B, on the first machine after grid B's marked runs) and of the controls (second machine, after the blow-up
test): `blowup.py energy OUTDIR GRID marked|controls`. "A marked run or control that breaks B1's line keeps its word on the page, marked 'energy not accounted for'; that word is used nowhere else until a judge has
ruled." What the 05:00 stop cuts off is "not run"; grid B, the 19 and the blow-up test come first.
