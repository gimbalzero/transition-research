# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

No model is scored; no model S of a row case is printed or logged.

- Done: plan and equations sheet (`solver_verification_plan.md`, `solver_equations_free.md`), commit 9cfe416.
- Done: manufactured solutions (`turbmom_b1d_solver_free_mms.py` + log), commit 7098dcc. 22 lines fail the committed
  criterion.
- Running: second code `src/turbmom/b1d_second_free.py` (separate agent, from the two sheets only).
- First run of the SPEC section 4 procedure (`turbmom_b1d_solver_free_spec.py`): many cases unconverged. Found: the
  draft's level-0 domain loop can run away (round wake S-A: 156 half-widths on 400 cells), and at fixed widths 6, 12, 24
  that solution stretches to fill the domain. Cause (model or numerics) not yet settled: compare with the second code.
- Fixed in `b1d_free.py`: a failed Newton attempt no longer seeds the retry.
- Scratch only, not adopted: face-based eddy viscosity (more accurate, far less stable).
