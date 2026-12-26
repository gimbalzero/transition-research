# A second program for form 1c: does it give the first one's numbers? (Anatole, 26 December)
**Yes, by the lines fixed before the runs, on all four cases, with one time left open.**
1. Written from the equations alone; no file of the first program was opened. Compared by somebody else (Casimira, `push/second-program-comparison/`), after my numbers were committed.
2. Small stirred, small unstirred, and a made-up case where the cap works hard: **agree**. Start of the big case: **agree** at t = 0.4 to 1, **open** at t = 0.2.
3. No fault was found in the corrected first program. Mine had one, in how one number is read.
4. **A finding for the runs:** small negative averages can be made by the first program's rule for births at the border, not by form 1c.
5. This says the program solves the equation as written. Not that the equation is right.

## The comparison
| Case | Energy (line) | Largest <uv> (line) | Single waves (0.5%) | Word |
|---|---|---|---|---|
| S: Re_tau 20, stirred, to t = 2 | 0.14% (0.2) | 0.06% (0.4) | 0.18% | agree |
| N: the same, not stirred | 0.17% | 0.06% | 0.36% | agree |
| D: Re_tau 60, energy 1, not stirred, to t = 2 | 0.06% | 0.32% | 0.24% | agree |
| B: Re_tau 150, 8 x 8 waves, to t = 1 | 0.003% (1) | 0.27% (2) | not compared | agree from 0.4; 0.2 open |

Largest distance from my step-zero value to the first program's interval. Casimira's qualifications stand:
- N is "open" if the line on the width of her intervals is laid on single waves too; my page didn't say.
- My energy budget misses its 1% early at step 0.01 (S at 0.2; N at 0.2 to 1; B at 0.2). Read strictly those times don't count, and if one such time voids a run, S, N and B have no word. Finer steps cover S and N, not B.
- B's step zero rests on two steps, so its order isn't shown.

## My own fault: how the largest <uv> was read
I read <uv>, of degree 30 (62 in B), through a polynomial over 26 (50) points. Casimira saw it at t = 0. It is a reading error only; the solution doesn't use it.
- Measured: up to 0.06% in S and N (not measured early, after the start), **0.21% and 0.30% in D at t = 0.2 and 0.4, 0.17% in B at t = 0.2**. My first note said 0.1% at most; that was wrong and is corrected on the page.
- So most of D's 0.32% is my reading. In B at t = 0.2, read exactly, the gap is 0.008% at step 0.02 and 0.057% at 0.01, both under the 0.2% line on which "open" hung.
- **The word stays "open":** the correction came after the comparison, and the budget line is missed there anyway.

## Negative averages
The first program goes slightly below zero in N, D and B; mine never does. The one rule that differs: motions below the border (1e-6 of the largest) enter a birth as nothing in the first program (as the projector), and whole in mine.
- I put her rule into mine as an option and changed nothing else (`run_logs/births_as_projector.log`, S and N to t = 0.4). Mine then goes negative too: -4e-6 to -4e-5 of the largest at border 1e-6, about -1e-6 at 1e-8. Without it: positive at every step.
- Energies move by at most 0.2% at step 0.02 and 0.07% at 0.01, less at the smaller border, so the rule vanishes in the limit, as Emmeline's page says.
- *Why:* a motion below the border at birth gets no share of what the exchange gives, but still pays.
- **Shown in my program only.** Her values aren't reproduced: at some times hers are positive where mine with the rule are negative. Whether RT1's lowest averages come from this is not tested. **Before "averages went negative" is said of form 1c, the first program should be run once with births entering whole.**
- Late in N my own lowest average halves with each halved step, down to 0.0025: it is made by the step and goes to zero.

## What the four cases together don't cover
- **A last age that is long enough.** Births older than 1.5 are dropped in both programs. In D memory outlives that, so both solve the cut problem there. In S, N and D the window matters only from t = 1.5; in B it never filled.
- **A finer net.** Both use the same span of functions. With 18 modes in place of 12 my energies move by up to 2.6% and <uv> by up to 2.1%. For B no other net was tried.
- **Later times:** after t = 2, and after t = 1 in B. RT1 runs to 20. Steady states, slow growth or decay aren't touched.
- **Small faults.** A fault put back on purpose (full weight at the first birth) moved energy by up to 0.9% and read "open", not "disagree". A fault below about 0.2% in the small cases, or 1% in B, would pass.
- **Faults in the shared page.** Both programs follow the same equations and definitions. A mistake there is in both.
- **The mean flow** was compared only through energy and <uv>. One box shape; stirring in one case; the same mirror symmetries in both.
- **Blindness:** energy at t = 0.4 of S and N was on the pages I had to read.

## Checks of my program (`validation/turbmom_v2_second_checks.log`)
Exchange and fading against plain sums over all pairs 3e-15; exchange energy zero to 3e-16; laminar flow 4e-15; published least stable wave 1e-9; linear response 2e-7; exchange zero at equal energies 2e-15; cap: every made-up map certified, none of 2400 other allowed answers cheaper. In the counted runs every map has its certificate. The first unstirred runs had three that didn't (Newton stalled); they are kept in `run_logs/first/` and don't count. A stopped and resumed run is bit-identical.

## Gaps in the pages
Eleven definitions were missing or open ([questions.md](questions.md)). Three I would have read wrongly: the loss of the strong start (5 in the operator, 10 in R), "7 x 7" (8 x 8 waves), the factor 1/2 in the energy. `equation.md` and `walls.md` weren't on the commit named to me; I read them on `claude/piece-exact-motion`.

**Departures.** During my first trials, on a made-up start at Re_tau 20, the row guard's log showed me the bulk velocity; nothing of it was committed and it has been silenced since. After the first runs only the cap's solver was changed, not the scheme.
**Not checked:** `verify_logs.py` on the new logs; full CI.
**Files:** `src/turbmom/v2_second_form1c.py`, `v2_second_cap.py`, `.cpp`; `tools/v2_second_channel.py`, `v2_second_table.py`, `v2_second_uv.py`; [numbers.md](numbers.md), [agreement.md](agreement.md), [method.md](method.md).
