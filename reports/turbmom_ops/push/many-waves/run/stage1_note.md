# Stage 1: two points for the gate (Amalswind)

Pair equations: derived again from the equations of motion (mean answer and two-time average, one order of the couplings). They agree with plan section 3, factors 4, 2 and the two orderings of the third moment included.

The points are numerical. All numbers are on the control cell S6 (six waves, known answer), loop closed (`c2p.log.txt`, `c2q.log.txt`). No pair solve has been made on any cell of the plan's table.

| age step / products to / transform length | plan's subtraction (uncoupled G, C) | damped reference |
|---|---|---|
| .05 / 12.8 / 4096 (the plan's) | no answer, turns run away | no answer, turns run away |
| .05 / 25.6 / 4096 | settles at -8.6%, g before the nudge 94% | +2.50% |
| .05 / 25.6 / 8192 | +2.48%, g before the nudge 4.5% (over the 1% line) | +2.50% |
| .05 / 102.4 / 32768 | +2.50% | +2.50% |
| .025 / 25.6 / 8192 | -8.6% | +2.47% |

`pairs.py` of real-waves gives +2.48% on the same draws.

1. **Products to 12.8 are too short** for S6. It may or may not be for the table's cells, which decorrelate a little faster.
2. **The plain subtraction wraps round.** The uncoupled G0 grows by lift-up and decays only by viscosity, so at period 204.8 it folds back. The turns can still settle, on a wrong value.

**Proposed, before anything is frozen:** (a) subtract `(1 + a) e^{(L-1)a}` and the average it makes from the same stirring: same value and slope at age 0 as G, same equations, same answer as the plain form at a long transform; (b) products to 25.6, transform 8192; the two checks then are step .025 and ages 51.2; (c) a cell that fails a check at 25.6 is doubled again.

Also open in the plan, my choice unless told otherwise: "time per flow" is taken as the time of *each* half (more time, about 4 to 5 core hours for draws).

## Added after controls 3 and the timing

3. **Control 3 does not pass as worded** (`c3.log.txt`, `c3e.log.txt`). Size 4, given R made up (random, about .5 per swirl). At couplings x .01 the pairs' third moments are 34% from the linear solve, at both age steps and both subtractions. With G and C left uncoupled, the third-moment formula and the linear solve agree to .002%. The gap is the pairs' own damping: it is not small against a viscosity of .02 on the streamwise-uniform waves. It falls as the square of the coupling:

| couplings x | .01 | .003 | .001 | .0003 |
|---|---|---|---|---|
| X off | 34% | 4.7% | .54% | .049% |

   How large it is at x .01 depends on the size of R, which the plan doesn't fix. **Proposed:** run control 3 at x .0003 (ages to 800, transform 65536).

Timing, one thread, size 40, made-up averages: one turn 2.6 s with products to 12.8, 5.5 s with 25.6 (under the plan's 10 s); peak memory .7 GB. Draws with third moments: 18600, 4300, 1400, 350 steps a second at sizes 4, 10, 20, 40. Cut-and-resume is bit-identical for draws and pairs (`resume.log.txt`).

## Driver and readings (written before the gate, tried on S6 only, `smoke.log.txt`)

`drive.py` runs 152 jobs in the plan's order on 4 cores; `readings.py` gives the numbers and the words. Under the uniform ride S6 runs away at ages 25.6 and settles at 51.2; point 1(c), doubling again when a check fails, is not yet in the programs.

Choices the plan leaves open, as programmed: time per flow is per half; streak cells run 15000 at (4,16) and 5000 at (36,16); U's small stirring is divided by mx mz like the cells' q; sign seeds of the twins 1, 2, 3; a repeated wave in a trio counts once, with its full rate; all sampling every .5; in the jackknife the pairs' answer is held fixed.

## Run it
In a copy of `run/` with the `.txt` endings removed and `programs/build.py.txt` beside them: `gcc -O3 -march=native -ffast-math -mprefer-vector-width=512 -shared -fPIC -o libpk.so pk.c`, the same without `-shared -fPIC` for `ex` from `ex.c` (add `-lm`), then `python drive.py`, then `python readings.py --controls-met`.
