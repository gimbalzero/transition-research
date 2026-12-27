JUDGE REPORT  mode=GATE (change of a frozen line)  item=plan.md condition 3, tenfold step; arrival.md  commit=52858ec  (Aldous, 2026-12-26)
**VERDICT: FROZEN WITH CONDITIONS.** The line may be changed now, in the wording below, for every run alike. The old word is always reported beside the new one.

## (a) The floor
1. [decides] **Real, and caused by the basis only.** With U steady in its modes, nu U' - <uv> + y has no part on polynomials up to degree modes + 2. What is left is the tail of <uv> beyond that degree. I computed that tail without the bench's operators: equal to the miss to 1e-12, at 12, 28, 36 and 48 modes, for the start averages and three kinds of random averages.
2. [limits] **"Can't be met, however well they settle" is overstated.** The size belongs to the state, not to the number of modes:

   | <uv>, largest value 1, 28 modes | floor |
   |---|---|
   | start averages (0.6 to 1.3: theirs; replayed at 1) | 7e-4 to 1.4e-3; 1.1e-3 |
   | smooth made-up stress, damping lengths 10, 26, 40 wall units, no bench | 5e-5, 3e-5, 1.3e-4 |
   | random rough averages | 0.1 to 0.2 |

   A smooth state could meet 0.0005; a rough one misses even 0.005. Right statement: "the old line mixes settling with resolution, so it can fail a state that has settled". That is reason enough.

## (b) The change
3. [decides] **Allowed while A1 runs.** The fault follows from algebra and made-up averages, not from A1's answer. The page declares A1 at round 39 without a word. Limit: the author sees A1's residuals each round, and the change can only turn "didn't settle" into "settled". Hence both words, always.
4. [decides] **The measure is right, but "in the program's modes" and "from the wall" need a formula.** It is zero to rounding at the steady state at every resolution. With U off by 1% in its slowest mode it reads 7.5e-3, twice the point-by-point change of 3.7e-3 (start averages). So 0.0005 is not looser than before; it is about twice as strict on what the old line was meant to catch.
5. [limits] The point-by-point line of 0.005 must stay in both steps. It is now the only line on wall-normal resolution inside a run; 0.005 of the wall stress at the wall is an error of 0.5% in U' there.

**Replacement wording, condition 3, "Settled", from "Then all these residuals":**
"Then all these residuals are made ten times smaller. For this step the momentum residual is the mean flow's own: the largest size over y, from -1 to 1, of the integral from y = -1 of sum_n phi_n (dU/dt)_n, with (dU/dt)_n = drive(R)_n - nu mu_n U_n taken from the same state, below 0.0005 of the wall stress. The point-by-point miss stays below 0.005; it is printed, with its floor (the same miss with U put at the steady state of the state's own R). The numbers move by at most 0.5%, or it isn't settled. This holds for every run. Each run also reports the word under the wording of 610d5881's gate; where they differ, both stand in the same sentence."

## (c) A1 if it ends first, and its saved state
6. [decides] Its word under the frozen text stands: "didn't settle (frozen line)". It may then be read again under the new line, once, if: the changed program is committed before the state is opened for it; the state is the last saved one, unchanged; all residuals come from one fresh evaluation; "first line met" and "moved by" use the numbers A1 stored when it first met the first lines. Then: "didn't settle under the frozen line, settled under the line changed on 26 December". Any other cause ("died", no certificate, energy, another residual, negative) is not reopened by this.
7. [limits] The frozen program would go on to 400 evaluations if only this line is missed. A1 may therefore be stopped after a saved round and continued with the changed program, provided the two differ in this line only and the log says at which round. No word is lost by that: the old line goes on being read and printed.

## (d) arrival.md
8. [decides] Same change. `Arrival.round` calls `close(m, 0.1)`, so as committed it could answer "no answer on arrival" for resolution alone. Replacement for "all residuals are below a tenth of the lines for 'settled'": "all residuals are below the lines of the tenfold step of plan.md, as changed on 26 December, the point-by-point momentum miss below 0.005". To be committed before the first arrival run. Other points on arrival.md are in report.md.

## (e) What it allows to be said
- **May:** "settled in the program's modes"; the 2% comparisons of plan.md, with the floor printed.
- **May not:** that the momentum balance holds point by point better than the printed miss; anything on the stress or the slope nearest the wall; "settled in wall-normal resolution" before B1. B1 changes waves and modes together, so agreement within 2% is not a separate proof for the modes. Nor "28 modes can't meet the line" as a general fact.

**Not checked:** the floor of A1's own state (not opened); the changed program (not written at 52858ec); whether A1's numbers played a part in noticing the fault, which files can't show.
