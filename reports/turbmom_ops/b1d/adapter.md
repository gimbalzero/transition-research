# B1D: from the solvers to the scoring script

No benchmark row has been solved for a score with these tools. A mistaken test launch solved some real S-A and
k-omega rows once (run 110057307d49): no record was read; its run-list lines are in `runs.jsonl`, its files are sealed
(names and hashes in `accidental_run_110057307d49.sha256`). The judge's [final check](../judge/b1d_row_runner_final.md) of
commit 8071405 asked for the changes now in; its reading of them is pending. The first run and its publishing rules:
[launch1.md](launch1.md).

```
python tools/b1d_run_rows.py start --model sa kw sst --out DIR --wall-root R1 --free-root R2 --run-rows   # solves rows
python tools/b1d_adapter.py --records DIR/records --model sa kw sst --wall-root R1 --free-root R2 -o answers.json
python tools/b1d_publish.py answers.json --run DIR -o scores.md      # the only file that is ever quoted
```

**Quote only `scores.md`.** `tools/b1d_publish.py` runs the frozen scorer unchanged and puts in front of its tables the
models not shown and why, the held rows with their corrections, why each missing family is missing, the partial and
wall-only labels, released rows, rows solved more than once and the finer-grid labels; behind the tables stand every
grid's value and every publish call. The scorer's own output, the `.beside.md` and the `.notes.json` are never quoted.

**The publish step refuses:** notes that are not about that `answers.json`; answers made with another adapter or publish
step; a `--run` directory that is not the one the answers were made from or lacks a record; a part of a shown model, of
S-A or of k-omega running; S-A or k-omega without the other. Every call, refused or done, is appended to
`reports/turbmom_ops/b1d/publishes.jsonl` (`--publish-log`, an existing file), committed with the results and printed at
the end of the published file.

`R1`, `R2`: checkouts of the wall-flow and free-shear solver branches (the repository itself once both are merged). The
row files are always this checkout's.

## Version 1 of our rule

`--v1` (runner) and `--model v1` (adapter): see [v1_solver.md](v1_solver.md). Adding version 1 changed nothing written for
the reference models. A version 1 wall row whose `newton_correction` is above 1e-5 is held: left out of the answers
and listed in `.beside.md`; a converged wall solve without the field is refused.

## Frozen rows are solved only with the permission of the launch

`start`, `shard` and `part` (version 1 and free shear included) refuse any row whose inputs are those of a frozen row,
recognised by content (`frozen_inputs.json`), unless a permission file is on the machine. It lies outside every
checkout (`~/.b1d_scored_run.json`, or the path in `B1D_SCORED_RUN`), is never committed, and is given at launch:

```
{"repo": "<absolute path of the runner checkout>", "commit": "<its HEAD>", "models": ["sa", "kw"],
 "out": ["<absolute path of each output directory>"]}
```

It does not work for another checkout, commit, model or directory. **Calling a solver's `run_case` (or `FreeRun`)
directly on a frozen row is forbidden: no code stops it.** To try the real commands off the rows use
`python tools/b1d_offrow_run.py DIR`, which works in a copy with other rows and stops if one of them is frozen.

## Runner

`tools/b1d_run_rows.py`: S-A, k-omega 2006, SST; 95 cases (82 wall-bounded, 6 transitional, 7 free shear, the two
reported rows included) by 3 models, 285 parts. `start` launches at most 4 processes through `tools/run_resumable.sh`,
one thread each. A part's record is written whole or not at all and is not solved again. A part that fails leaves no
record and its shard ends "exit 1": read the shard's log; the same `start` command then launches that shard again under a
new log name (`....a2.log`). No log is deleted or overwritten. Every command that solves rows needs `--run-rows`. `start` takes the
reference models by name (`--model sa kw`); there is no default, so no model is solved unasked.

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

**Running parts, by model.** A part holds a lock on `DIR/running/<part>.lock` and a second one outside the directory,
named by the run's id (`/tmp/b1d-running-<id>-<model>.lock`), so that a moved or copied directory hides nothing on that
machine; the system drops both when the process ends, killed or not. A model with a part running is **left out of the
document whole**. Every reference model not in the document is named at the top: "still running", "not finished" (some
wanted row has neither a record nor a named fault) or "left out by choice". `merge` notes the models running in its
source directories (`running_elsewhere.json`) and they stay out until a later merge finds them finished. A part running
on another machine that was not merged from is not seen.

**Failed check solves** are recorded with the row (`failed_checks`) and listed in the published file. A wall record
without the list is refused.
The runner also refuses a part in whose record a solver noted a machine fault as a failed solve. The solvers let only
named numerical failures become statuses.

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

## The first run: S-A and k-omega on the wall flows

Every box of [launch1.md](launch1.md) is ticked first. `RUNNER` is the commit whose diff the judge has read; `SOLVER` is
the judged wall solver commit that holds all 25 wall logs made with its `b1d.py` and `b1d_rows_map.py`. One processor
class, the pinned packages, one thread a process.

**On every machine**, from a clean clone:

```
RUNNER=<full hash>
SOLVER=<full hash>
git fetch origin
git checkout --detach $RUNNER
git worktree add --detach ../b1d-wall $SOLVER
python3 -m pip install -q -r requirements-turbmom.txt
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -c "import sys; sys.path.insert(0, 'tools'); import b1d_adapter as A; A.read_logs('../b1d-wall'); print('wall logs read')"
sha256sum tools/b1d_score.py                      # 64b34a73...
grep -c . reports/turbmom_ops/b1d/runs.jsonl       # 52: the accidental run's lines and no others
cat reports/turbmom_ops/b1d/held_rulings.json     # no ruling
```

If the log line does not print "wall logs read", stop. Then put the permission file in place (above).

**Solve**, one line a machine (one machine: leave out `--machine`, and there is nothing to merge):

```
python3 tools/b1d_run_rows.py start --model sa kw --wall-only --machine 1/2 --jobs 4 --out ../b1d-run/m1 --wall-root ../b1d-wall --repeat-of 110057307d49 --reason "solved by accident before the scored run" --run-rows
python3 tools/b1d_run_rows.py start --model sa kw --wall-only --machine 2/2 --jobs 4 --out ../b1d-run/m2 --wall-root ../b1d-wall --repeat-of 110057307d49 --reason "solved by accident before the scored run" --run-rows
```

`--repeat-of` and `--reason` declare that some of these rows were solved once before, by accident; the published file
lists them as solved more than once and says so at the top.

- **Progress:** `tail -n 3 ../b1d-run/m1/shard*.log`. A shard is finished when its log ends `DONE exit 0`;
  `DONE exit 1`: a part failed, and the lines above say which and why.
- **After a restart or a failed part:** the same `start` command again. It repeats no finished solve.
- **Note the run id** that `start` prints first. Keep the run directory where it is.

**Put together, on one machine** (first copy `m2`'s `records` and `runs.jsonl` to the same paths there), adapt, have the
judge rule any held row from the blind file, then publish:

```
python3 tools/b1d_run_rows.py merge --out ../b1d-run/all ../b1d-run/m1 ../b1d-run/m2
python3 tools/b1d_adapter.py --records ../b1d-run/all/records --model sa kw --wall-only --wall-root ../b1d-wall -o ../b1d-run/answers.json
python3 tools/b1d_publish.py ../b1d-run/answers.json --run ../b1d-run/all -o ../b1d-run/scores.md
```

(One machine: `../b1d-run/m1` in place of `../b1d-run/all`.) Kept and committed for the audit: the records, both run
lists, the shard logs, `answers.json` with its notes and blind file, `publishes.jsonl`, `scores.md`, the rulings and the
two commit hashes.

SST follows with the same solver and runner files (`--model sst`; on a fresh `--out`).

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

Split: with SST, the fourth process of each machine holds its share of the curved-channel SST cases.

## Labels and side values beside the answers

SPEC section 4's grids to 3200 and their labels (`finer_grids`), and the curved channel's value with the plain gap mean
(`gap_mean`, or `gap_mean_failed`), are kept in the row records. The adapter prints them to `answers.json.beside.md`,
never into the answers. Wall: from `run_case(..., beside=)`; Delta U+ rows also carry and print the label of the
difference. Free shear: from the solver's own record.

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

**Sink flow, a second reason to hold.** Where a case's records list failed check solves and H and Re_theta were accepted
on different grids, both rows are held ("ambient solves of an earlier pass not in the correction test"): the wall solver
can miss a solve in that test. The judge may rule either way.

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
scaled residual or Newton step does not meet it.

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
are Python's `repr` ("b1d constants" is read too) of the constants the solver imports from `b1d.py`; they must equal those of the `b1d.py` in the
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

## Committed logs and unfinished starts

Logs without the solver tag, or made with another solver file, are refused. No start may end "unconverged" for a failed
iteration below 25600 intervals (SPEC section 4 step 3): the runner writes no record of one and the adapter refuses it.

## Assumptions about the solvers

Wall (`b1d.py`, `b1d_rows_map.py`, `39a2ce0`):
1. `cases(path)`, `run_case(case, rows, model, beside=)`, `records(..., inertial=True)`, `limits`, `quantity_key`. Its
   records are the scorer's start format without status words, so the scorer's cross-check of status words is empty
   there. It leaves out `gap_mean` silently when that solve fails; the runner records `gap_mean_failed`.

Free shear (`b1d_free.py`, `2ffc6a8`):
2. `FreeRun(...).run()`, `refine()`, `raw()`: `status`, `why`, `ambient_sequence`, `domain_sequence`, `pair`,
   `value_tight`, `finer_grids`, `solves` (each with `stage`, `grid`, `status`, `value`, `residual`,
   `scaled_residual`). The runner refuses a converged solve without both residuals.
3. `raw()` has no laminar measure: it is taken from the run's last layer (`layer.measure(U)`), which is the accepted
   grid whenever the start is accepted and decides nothing otherwise.
4. Its failure texts "grid doubling to 25600 not met", "S still changes with the domain" and "... the domain did not
   settle at level 0" are read. Failed check solves are listed by the runner from `raw()["solves"]`, as stage and the
   grid checked, with any grid whose domain did not settle at level 0. Only the last pass's grid solves form a pair.
5. It accepts an ambient change equal to the limit; the scorer requires less. An exact tie would be refused.
6. The free-shear judge's conditions B to E (`../judge/b1d_solver_free_final.md`) are not checked by these tools.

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
- The S-error log of free shear is only checked to exist and to carry the solver tag.
- A ruled FAIL line is matched by flow, model, set and quantity, not by its numbers.
- No row has gone through the runner. The solver tests use verification cases; those of free shear are skipped where
  its solver is not checked out.
