# First scored run: S-A and k-ω 2006 on the wall flows

Written before any row was solved for a score; the accident below came after. Source: the judge's
[final check of the row runner](../judge/b1d_row_runner_final.md), questions 2 and 4. [SPEC.md](SPEC.md) governs.

## Rules of publishing (fixed before launch)

1. S-A and k-ω 2006 are published **once, together**, when every wall row of both has a record or a named machine fault.
2. SST follows with the same solver and runner files. If the solver file changes in between, all three columns are solved
   again and the first run stays in the record as such.
3. Held rows (SPEC section 4, step 3) are ruled by the judge from the blind file before `scores.md` is made.
   A sink record with a failed check whose H and Re_θ are accepted on different grids is held too: there the solver can
   lose an earlier ambient solve from the correction test (same report, finding 1).
4. The headline of the two models is provisional: which families count may change when SST joins. It is labelled "wall flows
   only, two models".
5. Nobody quotes a number from a record or a log before the published file exists.

## Rows solved by accident before launch (2026-12-22, 11:46 to 11:47 UTC)

The row-runner session tested its last commit (b29afa2, 8fa7cb4; wall solver 39a2ce0) in a scratch clone. The script that puts
off-row cases in place of the frozen rows crashed, the next command did not depend on its success, and `start --model sa kw
--wall-only --run-rows` ran on the frozen rows until the session stopped it.

- Run id 110057307d49. Per model 12 parts written and 2 more started, by that session's list: channel Re186, 547, 934, 2004, 4179; pipe
  Re496 to 12055; superpipe 4af, 8f, 11f, 14f, 21f; open channel Re541. File names and sha256:
  `accidental_run_110057307d49.sha256` (comes with the row runner's branch).
- Displayed afterwards, by that session's statement: the run id and four process ids; the record files' names; the last line of four
  shard logs (three "... written", one source line of a numerical warning); later process command lines, counts, `git status`,
  and times, models, row ids and field names from the run list. The judge cannot confirm the statement.
- Access: that session only. It states that no value was displayed or opened. The coordinator read its commands: after the
  launch it listed the records and showed the last line of each shard log, which by the runner's code holds only "written" or
  "FAILED" (or a warning). The outputs themselves were not checked.
- **Ruling** ([judge](../judge/b1d_solved_before_launch.md)): the scored run may go ahead with limits. Its lines go unedited into `runs.jsonl`, and the official run
  is declared as a repeat of it. The accidental run is kept unopened, never scored, merged or used to fill a gap. A judge compares
  it once with the official records after `scores.md` is committed; **the official run stands whatever that shows**. A difference
  is reported; a changed status, or a difference above the step-2 limit, makes those rows "pending" until the cause is found
  without targets.
- After the accident, solver, row map, scorer, limits and rows change only for a cause shown without these rows, judged and
  declared. Runner changes may not touch solves, grids, tolerances, limits, statuses or the choice of rows.
- These rows may not be called first solved in the official run, nor the run blind.

## Tick list at launch

- [x] `part` refuses frozen rows, recognised by content, without a permission given on the machine that names commit, models and
      output directory and does not work in a clone (3527e1b, [judge](../judge/b1d_row_runner_lastdiff.md)). Calling the solver directly on a frozen
      row is forbidden: no code stops it.
- [x] The judge has passed the final wall solver commit: 39a2ce0, `b1d.py` 1c3d2128… ([report](../judge/b1d_solver_wall_final.md)).
- [x] All 25 wall logs carry the hashes of the final `b1d.py` and `b1d_rows_map.py` (and `b1d_second.py` where used), `read_logs`
      accepts them unedited, and the judge has read them (97c94d4, [final report](../judge/b1d_wall_logs_final.md)).
- [x] `start` takes a model choice; the runner file is final for free shear too; its diff from 8071405 has been read by the judge
      (frozen with limits at 3527e1b).
- [x] Launch commit fixed: the merge of main (with this page), 3527e1b and 97c94d4, pushed before the start; its tool files are identical to
      3527e1b; nothing is committed in that checkout until the run has ended. `--wall-root` is a separate checkout of 97c94d4.
- [x] `publishes.jsonl` is empty; the official run is started with `--repeat-of 110057307d49` and the reason.
- [x] The permission file is written last and removed when the run has ended.
- [x] Before publishing: official records exist for the four parts the accident left unended (S-A Superpipe 8f and 11f, k-ω pipe
      Re1972 and open channel Re541), and every sink record with failed checks has been read by hand.
- [x] Main's SPEC is merged; the scorer's sha256 is unchanged (64b34a73…).
- [x] `runs.jsonl` holds only the accidental run's lines; `held_rulings.json` is empty.
- [x] Clean checkout, pinned packages, one processor class, `OMP_NUM_THREADS=1`.
- [x] The exact commands are committed (`adapter.md`), wall only, S-A and k-ω only; one machine, so without `--machine`.

## Limits accepted before launch (judge's last diff, findings 1 to 5)

1. The lock compares inputs exactly: a row file re-saved with rounded numbers would get past it. The launch uses the committed
   row files only, and test runs use `offrow_rows.json`.
2. A permission file left behind stays valid for the same checkout, commit, models and directory, and `part` called on a finished
   part solves it again. So the file is removed at the end, and `part` is not called by hand.
3. The four unended accidental parts would count as machine faults if the official run never started them: ticked off above.
4. The sink hold misses a record whose H is accepted and whose Re_θ never is: read by hand, above.
5. The permission does not tell wall from free-shear rows: the commands say `--wall-only`.

## To state with the scores (judge on the 25 wall logs)

From the judge's reports, [part 1](../judge/b1d_wall_logs_part1.md) and [final](../judge/b1d_wall_logs_final.md):

- Rough pipe, k-ω: the sweep did not compare 5 of its 11 cases, those around the r/k 15 row, because the second code had not settled
  there. `validation/turbmom_b1d_solver_rpfine.log` does, on finer grids: all agree within 0.02% (SST 0.031%). The adapter does not read it.
- Later, for SST on the curved channel: the second code did not settle in 3 of 12 sweep cases, nor either code in the compare case, all at Re_b 20,000 to 30,000; the
  adapter does not show this. A pair accepted at 200/400 intervals is not enough alone.
- Annulus, radius ratio 0.99: just outside the sweep (it ends at 0.98). The judge's solves at 0.985 and 0.995 agree within 0.034%
  (S-A, k-ω; SST not tried).
- Rotating flows: the sweep has one rotation rate per flow, and the scored frame gives identical answers at every rate tried.

## Kept for the audit

All records, both run lists, the shard logs, `answers.json` with its notes and blind file, `scores.md`, the rulings, the two
commit hashes, and the run directory where it was.
