# Line C notes: replay of the LOOP12 pass and a blind battery on other homogeneous flows (2026-12-13)

Screen-grade throughout. Nothing here is a law, a result or scoreboard evidence. The owner's `NOTES.md` is not
edited; this file is the record for line C. Each entry: what was frozen, where, the outcome, the assumption that broke.

## Protocol actually followed
1. Read `NOTES.md`, the LOOP4/7/11/12/13 freezes and `fp7`, `fp9`, `fp15`, `fp16`, `fp17`, `fp18`.
2. Read the AGARD AR-345 data sheets (text only) for the unseen chapter-3 cases; chose six flows. Looked at each data
   file only with digits and signs masked (layout, number of rows, presence of a sign).
3. Wrote and pushed `LOOPC1_FREEZE.md` (7204dbd) and `LOOPC2` to `LOOPC7_FREEZE.md` (dcd430d) before any solver for
   these flows existed.
4. Committed the unopened data files, the input extractor (`c_inputs.py`: positions, mean-flow columns, `q^2`, `eps`
   only), the solver, the prediction script and the scoring script (2731dfb). Then ran `c_predict.py`, committed
   `c_tables.json`, and only then ran `c_score.py`, which is the first code to read a stress component.

Deviations, disclosed:
- `c_inputs.py` failed twice on the block layout of `HOM25/moonlee.dat` (the legend also contains the words
  "FIELD ID"; the shear is stored in the transposed slot of `Ui,j`). Both fixes were made by looking at the
  `TIME`, `TOTAL SHEAR` and `Ui,j` blocks only. No stress was displayed.
- What the extractor printed (seen before the tables were computed): the ranges of `2 eps/q^2`, `D`, `Omega`, `U`
  per case; `SK/eps` of HOM24 (2.60 at the start, 5.80 at the end); `S q^2/eps` of HOM25 (27 to 37); the mean-flow
  columns of HOM26. These are inputs.
- The scoring script was written before the tables existed and before any stress was seen.
