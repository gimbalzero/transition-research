# B1D 1-D solver: state

## HANDOVER (2026-12-22): judge's findings fixed; see `solver_verification.md`

Solver 6b620d6: off-row sweep 1626 passed, 0 failed, 30 without a second-code value; section 8 checks rerun. Owner to
confirm: a failed grid does not end the doubling. The paragraphs below are the earlier state.

**Built (wall-bounded).** `src/turbmom/b1d.py` (one finite-volume Newton solver, every wall flow, S-A, k-omega, SST),
`src/turbmom/b1d_rows_map.py` (rows to cases; one row was solved by the sweep, see the correction below), `tests/test_turbmom_b1d.py`.
Equations: `solver_equations.md`. Verification cases (none is a row): `solver_cases.json`. Tolerances fixed before the
first run: `solver_verification_plan.md`. Table of results: `solver_verification.md`.

**No model has been scored.** **Correction (2026-12-22):** sweep case `rough_pipe` 2 (r/k 15, Re_D 1013911) is the row `rough_pipe.lambda.rk15.logRe6.006`. It was solved with all three models, both starts and both codes; only states and code differences were printed, and nothing was compared with the target. No other wall-bounded or transitional row was solved. The row mapping reads
a centre only for the starting friction velocity and the step-2 limit, as SPEC section 4 names.

**Wall-bounded checks done**: every case and model passes (a), (b) and (c) except SST on the curved channel
(`solver_verification.md`).

**Transitional rows: checked** (`turbmom_b1d_solver_f5t.py`, verification cases that are not rows); mapped in
`b1d_rows_map.py` (`cases(.../rows_f7_f5t.json)`); no row solved.

**Closed.** Free shear is with a separate session (branch `claude/b1d-solver-free`); what this session saw is in
`solver_verification.md`, "Exposure". No wall-bounded or transitional row has been solved except the one sweep case named above; draft code did solve
free-shear row cases, unverified and unscored.

## Items for the coordinator
1. **SST on the curved channel (R = 5) is not fixed**: it converges on 200 and 400 intervals, which agree within 0.1 %,
   and not on 800 and finer (concave C_f moves about 2 %). SPEC's two-grid test therefore passes a case that finer
   grids do not support. Details: `solver_verification.md`.
2. **Choices where SPEC is silent**, with alternatives: `solver_equations.md` section 8.

## Not done
- Side columns: S-A rotation/curvature correction on F3; Wilcox's mass-transfer omega condition on injection.
- k-omega rough omega branch for k_s+ <= 5: no manufactured solution and no verification case reaches it.

## Solver notes (for whoever resumes)
- k-omega and SST solve phi = omega^(-1/2). Momentum in the warm-up is Picard: where a stress limiter is active the
  Newton matrix is near singular.
- The SST limiter switch can make Newton cycle; the step is damped then.
- A background run started with `nohup` inside a tool call is killed when the call ends: use the tool's background mode.
