# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

No model is scored; no model S of a row case is printed or logged. This session owns all free-shear files.

First round: `solver_verification_free.md` at f2ca837; the coordinator asked for a second round (six points; plan in
`solver_verification_plan.md`, "Free shear, second round").

Done in the second round
- Second code revised by its author agent (seeding opt-in, step limit, 25600 cap, any m).
- First code: march path (step halving, under-relaxed and step-capped stages, then Newton). Local-value measure tried and
  removed (plan, departure).
- `..._free_mms2.py`: finer grids (resolution only) and the partial-limiter set (8 lines fail: both jets, one wake S).

Running: final runs of spec, warm, compare, roundwake from the committed solver (scratchpad logs; copy into validation/).
Next: page, replay with `verify_logs.py --jobs 2` (never without --jobs while editing), report to the coordinator.
