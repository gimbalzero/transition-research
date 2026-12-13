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

## Run (resumed session, fresh container, 2026-12-13)
- `c_predict.py` rerun exactly as frozen: self-checks K4a, K4b (three cases), K4c PASS; every case run on both grids;
  the base-grid values reproduce the earlier partial log digit for digit. Tables and log pushed at 3903f4b
  before any stress was read.
- `c_score.py` then run unchanged (545e132). It completed at the first try; no bug was found and nothing was edited.
  Checks made after the run, without changing anything: the HOM26 column order in the file headers is the one the
  script assumed (`u1^2, u2^2, u3^2, -u1u2`); the K3 failures are real (largest change at `St = 2` to `4`, from the
  direction grid, not from output sampling).
- One disclosure from the earlier session, repeated: the HOM05 `eps` branch rule (LOOPC2 section 6) needs `vw`, so
  `c_inputs.py` used the file's `vw` internally to pick the branch; it printed only the branch taken.

## Verdicts as frozen (K1 mean errors; limit 15%)
| Test | Flow | Rate | Verdict | Failing criterion and numbers |
|---|---|---|---|---|
| LOOPC2 | HOM05 plane strain | E | FAIL | K1 `vw/q^2` 26% (others 12, 4, 14%) |
| LOOPC3 | HOM20 transverse shear | E | FAIL | K1 `u^2/q^2` 15.6% (others 11, 14, 13%) |
| LOOPC3 | HOM20 | S | FAIL | K1 `w^2` 22%, `vw` 24%; K2 `(w^2-v^2)/q^2` change +0.233 vs +0.104 |
| LOOPC4 | HOM14 rotation + strain | E | FAIL | K1 `u^2` 17%, `w^2` 21% (`v^2` 8, `vw` 10%) |
| LOOPC5 | HOM12a contraction | E | PASS | 11% (no-response 89%) |
| LOOPC5 | HOM12c contraction | E | PASS | 8% (no-response 77%) |
| LOOPC5 | HOM12b contraction + rotation | E | FAIL | 30%; model far too isotropic |
| LOOPC5 | HOM12d contraction + rotation | E | FAIL | 20%; K2 change -0.090 vs -0.198 |
| LOOPC5 | rotation effect K2r | E | FAIL | rotating minus non-rotating: model +0.121/+0.128, measured +0.037/+0.039 |
| LOOPC6 | HOM24 DNS shear, low shear number | E | FAIL | K1 `vv` 21%, `-uv` 28% |
| LOOPC6 | HOM24 | S | FAIL | K1 `-uv` 25%; K3 2.01% |
| LOOPC6 | HOM25 DNS shear, high shear number | E | FAIL | K1 `uu` 15.4%, `vv` 24%, `ww` 57% (`-uv` 4%); K3 4.2% |
| LOOPC6 | HOM25 | S | FAIL | K1 all four (31, 91, 76, 16%); K2 `uu`; K3 2.01% |
| LOOPC7 | HOM26a shear + contraction 1.4 | C | PASS | 4, 7, 3, 14% |
| LOOPC7 | HOM26a | L | PASS | 6, 11, 3, 10% |
| LOOPC7 | HOM26b shear + contraction 2.6 | C | FAIL | K1 `u2^2` 38%, `u3^2` 51% (`u1^2` 8, `-u1u2` 4%) |
| LOOPC7 | HOM26b | L | FAIL | as C plus `-u1u2` 15.5%, K2 sign of `-u1u2` change wrong |

Flow-level verdicts as frozen: LOOPC2 FAIL, LOOPC3 FAIL (E and S), LOOPC4 FAIL, LOOPC5 FAIL (the part without
rotation passes, the part with rotation fails), LOOPC6 FAIL (E and S), LOOPC7 FAIL (C and L; case a passes, b fails).
4 of 17 scored rows pass; no flow passes as a whole.

## Assumption that broke, per failure (reading of the printed tables; not tested further)
- HOM05, HOM20 E, HOM14 (grid turbulence, ONERA): the model throws away the inflow anisotropy within about 0.1 s
  (`u^2/q^2` 0.437 to 0.34), the measurement keeps it (0.43 to 0.35 over the whole duct), and `vw` grows too slowly.
  On `u^2` and `w^2` the "no response" reference beats the model. Broken: **Rule E** (`sigma0 = 2.54 x 2 eps/q^2`):
  the rate fixed on developed shear is about ten times the strain here and is too fast for grid turbulence. The
  expectation written in LOOPC2 section 0 came true. Rule S in HOM20 is too slow (anisotropy overshoots); the
  measurement lies between the two rules, so neither the shear-tied nor this eddy-tied rate is right.
- HOM12b, d: the model with rotation is close to isotropic; measured rotation reduces the anisotropy by about a
  third of what the model gives. Broken: that mean rotation acts only through the exact linear operator, with a
  replacement rate and an isotropic re-injection that ignore rotation (fast rotation then averages the strain away
  in the model, not in the flow). Partly also I1: the measured entry `u^2/q^2` of HOM12b is 0.366, not 0.413.
- HOM24: `-uv/q^2` reaches 0.18 and settles at 0.165 in this DNS; the model (both rules) settles at 0.127, its
  straight-shear value taken from the experiments. Broken: that the long-time straight-shear state is universal
  (independent of Reynolds number and shear number); the low-Reynolds DNS state is different.
- HOM25 E: `-uv` right (4%), `ww` twice too large (0.26 against 0.12), `uu` too small. Broken: **isotropic
  re-injection**: at high shear number the DNS keeps the energy in `uu` (streaks); the model returns it to `ww`.
  HOM25 S is far worse than E, so between the two the eddy-tied rate is the better one on this flow.
- K3 (HOM24 S, HOM25 E, HOM25 S): the 17 x 34 direction grid does not resolve the first few units of shear time
  from isotropy to 2%; a numerical failure of the frozen method, not physics.
- HOM26b: `u1^2` and `-u1u2` pass under the carried rate; `u2^2` and `u3^2` are off from the first station. The
  file's entry state has `u2^2 > u3^2` (0.31 against 0.20), unlike case a and unlike developed shear, so either the
  entry state assumption (the model's own shear state) is wrong for case b or the published components are
  inconsistent (the sheet warns of this). Not separable from here. Under the local rate the shear-stress change has
  the wrong sign, so case b favours the carried rate, as in LOOP12.

## LOOPC1 part B: independent particle implementation (criterion B), run unchanged
**Verdict as frozen: DISCREPANCY** (B1, B2, B3, B4 all FAIL; `c1_particles.log`, 1a2fe57). Spin-up state 0.517, 0.156,
0.327, 0.127 against 0.511, 0.182, 0.306, 0.127; three standard errors of the seed mean reach 0.06 to 0.2 at single
stations although each seed has 400 000 particles; the `-uv` changes over the two bends agree (+0.033 and -0.064
against the committed +0.033 and -0.069).
Diagnosed afterwards (`c1_ess_diagnostic.py`, log; not a test): the frozen particle method has no resampling. A
replaced particle keeps its own energy, so energy piles up in long-lived modes: the effective sample size
`(sum e)^2 / sum e^2` falls from 7 110 of 100 000 at total shear 10 to 28 at total shear 40, when the top 0.1% of
particles hold 74% of the energy. At total shear 10 the particle ratios are 0.505, 0.186, 0.310, 0.127, close to the
committed solver. No equation error was found in `c1_particles.py`, so nothing was edited.
Assumption that broke: that 4 x 400 000 equally weighted particles without resampling give a mean with usable
error bars. The discrepancy is a flaw of the independent method; it is not evidence against the committed solver,
and it is not an independent confirmation either. Part B is therefore not achieved. Next: freeze a version that
resamples particles in proportion to energy (unbiased for the stress, because each mode evolves linearly) and rerun.
(`c1_ess_diagnostic.log` was copied from the run of the identical script in the scratchpad; only the import path
line differs.)

## LOOPC1 part A: clean-checkout replay (criterion A)
**Verdict as frozen: PASS** (`replay_report.md`, subagent, verbatim). At 1a2fe57, `fp16_sbend_predict.py` regenerated
`fp16_sbend_table.json` byte for byte (11 050 entries, largest difference 0.0); both logs identical; the LOOP12
verdict and the four errors (3.0, 10.1, 3.0, 13.7%) reproduce. Checked again by the parent with `diff`/`cmp`.
So LOOP12 is reproducible from a clean checkout; its independent confirmation (part B) is still owed.
