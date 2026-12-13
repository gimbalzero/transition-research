# Line C hand-over (written 2026-12-13 about 10:50 UTC; branch claude/fp-c-blind-battery)

Task: replay LOOP12; blind battery on unseen AGARD chapter-3 homogeneous flows; summary table; REPORT.md (<= 80 lines).

## Frozen (pushed before any solver or stress): do not edit
- `LOOPC1_FREEZE.md` (7204dbd): replay by subagent + independent Monte Carlo particle solver, criterion B.
- `LOOPC2..C7_FREEZE.md` (dcd430d): common model, rate rules (Rule E `sigma0 = 2.540 x 2 eps/q^2`, Rule S
  `0.45 S`, carried rate for HOM26), criteria K1-K4. Flows: HOM05, HOM20, HOM14, HOM12 (a-d), HOM24+HOM25, HOM26.
- Scripts and unopened data committed at 2731dfb: `c_model.py`, `c_inputs.py` (+ `.json`, `.log`), `c_predict.py`,
  `c_score.py`, `data/agard_ar345_homogeneous/`. Sources added to `reports/turbmom_ops/papers.md`.

## Run so far
- Solver self-checks K4a, K4b, K4c: PASS (top of `c_predict.log`).
- NO VERDICT EXISTS YET. No measured stress of the battery has been opened by anyone; `c_score.py` has never run.

## Running when this was written (all may be killed with the session)
- `c_predict.py > c_predict.log`: the committed `c_predict.log` is PARTIAL (through HOM12c base).
  `c_tables.json` is written only at the end and does not exist yet.
- `c1_particles.py > c1_particles.log`: log empty (prints only at the end); `c1_particles_table.json` not written.
- Replay subagent: clone in the scratchpad (lost with the container); no report yet; `replay_report.md` not written.

## To finish (in this order)
1. `cd` to this directory; `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`; pinned interpreter
   `/home/user/transition-research/.venv/bin/python`.
2. `python c_predict.py > c_predict.log` (4 processes, roughly 30-60 min on a quiet 4-core machine). Commit and
   push `c_tables.json` and the log BEFORE step 3. Do not change `c_model.py`, `c_predict.py` or any freeze.
3. `python c_score.py > c_score.log` (first code to read a stress). Record every verdict as printed, in `NOTES_C.md`,
   with the assumption that broke. Never adjust anything after this step. If `c_score.py` crashes on a parsing
   detail, fix only the parsing, and disclose it.
4. `python c1_particles.py > c1_particles.log` (about 30-40 min alone); commit the log and table; record criterion B.
5. Part A replay: fresh clone, rerun `fp16_sbend_predict.py` and `fp17_sbend_compare.py`, compare with the committed
   table and logs (criterion A in `LOOPC1_FREEZE.md`); store the report verbatim as `replay_report.md`. Subagents:
   model "opus", effort "medium".
6. Fill `NOTES_C.md` (protocol section is written), write `REPORT.md` (<= 80 lines) with the pass/fail table and the
   broken assumption per failure. Commit, push. No PR, never main, no edits outside this directory and the new data
   directory (plus the register rows).

## Pitfalls
- Running the three jobs at once overloaded the 4 cores (load 9); run them one after another.
- `c_score.py` was written blind and is untested against real rows (compiles only).
- HOM25 stores `dU/dy` in the transposed slot of `Ui,j`; its legend contains the words "FIELD ID".
- HOM26: first station is `x1/h = 7.0`, scored stations are `x1/h >= 7.6`; `h = 0.305 m` is taken from the HOM21 sheet.
- Expectation written in LOOPC2 section 0 (Rule E returns to isotropy too fast in the ONERA flows) is not a result.
- Seen in the partial log: model values only (e.g. HOM20 last station `vw/q^2` -0.097 Rule E, -0.142 Rule S).
