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
  Re496 to 12055; superpipe 4af, 8f, 11f, 14f, 21f; open channel Re541. File names and sha256: to be added.
- Access: that session only. It states that no value was displayed or opened. The coordinator read its commands: after the
  launch it listed the records and showed the last line of each shard log, which by the runner's code holds only "written" or
  "FAILED". The outputs themselves were not checked.
- **Ruling** ([judge](../judge/b1d_solved_before_launch.md)): the scored run may go ahead with limits. Its lines go unedited into `runs.jsonl`, and the official run
  is declared as a repeat of it. The accidental run is kept unopened, never scored, merged or used to fill a gap. A judge compares
  it once with the official records after `scores.md` is committed; **the official run stands whatever that shows**. A difference
  is reported; a changed status, or a difference above the step-2 limit, makes those rows "pending" until the cause is found
  without targets.
- After the accident, solver, row map, scorer, limits and rows change only for a cause shown without these rows, judged and
  declared. Runner changes may not touch solves, grids, tolerances, limits, statuses or the choice of rows.
- These rows may not be called first solved in the official run, nor the run blind.

## Tick list at launch

- [ ] `part` refuses frozen rows, recognised by content, without a permission given on the machine that names commit, models and
      output directory and does not work in a clone; shown in a committed test whose diff the judge has read. Calling the
      solver directly on a frozen row is forbidden: no code stops it.

- [x] The judge has passed the final wall solver commit: 39a2ce0, `b1d.py` 1c3d2128… ([report](../judge/b1d_solver_wall_final.md)).
- [ ] All 25 wall logs carry the hashes of the final `b1d.py` and `b1d_rows_map.py` (and `b1d_second.py` where used), `read_logs`
      accepts them unedited, and the judge has read them.
- [ ] `start` takes a model choice; the runner file is final for free shear too; its diff from 8071405 has been read by the judge.
- [ ] Main's SPEC is merged; the scorer's sha256 is unchanged (64b34a73…).
- [ ] `runs.jsonl` holds only the accidental run's lines; `held_rulings.json` is empty.
- [ ] Clean checkout, pinned packages, one processor class, `OMP_NUM_THREADS=1`.
- [ ] The exact commands are committed (`adapter.md`), wall only, S-A and k-ω only.

## Kept for the audit

All records, both run lists, the shard logs, `answers.json` with its notes and blind file, `scores.md`, the rulings, the two
commit hashes, and the run directory where it was.
