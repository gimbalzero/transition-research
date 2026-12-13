# Line C hand-over (updated 2026-12-13 about 13:05 UTC; branch claude/fp-c-blind-battery)

Authoritative state. `REPORT.md` is the summary, `NOTES_C.md` the full record.

## Done (all pushed)
- Freezes LOOPC1 (7204dbd), LOOPC2-C7 (dcd430d); scripts and unopened data (2731dfb). None edited.
- `c_predict.py` rerun as frozen in a fresh container: K4 PASS; `c_tables.json` and log pushed at 3903f4b before any
  stress was read.
- `c_score.py` run unchanged (545e132): verdicts in `c_score.log`, `NOTES_C.md`, `REPORT.md`. 4 of 17 rows pass
  (HOM12a, HOM12c, HOM26a C, HOM26a L); no flow passes as a whole. No script bug found.
- LOOPC1 part B: `c1_particles.py` run unchanged, verdict DISCREPANCY (1a2fe57); diagnosed as weight degeneracy of
  the frozen particle method (`c1_ess_diagnostic.py`, log). Not evidence against LOOP12; not a confirmation either.

## Open
- LOOPC1 part A (clean-checkout replay by a subagent, criterion A): running at the time of writing in a scratchpad
  clone (lost with the container). If no `replay_report.md` is in this directory, part A has NOT been done: rerun it
  as in `LOOPC1_FREEZE.md` (fresh clone, `fp16_sbend_predict.py` then `fp17_sbend_compare.py`, compare table to 1e-6
  and the fp17 verdict line and four errors as printed), store the report verbatim as `replay_report.md`.
- Next tests (none frozen): LOOPC1b (particles with resampling by energy); a paper derivation of the replacement
  rate for turbulence not formed by shear, tested blind on HOM04/06/07; finer direction grid for HOM24/25 (K3).

## Pitfalls
- Run the 4-process jobs one after another (4 cores).
- The HOM26b data file's entry state has `u2^2 > u3^2`; check the original paper before reading much into case b.
