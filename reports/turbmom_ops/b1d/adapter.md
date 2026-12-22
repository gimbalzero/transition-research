# B1D: from the solvers to the scoring script

No benchmark row has been solved with these tools. Not judged.

```
python tools/b1d_run_rows.py start --out DIR --wall-root R1 --free-root R2 --run-rows     # solves the rows
python tools/b1d_adapter.py --records DIR/records --model sa kw sst --wall-root R1 --free-root R2 -o answers.json
python tools/b1d_publish.py answers.json -o scores.md        # the only file that is ever quoted
```

**Quote only `scores.md`.** `tools/b1d_publish.py` runs the frozen scorer unchanged and puts in front of its tables the
held rows with their corrections, why each missing family is missing, the partial and wall-only labels, released rows,
rows solved more than once and the finer-grid labels; every grid's value follows the tables. The scorer's own output, the
`.beside.md` and the `.notes.json` are never quoted. The publish step refuses notes that are not about that
`answers.json`.

`R1`, `R2`: checkouts of the wall-flow and free-shear solver branches (the repository itself once both are merged). The
row files are always this checkout's.

## Version 1 of our rule

`--v1` (runner) and `--model v1` (adapter): see [v1_solver.md](v1_solver.md). Adding version 1 changed nothing written for
the reference models. A version 1 wall row whose `newton_correction` is above 1e-5 is held: left out of the answers
and listed in `.beside.md`; a converged wall solve without the field is refused.

## Runner

`tools/b1d_run_rows.py`: S-A, k-omega 2006, SST; 95 cases (82 wall-bounded, 6 transitional, 7 free shear, the two
reported rows included) by 3 models, 285 parts. `start` launches at most 4 processes through `tools/run_resumable.sh`,
one thread each. A part's record is written whole or not at all and is not solved again. A part that fails leaves no
record and its shard ends "exit 1": read the shard's log; the same `start` command then launches that shard again under a
new log name (`....a2.log`). No log is deleted or overwritten. Every command that solves rows needs `--run-rows`.

**Sources.** A part is solved only if the solver's files, the row map and the runner are those of their checkout's HEAD
commit; their hashes are in the record, and the adapter refuses a record whose files differ from the ones it reads or from
the commit named. **Records are not locked to the adapter.** The answers name the adapter's and the publish step's hashes
(both committed files), and the publish step refuses answers made with others: a changed adapter or publish step needs new
answers, never a new solve.

**Run list.** Every record carries start and end time, machine (processor and a hash of the host name) and attempt
number. Each start, end and failure is appended to `DIR/runs.jsonl` and to `reports/turbmom_ops/b1d/runs.jsonl`, which is
committed with the results. `--ledger` must name an existing file: an empty name or a missing file is refused. Rows the list shows as solved under another `--out` (or whose record was deleted) are solved
again only with `--repeat-of <that run's id> --reason "..."`, and the published file then shows both. The answers carry
each record's hash.

**Machine faults (SPEC section 4).** A full disk, an I/O error, a memory error or a damaged saved solve ends the part
with `MachineFault`: no record (a damaged saved file is removed). Fault and repeat are in the run list. Until the repeat
the adapter leaves the row out and the published file names it "not run: machine fault"; a start that never ended
(a killed process) counts the same.

**Running parts, by model.** A part holds a lock on `DIR/running/<part>.lock` while it works (the system drops it when
the process ends, killed or not). A model with a part running is **left out of the document whole**, whatever `--model`
names, and the published file says "<column>: still running, not shown" at the top; the others are published if every one
of their scored rows has a record or a named fault. The publish step refuses answers that show a model running again.
`merge` notes the models running in its source directories (`running_elsewhere.json`) and the adapter leaves them out
until a later merge finds them finished. A part running on another machine that was not merged from is not seen.

**Failed check solves** are recorded with the row (`failed_checks`) and listed in the published file. A wall record
without the list is refused.
The runner also refuses a part in whose record a solver noted such an error as a failed solve. An `OSError` or
`MemoryError` that a solver catches outside `solve` and records without naming it would not be seen: both solver
sessions are changing their catch-all.

**Wall rows alone.** `start --wall-only`, then the adapter with `--wall-only`: free-shear rows read "not run", their logs
are not read, and free-shear records in the directory are refused.

**Saved solves.** Every solve of the wall solver is kept in `DIR/solves/` as it finishes (a wrapper round the solver's
`solve`; the solver is unchanged), so a part cut off by a restart repeats none of them. They are deleted once the part's
record is written. A changed solver source starts a new directory. Each saved file carries its own hash. Free-shear
parts are saved whole only.

**Curved-channel SST.** With `--jobs` above 1 the last shard takes SST on the curved channel and nothing else, so all
other parts finish without it. With one process these parts come last.

**Several machines.** `start --machine m/M` takes this machine's share; shares do not overlap. Afterwards
`merge --out ALL DIR1 DIR2 ...` copies the records together and refuses two different files of one name or records of
one solver made with different sources; the adapter refuses any record whose sources are not those in `R1`/`R2`. Use
one processor class: some results here differ by machine class (`../nightly_drift.md`).

## Wall-only run: the commands

**Do not start until** (a) the judge's difference check has passed the runner and adapter, and (b) one commit of
`claude/b1d-solver-1d` gives `newton_correction`, `newton_shift` and `failed_checks`, tags its logs as above and goes on
past a failed check solve (SPEC section 4 step 3). At `2064aae` it does none of these. Both checks below must print something; if either prints nothing,
stop.

Two machines, each with at least 4 free cores. Choose the two commits once and use the same ones on both machines, and
the same processor class. `RUNNER` is the commit the judge's difference check names; `SOLVER` is the solver commit
of (b).

**On every machine** (from a clone of the repository; both values are filled in by whoever starts the first machine):

```
RUNNER=<full hash of the runner commit the judge passed>
SOLVER=<full hash of the solver commit>   # git rev-parse origin/claude/b1d-solver-1d, once (a) and (b) hold
git fetch origin claude/b1d-row-runner claude/b1d-solver-1d
git checkout --detach $RUNNER
git worktree add --detach ../b1d-wall $SOLVER
python3 -m pip install -q -r requirements-turbmom.txt

grep -n "newton_correction" ../b1d-wall/src/turbmom/b1d_rows_map.py                  # check 1
head -1 ../b1d-wall/validation/turbmom_b1d_solver_mms.log | grep "b1d_rows_map.py sha256:"   # check 2
```

**Machine 1:**

```
python3 tools/b1d_run_rows.py start --wall-only --machine 1/2 --jobs 4 --out ../b1d-run/m1 --wall-root ../b1d-wall --run-rows
```

**Machine 2:**

```
python3 tools/b1d_run_rows.py start --wall-only --machine 2/2 --jobs 4 --out ../b1d-run/m2 --wall-root ../b1d-wall --run-rows
```

- **Progress:** `tail -n 3 ../b1d-run/m1/shard*.log` (on machine 2, `m2`). A shard is finished when its log ends
  `DONE exit 0`. `DONE exit 1`: a part failed; the lines above say which and why.
- **After a restart, a stopped machine or a failed part:** run the same `start` command again. It answers `alive`,
  `resume`, `fresh` or `finished` for each shard and repeats no finished solve.
- **Note the run id** that `start` prints first.
- **The fourth shard** holds the curved-channel SST cases, whose run time has no known bound. Shards 1 to 3 finish
  without it.

**Put together, on one machine** (first copy `../b1d-run/m2/records` and `../b1d-run/m2/runs.jsonl` from machine 2 to the
same paths there):

```
python3 tools/b1d_run_rows.py merge --out ../b1d-run/all ../b1d-run/m1 ../b1d-run/m2
python3 tools/b1d_adapter.py --records ../b1d-run/all/records --model sa kw sst --wall-only --wall-root ../b1d-wall -o ../b1d-run/answers.json
python3 tools/b1d_publish.py ../b1d-run/answers.json -o ../b1d-run/scores.md
```

Commit with the results: `reports/turbmom_ops/b1d/runs.jsonl`, the records, `answers.json`, its notes file and
`scores.md`.

The adapter wants every wall row of each model named. While the fourth shards still run, the SST column is left out
and the other two can be published.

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

Split: on each machine the fourth process holds its share of the five curved-channel SST cases, one after another, so
with 2 machines they are shared 3 and 2. More machines shorten that wait; nothing shortens the longest single part.

```
python tools/b1d_run_rows.py start --machine 1/2 --out D1 --wall-root R1 --free-root R2 --run-rows    # machine 1
python tools/b1d_run_rows.py start --machine 2/2 --out D2 ...                                         # machine 2
python tools/b1d_run_rows.py merge --out ALL D1 D2
```

## Labels and side values beside the answers

SPEC section 4's grids to 3200 and their labels (`finer_grids`), and the curved channel's value with the plain gap mean
(`gap_mean`, or `gap_mean_failed`), are kept in the row records. The adapter prints them to `answers.json.beside.md`,
never into the answers. Wall: from `run_case(..., beside=)`; Delta U+ rows also carry and print the label of the
difference. Free shear: from the solver's own record. A free-shear start that fails step 3 has no finer grids (the solver
stops there); it is "unconverged" anyway.

## Adapter

`tools/b1d_adapter.py` stops, and writes nothing, on: a scored row without a record; two records for one row; an unknown
or malformed record; a record solved with another input, centre or band than the frozen row has, or with other solver
sources than those in `R1`/`R2`; an unfinished procedure (any "iteration_converged: false" below 25600 intervals
included: SPEC section 4 step 3); a solver status that differs from the scorer's reading of the
numbers; a missing, cut or unreadable log; answers the frozen scorer refuses. For the reference models it also refuses:
a wall record without `finer_grids` for each start that can run (and for the difference on Delta U+ rows); a curved record with neither `gap_mean` nor `gap_mean_failed`; a free-shear record without residuals, solver
status, or finer grids for an accepted start.

**Held rows (SPEC section 4 step 3).** A wall record gives `newton_correction` per solve (the "newton" measure of the
solver's residual script) and `newton_shift`, the change of the row's quantity from one full correction in units of the
step-2 limit (non-finite is written "inf"). Either one missing or null is refused whenever anything in the record shows a
converged solve. A row above 1e-5 is **held**, whatever its status: no score for its family. The frozen scorer has no
such word, so the adapter leaves the row out of the answers and the published file names it, with no value of it shown.

The rule covers every wall row, version 1's included.

**The judge's blind file.** While rows are held the adapter writes `answers.json.held_blind.json`: row, flow, model,
record sha256, corrections, shifts, grids, iteration flags, failed checks, attempts and labels; no value, centre, band or
error. Only listed fields are copied and **no text of a solver**: a failed check solve or attempt is given as solve,
start, grid and a kind from a fixed list ("tighter tolerance", "doubled domain", "level 0", "ambient",
"ruled unconverged", "grid", "other").

**Release.** `reports/turbmom_ops/b1d/held_rulings.json` holds the judge's rulings, one per held solve:

```
{"rulings": [{"row": "...", "model": "sa", "solve": "main", "record_sha256": "...",
              "ruling": "accept", "report": "reports/turbmom_ops/judge/<report>.md"}]}
```

"accept" scores the recorded value; "unconverged" makes the solve's starts unconverged. SPEC leaves no choice: "accept"
for a shift below 0.1, else "unconverged"; a ruling that says otherwise is refused. A ruling whose hash is not that
of the record, about a solve that is not held, or naming a report that is not in the repository is refused. A row stays
held until every held solve of it has a ruling. No code is edited to release a row.

**Free shear** has no held state: the solver's own criterion applies and the runner refuses a "converged" solve whose
scaled residual or Newton step does not meet it. **The wall solver does not give `newton_correction` yet** (`2064aae`),
so the runner writes no wall record until it does.

| Field of the answers | Where it comes from |
|---|---|
| start and row status words | the scorer's own `start_state` and `row_state` on the raw numbers |
| `second_code`, `single_code` | largest difference over the pair's lines in the compare, f5t and off-row sweep logs; single-code if a case group of the flow has no compared line |
| `section8.laminar` | the laminar and f5t logs (free shear: the exact log), per flow |
| `section8.manufactured` | wall flows: every line of that model in the manufactured log. Free shear: the table below |
| `reference`, `cal_key` | the model |
| `wilcox_rough_condition` | k-omega and SST |
| `side.inertial_frame` | rotating channel and pipe: a third solve, first start |

## Free shear: the tag of a log

Line 1 ends `[solver src/turbmom/b1d_free.py sha256:<hex>; b1d.py constants BSTAR=<repr> CB1=<repr> CB2=<repr>
SIG=<repr> SW2=<repr> BE2=<repr> AL2=<repr>]` (the compare log also names `src/turbmom/b1d_second_free.py`). The values
are Python's `repr` of the constants the solver imports from `b1d.py`; they must equal those of the `b1d.py` in the
checkout read. The hash of `b1d.py` is not asked for. Records are still locked to both files.

## Free shear: which manufactured log counts

The judge's table and list (`../judge/b1d_solver_free_diffcheck.md` section 7):

| Model | smooth fields | "low" | "high" | "partial" |
|---|---|---|---|---|
| S-A | `mms` | `mms_limiters` | | |
| k-omega 2006 | `mms` | `mms3` | `mms3` | `mms3` |
| SST | `mms` | `mms_limiters` | `mms3` | |

Older lines of a set counted elsewhere are read and not counted; `mms2` is not read. A set with no line for a flow and
model is "not done" (the mixing cases stand together). The 21 FAIL lines the report names (flow, model, set, quantity;
`FREE_RULED_FAILS`) bar no row and are listed as FAIL in the published file. **Any other FAIL line, or a listed one in a
block that did not converge, gives "not run".** The report's condition: the k-omega lines of the plane jet, round jet and
plane wake count as ruled only once a committed log shows the error in S. The adapter looks for
`validation/turbmom_b1d_solver_free_serr.log`, tagged like the others; **it does not exist yet**, so those k-omega rows
read "not run" today. It does not read the log's numbers.

## Committed logs

The logs at wall `e624b66` and free `f5bc6f0` showed every wall check passing with a second code for all three models
(SST curved channel: from the sweep only). Logs without the solver tag are refused; the regenerated ones have not been
read here.

## Unfinished starts

SPEC section 4 step 3 says a check solve that fails to iterate gives no accepted pair, and the start's whole procedure
is repeated on the next grid. So no start may end "unconverged" for a failed iteration below 25600 intervals: the runner writes no record of one and the
adapter refuses it. The solvers at `2064aae` and `83867c2` still end such a start at the coarse grid, in the level-0,
ambient, domain and tighter-tolerance solves; those parts fail until the solvers change.

## Assumptions about the solvers

Wall (`b1d.py`, `b1d_rows_map.py`, `f6be728`):
1. `cases(path)`, `run_case(case, rows, model, beside=)`, `records(..., inertial=True)`, `limits`, `quantity_key`. Its
   records are the scorer's start format without status words, so the scorer's cross-check of status words is empty
   there. It leaves out `gap_mean` silently when that solve fails; the runner records `gap_mean_failed`.

Free shear (`b1d_free.py`, `c6b4cb2`):
2. `FreeRun(...).run()`, `refine()`, `raw()`: `status`, `why`, `ambient_sequence`, `domain_sequence`, `pair`,
   `value_tight`, `finer_grids`, `solves` (each with `stage`, `grid`, `status`, `value`, `residual`,
   `scaled_residual`). The runner refuses a converged solve without both residuals.
3. `raw()` has no laminar measure: it is taken from the run's last layer (`layer.measure(U)`), which is the accepted
   grid whenever the start is accepted and decides nothing otherwise.
4. Its failure texts "grid doubling to 25600 not met", "S still changes with the domain" and "the domain did not settle
   at level 0" are read.
5. It accepts an ambient change equal to the limit; the scorer requires less. An exact tie would be refused.
6. k-omega on free shear is not upheld by its audit until its convergence test is fixed; nothing here checks that.

Logs:
7. The formats as committed, each ending in its summary line. A rephrased line stops the adapter. Inertial-side lines of
   the compare log are not part of a pair's number; "not settled" lines add neither a number nor a pass.
8. A check that covers equation types (manufactured, wall) stands for every wall flow of the model; the two transitional
   measures stand for the transitional rows; free-shear mixing checks at other r stand for the mixing rows.

## Not carried, not checked

- The judges' rulings on the solvers are not read: a pair a judge called NOT TESTABLE is "pass" if its log says so.
- SPEC side columns the solvers do not produce: rotation/curvature correction (F3), Wilcox's transpiration condition
  (F4), ambient sensitivity, profile errors. The tables print "none given".
- An inertial-frame solve that does not converge is left out, printed as "none given".
- The run list is as good as the clones that hold it: a machine whose list is not copied back, or an edited list, hides a
  repeat. The published file names every record that is not in the list.
- A free-shear start that fails a level-0, ambient or domain solve on its base grid, or whose tighter solve fails, is
  refused as unfinished until the solver goes on as SPEC section 4 step 3 now says (`83867c2` does not yet).
- The S-error log of free shear is only checked to exist and to carry the solver tag.
- A ruled FAIL line is matched by flow, model, set and quantity, not by its numbers.
- No row has gone through the runner. The solver tests use verification cases and are skipped in CI until the solvers
  are on the branch.
