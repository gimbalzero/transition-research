# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

No model is scored; no model S of a row case is printed or logged.

- Done: plan and equations sheet (`solver_verification_plan.md`, `solver_equations_free.md`), commit 9cfe416.
- Done: manufactured solutions, two sets, both replayed by `verify_logs.py`: `..._free_mms.py` (close-out session,
  merged; 3 fail) and `..._free_mms_limiters.py` (this branch; 22 fail). Constant-eddy-viscosity check: 8 flows pass.
- Done: merged `claude/b1d-solver-1d` and reconciled the two plans (limit now 2e-4). This session owns all free-shear
  files.
- Running: second code `src/turbmom/b1d_second_free.py` (separate agent, from the two sheets only).
- First run of the SPEC section 4 procedure (`turbmom_b1d_solver_free_spec.py`, at 1e-3; its log is stale, the script
  is now at 2e-4): many cases unconverged. Found: the
  draft's level-0 domain loop can run away (round wake S-A: 156 half-widths on 400 cells), and at fixed widths 6, 12, 24
  that solution stretches to fill the domain. Cause (model or numerics) not yet settled: compare with the second code.
- Fixed in `b1d_free.py`: a failed Newton attempt no longer seeds the retry.
- Scratch only, not adopted: face-based eddy viscosity (more accurate, far less stable).
