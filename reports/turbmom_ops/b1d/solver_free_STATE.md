# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

No model is scored; no model S of a row case is printed or logged. This session owns all free-shear files.

Done
- Plan and equations sheet; second code `src/turbmom/b1d_second_free.py` (separate agent, from the sheets only).
- Merged `claude/b1d-solver-1d` (close-out, its MMS set); plans reconciled (limit 2e-4).
- Draft bug found and fixed: in round flows f(0) = 1 replaced the axis balance, leaving a momentum source on the axis
  (round wake 29 % of the peak flux, round jet 3 %). Also: retry no longer starts from a failed attempt; damped march
  as a third Newton attempt.
- Logs replayed: exact (8 flows pass), MMS (2 lines fail), MMS with limiters (17 fail).

- `solver_verification_free.md` written; SPEC and compare logs committed (62 agree, 0 disagree, 34 not compared).

Running: replay of those two logs by `verify_logs.py`. Then: report to the coordinator, stop.

Open, not this session's to decide: whether round-wake k-omega is a model property; the first code's k-omega iteration.
