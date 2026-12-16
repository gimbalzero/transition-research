# Verification replay: Result 115 at 2c0a897

Verifier replay at commit 2c0a897 on 2026-12-15/16. Packages pinned from `requirements-turbmom.txt` (python 3.13.18,
numpy 2.5.3, scipy 1.18.1, sympy 1.14.0); `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`; no cache and no
checkpoint from anyone else.

| Step | Command | Outcome |
|---|---|---|
| 1 | `python tools/verify_logs.py validation/turbmom_r115_defaults.py` | **OK** |
| 2 | `validation/turbmom_r115_rescore.py --jobs 4` via `tools/run_resumable.sh` (see below) | **OK**: regenerated log byte-identical to the committed `.log` (388 lines, 0 differing) |
| 3 | `pytest -q tests/test_r115_apg_clip.py tests/test_progress.py` | **OK**: 14 passed |

## Notes

- Step 1: in its no-argument mode the script compares the two committed dumps (`turbmom_r115_defaults_base.json`,
  `_head.json`). It does not re-solve the jobs, so this step reproduces the comparison, not the dumps.
- Step 2: the run used `tools/run_resumable.sh`, not `verify_logs.py`, because the container restarted several times
  during the run. Setup: a fresh detached worktree of 2c0a897, which contained no `turbmom_r115_rescore.ckpt/`, started
  with no checkpoint. The run took eight launches: one fresh, then seven resumes from its own checkpoint. The script's
  stdout went to a separate file that each launch truncated, so the final launch's stdout is the complete log. That
  file was compared with the committed `validation/turbmom_r115_rescore.log` using `verify_logs.norm`/`differing`
  (388 vs 388 lines, 0 differ beyond tolerance) and with `cmp` (byte-identical). The regenerated
  `turbmom_r115_rescore.json` equals the committed one once the per-job `sec` run times are dropped. The run reported
  270 jobs, none with an error or NOT TESTED.
- Restarts lost in-flight jobs. Their wall time still counts toward each job's 3 h budget, and the largest such count
  reached about 35 min. No job came near the budget, so no NOT TESTED artefact arose.
- No checkpoint, code or data was committed.
