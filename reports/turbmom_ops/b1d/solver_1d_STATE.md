# B1D 1-D solver: state

## HANDOVER (2026-12-21)

**Built (wall-bounded).** `src/turbmom/b1d.py` (one finite-volume Newton solver, every wall flow, S-A, k-omega, SST),
`src/turbmom/b1d_rows_map.py` (rows to cases; no row has been solved), `tests/test_turbmom_b1d.py`.
Equations: `solver_equations.md`. Verification cases (none is a row): `solver_cases.json`. Tolerances fixed before the
first run: `solver_verification_plan.md`. Table of results: `solver_verification.md`.

**No model has been scored.** No wall-bounded or transitional row was solved and nothing was compared with a centre or band. The row mapping reads
a centre only for the starting friction velocity and the step-2 limit, as SPEC section 4 names.

**Wall-bounded checks done**: every case and model passes (a), (b) and (c) except SST on the curved channel
(`solver_verification.md`).

**Transitional rows: checked** (`turbmom_b1d_solver_f5t.py`, verification cases that are not rows); mapped in
`b1d_rows_map.py` (`cases(.../rows_f7_f5t.json)`); no row solved.

**Closed.** Free shear is with a separate session (branch `claude/b1d-solver-free`); what this session saw is in
`solver_verification.md`, "Exposure". No wall-bounded or transitional row has been solved; draft code did solve
free-shear row cases, unverified and unscored.

## Items for the coordinator
1. **SST on the curved channel does not converge** on the verification case (R = 5), in either code. Likely cause
   (analysis, not proven): where the limiter is active on the concave side, mu_t = rho a1 k / W and
   S/W = (|dw/dr| + w/r)/(|dw/dr| - w/r), so the shear stress falls as |dw/dr| grows: the problem loses ellipticity.
   The real curved rows may end "unconverged" for SST.
2. **Choices where SPEC is silent**, with alternatives: `solver_equations.md` section 8.

## Not done
- Side columns: S-A rotation/curvature correction on F3; Wilcox's mass-transfer omega condition on injection.
- S-A rough-wall Robin condition and the rough omega conditions have no manufactured solution (second code only).

## Solver notes (for whoever resumes)
- k-omega and SST solve phi = omega^(-1/2). Momentum in the warm-up is Picard: where a stress limiter is active the
  Newton matrix is near singular.
- The SST limiter switch can make Newton cycle; the step is damped then.
- A background run started with `nohup` inside a tool call is killed when the call ends: use the tool's background mode.
