# B1D: from the solvers to the scoring script

No benchmark row has been solved with these tools. Not judged.

```
python tools/b1d_run_rows.py start --out DIR --wall-root R1 --free-root R2 --run-rows     # solves the rows
python tools/b1d_adapter.py --records DIR/records --model sa kw sst --wall-root R1 --free-root R2 -o answers.json
python tools/b1d_score.py answers.json --md tables.md --json tables.json
```

`R1`, `R2`: checkouts of the wall-flow and free-shear solver branches (the repository itself once both are merged). The
row files are always this checkout's.

## Version 1 of our rule

`--v1` (runner) and `--model v1` (adapter): see [v1_solver.md](v1_solver.md). What is written for the reference models
is unchanged byte for byte. A version 1 wall row whose `newton_correction` is above 1e-5 is held: left out of the answers
and listed in `.beside.md`; a converged wall solve without the field is refused.

## Runner

`tools/b1d_run_rows.py`: S-A, k-omega 2006, SST; 95 cases (82 wall-bounded, 6 transitional, 7 free shear, the two
reported rows included) by 3 models, 285 parts. `start` launches at most 4 processes through `tools/run_resumable.sh`,
one thread each. A part's record is written whole or not at all and is not solved again, so a resumed run ends with the
same files. A part that fails leaves no record and its shard ends "exit 1", which `run_resumable.sh` does not retry:
read the shard's log, then delete it and `start` again. Every command that solves rows needs `--run-rows`.

## Adapter

`tools/b1d_adapter.py` stops, and writes nothing, on: a scored row without a record; two records for one row; an unknown
or malformed record; a record solved with another input, centre or band than the frozen row has, or with other solver
sources than those in `R1`/`R2`; an unfinished procedure; a solver status that differs from the scorer's reading of the
numbers; a missing, cut or unreadable log; answers the frozen scorer refuses.

| Field of the answers | Where it comes from |
|---|---|
| start and row status words | the scorer's own `start_state` and `row_state` on the raw numbers |
| `second_code`, `single_code` | largest difference over the pair's lines in the compare, f5t and off-row sweep logs; single-code if a case group of the flow has no compared line |
| `section8.laminar` | the laminar and f5t logs (free shear: the exact log), per flow |
| `section8.manufactured` | wall flows: every line of that model in the manufactured log. Free shear: every line of that flow and model in `mms`, `mms_limiters` (up to the supplement) and `mms2` (part B) |
| `reference`, `cal_key` | the model |
| `wilcox_rough_condition` | k-omega and SST |
| `side.inertial_frame` | rotating channel and pipe: a third solve, first start |

## What the committed logs give today (wall `6b620d6`, free `164e9aa`)

Every wall flow: checks pass, second code present, for all three models. Free shear: S-A all pass; **manufactured
"fail" for k-omega on the plane jet, round jet, plane wake, round wake and mixing layer, and for SST on the plane
wake**, so those rows will be "not run" and F7 does not enter a headline that shows k-omega or SST. Single-code: k-omega
on the round jet and round wake, SST on the round wake.

## Assumptions about the solvers

Wall (`b1d.py`, `b1d_rows_map.py`):
1. `cases(path)`, `run_case(case, rows, model)`, `records(..., inertial=True)`, `limits`, `quantity_key` as at `6b620d6`.
   Its records are the scorer's start format without status words.
2. So there is no second, independent status for wall rows: the scorer's cross-check of status words is empty there.

Free shear (`b1d_free.py`):
3. It returns a status and a value only. The runner records every solve through a subclass of `FreeRun` (methods
   `solve`, `S`; `Layer.measure`; attributes `history`, `level`, `status`, `why`, `tol`, `refine`) and rebuilds the
   ambient, domain and grid sequences. Each rebuilt change is compared with the solver's own history; a mismatch stops.
4. Its failure texts ("iteration did not converge on a finer grid", "the domain did not settle at level 0") are read.
5. **It stops at the first failed grid; SPEC section 4 doubles on.** Such a row is written as unfinished and the adapter
   refuses the whole file. The solver needs the change before such a row can be scored.
6. It accepts an ambient change equal to the limit; the scorer requires less. An exact tie would be refused.

Logs:
7. The formats above, each ending in its summary line. A rephrased line stops the adapter.
8. A check that covers equation types (manufactured, wall) stands for every wall flow of the model; the two transitional
   measures stand for the transitional rows; free-shear mixing checks at other r stand for the mixing rows.

## Not carried, not checked

- The judges' rulings on the solvers are not read: a pair a judge called NOT TESTABLE is "pass" if its log says so.
- SPEC side columns the solvers do not produce: rotation/curvature correction (F3), Wilcox's transpiration condition
  (F4), ambient sensitivity, profile errors. The tables print "none given".
- An inertial-frame solve that does not converge is left out, printed as "none given".
- The answers carry only `commit` and `script` as provenance; source hashes are checked by the adapter and stay in the
  records.
- Run time of the 285 parts has not been estimated. No row has gone through the runner; the launcher was tried with
  placeholder records, which it skipped. The solver tests use verification cases and are skipped in CI until the
  solvers are on the branch.
