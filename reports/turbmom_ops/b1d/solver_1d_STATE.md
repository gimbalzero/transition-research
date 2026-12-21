# B1D 1-D solver: state

## HANDOVER (2026-12-21)

**Built (wall-bounded).** `src/turbmom/b1d.py` (one finite-volume Newton solver, every wall flow, S-A, k-omega, SST),
`src/turbmom/b1d_rows_map.py` (rows to cases; no row has been solved), `tests/test_turbmom_b1d.py`.
Equations: `solver_equations.md`. Verification cases (none is a row): `solver_cases.json`. Tolerances fixed before the
first run: `solver_verification_plan.md`. Table of results: `solver_verification.md`.

**No model has been scored.** No row was solved and nothing was compared with a centre or band. The row mapping reads
a centre only for the starting friction velocity and the step-2 limit, as SPEC section 4 names.

**Wall-bounded checks done**: every case and model passes (a), (b) and (c) except SST on the curved channel
(`solver_verification.md`).

**Transitional rows: checked** (`turbmom_b1d_solver_f5t.py`, verification cases that are not rows); mapped in
`b1d_rows_map.py` (`cases(.../rows_f7_f5t.json)`); no row solved.

**Next: free shear** (`src/turbmom/b1d_free.py`, `b1d_second.py` has no free-shear part).
- Done: (a) constant eddy viscosity, all 7 flows (`turbmom_b1d_solver_free_exact.py`).
- Missing: manufactured solutions, second code, the SPEC sequence run through (FreeRun / two_starts never exercised).
- The pseudo-time mass is the streamwise velocity (marching downstream); with unit mass the jet grows without bound.
  A segregated warm-up precedes Newton for k-omega and SST. S-A converges from its start on the cases tried; k-omega too;
  SST does not on the two jets and mixing r = 0: the march cycles, omega spikes at the front, where SST produces omega
  from the strain alone (alpha S^2) while k is at its ambient value.
- While drafting, S values of free-shear ROW cases were printed to the screen (jets and wakes have no parameter that
  would make a non-row case). They were not compared with any centre or band, are in no committed file, and nothing was
  chosen by them. The measured ranges are in `rows_f7_f5t.md` section 5, which this session has read. Check (c) for jets
  and wakes therefore needs a rule from the coordinator: print differences only, or compare at a fixed ambient level.

## Items for the coordinator
1. **Frozen row input looks wrong.** `rows_f7_f5t.json`, `rough_channel.dU_trans.grit.Retau180.kplus15`:
   `k_s_over_delta` = 0.145, but `k_s_plus` = 13.05 at `Re_tau` = 180 gives 0.0725 (0.145 belongs to k+ = 30, k_s+ =
   26.1). `data/rough_wall_transitional/dns_points.dat` has the k+ = 15 line at Re_tau 180. The other five rows are
   consistent. Not changed; this row waits.
2. **SST on the curved channel does not converge** on the verification case (R = 5), in either code. Likely cause
   (analysis, not proven): where the limiter is active on the concave side, mu_t = rho a1 k / W and
   S/W = (|dw/dr| + w/r)/(|dw/dr| - w/r), so the shear stress falls as |dw/dr| grows: the problem loses ellipticity.
   The real curved rows may end "unconverged" for SST.
3. **Choices where SPEC is silent** (made in `solver_equations.md`; please confirm or overrule before scoring):
   supersonic energy equation as SU2 (no k diffusion, no 2/3 rho k); starting omega below the height where nu_t = nu
   is raised to 6 nu / (beta d^2); starting friction velocity of the rotating channel's half domain is the rms of the two
   walls; the layer thickness in the sink-flow start is 10 theta from the reference Re_theta.

## Not done
- Side columns: S-A rotation/curvature correction on F3; Wilcox's mass-transfer omega condition on injection.
- S-A rough-wall Robin condition and the rough omega conditions have no manufactured solution (second code only).

## Solver notes (for whoever resumes)
- k-omega and SST solve phi = omega^(-1/2). Momentum in the warm-up is Picard: where a stress limiter is active the
  Newton matrix is near singular.
- The SST limiter switch can make Newton cycle; the step is damped then.
- A background run started with `nohup` inside a tool call is killed when the call ends: use the tool's background mode.
