# First scored run: S-A and k-ω 2006 on the wall flows

Written before any row was solved for a score. Source: the judge's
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

## Tick list at launch

- [x] The judge has passed the final wall solver commit: 39a2ce0, `b1d.py` 1c3d2128… ([report](../judge/b1d_solver_wall_final.md)).
- [ ] All 25 wall logs carry the hashes of the final `b1d.py` and `b1d_rows_map.py` (and `b1d_second.py` where used), `read_logs`
      accepts them unedited, and the judge has read them.
- [ ] `start` takes a model choice; the runner file is final for free shear too; its diff from 8071405 has been read by the judge.
- [ ] Main's SPEC is merged; the scorer's sha256 is unchanged (64b34a73…).
- [ ] `runs.jsonl` and `held_rulings.json` are empty.
- [ ] Clean checkout, pinned packages, one processor class, `OMP_NUM_THREADS=1`.
- [ ] The exact commands are committed (`adapter.md`), wall only, S-A and k-ω only.

## Kept for the audit

All records, both run lists, the shard logs, `answers.json` with its notes and blind file, `scores.md`, the rulings, the two
commit hashes, and the run directory where it was.
