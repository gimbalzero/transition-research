# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

No model is scored; no model S of a row case is printed or logged. This session owns all free-shear files.

Done
- Plan and equations sheet; second code `src/turbmom/b1d_second_free.py` (separate agent, from the sheets only).
- Merged `claude/b1d-solver-1d` (close-out, its MMS set); plans reconciled (limit 2e-4).
- Draft bug found and fixed: in round flows f(0) = 1 replaced the axis balance, leaving a momentum source on the axis
  (round wake 29 % of the peak flux, round jet 3 %). Also: retry no longer starts from a failed attempt; damped march
  as a third Newton attempt.
- Logs replayed: exact (8 flows pass), MMS (2 lines fail), MMS with limiters (17 fail).

Running: `turbmom_b1d_solver_free_spec.py`, then `turbmom_b1d_solver_free_compare.py` (caches `validation/*.cache.json`).

Next: `solver_verification_free.md` (table, failures, single coverage, not done), then report to the coordinator.

To note in the page
- Second code allows up to 102400 intervals (SPEC: 25600); the compare script counts those "not settled".
- Sheet: f(eta_e) = 0 is redundant with symmetry; neither code imposes it now.
- The coordinator's warm-up warning (zero-k solution in `b1d.py`): `b1d_free.py` has its own segregated warm-up and does
  not call `b1d.py`'s; no free-shear status is "laminar".
