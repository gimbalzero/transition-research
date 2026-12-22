# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

No model is scored; no model S of a row case is printed or logged. This session owns all free-shear files.

Done: both rounds; `solver_verification_free.md` rewritten for the second; logs from the final solver committed.
Replayed by `verify_logs.py`: exact, mms, mms_limiters, mms2, mmsfine (all OK).

Not finished: replay of spec, compare, roundwake, warm
(`python3 tools/verify_logs.py --jobs 4 validation/turbmom_b1d_solver_free_{spec,compare,roundwake,warm}.py`,
B1D_WORKERS=1, about 2 h).

Open for the coordinator / judge: round-wake k-omega (no solution in either code from m = 0.75 up); the manufactured
k-omega failures with the limiter switching; what a failed level-0 or ambient solve on the base grid should do.
