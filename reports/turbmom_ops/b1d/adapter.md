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
is unchanged byte for byte.

## Runner

`tools/b1d_run_rows.py`: S-A, k-omega 2006, SST; 95 cases (82 wall-bounded, 6 transitional, 7 free shear, the two
reported rows included) by 3 models, 285 parts. `start` launches at most 4 processes through `tools/run_resumable.sh`,
one thread each. A part's record is written whole or not at all and is not solved again, so a resumed run ends with the
same files. A part that was interrupted starts again from nothing. A part that fails leaves no record and its shard ends
"exit 1", which `run_resumable.sh` does not retry: read the shard's log, then delete it and `start` again. Every command
that solves rows needs `--run-rows`.

**Several machines.** `start --machine m/M` takes this machine's share; shares do not overlap. Afterwards
`merge --out ALL DIR1 DIR2 ...` copies the records together and refuses two different files of one name or records of
one solver made with different sources; the adapter refuses any record whose sources are not those in `R1`/`R2`. Use
one processor class: some results here differ by machine class (`../nightly_drift.md`).

## Run time (estimate, not measured on any row)

The runner's work (both starts, grids to 3200, the inertial solve) was timed on each flow's verification case, one
thread a job, 4 jobs on a 4-core cloud machine, and multiplied by the flow's number of cases. The sweep logs hold no
timings. Free shear has one flow that is not a row (mixing r = 0.3: S-A 86 s, k-omega 149 s, SST 11 s), used for all
seven free cases.

| Model | core-hours |
|---|---|
| S-A | 0.3 |
| k-omega 2006 | 0.6 |
| SST | at least 4.7, of which 4.2 is the curved channel |
| all | at least 5.6 |

Most parts take under 20 s; the longest others: channel SST 109 s, rough channel SST 181 s. **SST on the curved
channel did not finish in 50 minutes on its verification case** (known not to settle): its 5 cases (10 rows) may each take that
long or much longer. Nothing bounds it here. Other limits of the estimate: rows lie at other Reynolds numbers, a case
that does not settle runs to 25600 intervals, and the free-shear figure comes from one mixing layer.

Split: 2 machines x 4 processes puts each curved-channel SST case on its own process. More machines do not shorten the
longest single part.

```
python tools/b1d_run_rows.py start --machine 1/2 --out D1 --wall-root R1 --free-root R2 --run-rows    # machine 1
python tools/b1d_run_rows.py start --machine 2/2 --out D2 ...                                         # machine 2
python tools/b1d_run_rows.py merge --out ALL D1 D2
```

## Labels and side values beside the answers

SPEC section 4's grids to 3200 and their labels (`finer_grids`), and the curved channel's value with the plain gap mean
(`gap_mean`, or `gap_mean_failed`), are kept in the row records. The adapter prints them to `answers.json.beside.md`,
never into the answers. Wall: from `run_case(..., beside=)`. **The free-shear solver stops at the accepted pair**, so
the runner goes on to 3200 with the solver's own layer, interpolation and solve.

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

## What the committed logs give today (wall `e624b66`, free `f5bc6f0`)

Every wall flow: checks pass and a second code is present for all three models (SST curved channel: from the sweep
only; its compare case is "not settled"). Free shear: S-A all pass; **manufactured "fail" for k-omega on all five flows,
and for SST on the plane wake**, so those rows will be "not run" and F7 does not enter a headline that shows k-omega or
SST. Single-code: k-omega on the round wake (a reported row).

## Where a record can still be short of SPEC section 4

"An iteration that fails on a coarser grid does not end the sequence." The grid doubling now does this in both solvers,
so a runner's record is no longer "unfinished" (the check stays, for a grid chain that stops below 25600). A failure
**outside the grid doubling** still ends the start as "unconverged" with its coarse grid; whether SPEC's sentence covers
these is for the judge:

- free shear: the level-0 solve or domain (400 intervals), any ambient level (400), a doubled domain (800 to 6400), the
  solve at the tighter tolerance (the accepted grid);
- wall: the solve at the tighter tolerance and the sink flow's doubled domain (both on the accepted pair's grid or
  twice it).

## Assumptions about the solvers

Wall (`b1d.py`, `b1d_rows_map.py`, `e624b66`):
1. `cases(path)`, `run_case(case, rows, model, beside=)`, `records(..., inertial=True)`, `limits`, `quantity_key`. Its
   records are the scorer's start format without status words, so the scorer's cross-check of status words is empty
   there. It leaves out `gap_mean` silently when that solve fails; the runner records `gap_mean_failed`.

Free shear (`b1d_free.py`, `f5bc6f0`):
2. `FreeRun.record` lists every solve with `stage` ("level 0", "ambient j", "domain xK", "grid", "tolerance / 10"),
   `grid`, `status`, `value`; an unknown stage stops. A subclass adds the laminar measure and the fields to each entry
   and calls `solve` for the finer grids; `Layer`, `interpolate`.
3. Its failure texts "grid doubling to 25600 not met", "S still changes with the domain" and "the domain did not settle
   at level 0" are read.
4. It accepts an ambient change equal to the limit; the scorer requires less. An exact tie would be refused.

Logs:
5. The formats as committed, each ending in its summary line. A rephrased line stops the adapter. Inertial-side lines of
   the compare log are not part of a pair's number; "not settled" lines add neither a number nor a pass.
6. A check that covers equation types (manufactured, wall) stands for every wall flow of the model; the two transitional
   measures stand for the transitional rows; free-shear mixing checks at other r stand for the mixing rows.

## Not carried, not checked

- The judges' rulings on the solvers are not read: a pair a judge called NOT TESTABLE is "pass" if its log says so.
- SPEC side columns the solvers do not produce: rotation/curvature correction (F3), Wilcox's transpiration condition
  (F4), ambient sensitivity, profile errors. The tables print "none given".
- An inertial-frame solve that does not converge is left out, printed as "none given".
- The answers carry only `commit` and `script` as provenance; source hashes are checked by the adapter and stay in the
  records. The runner's own source is not hashed: run every machine from one commit.
- No row has gone through the runner. The solver tests use verification cases and are skipped in CI until the solvers
  are on the branch.
