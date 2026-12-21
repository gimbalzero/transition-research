# B1D 1-D solver: verification (SPEC section 8)

Logs: `validation/turbmom_b1d_solver_{laminar,mms,compare,status,f5t,free_exact}.log`. Plan and tolerances, committed before the first
run: [`solver_verification_plan.md`](solver_verification_plan.md). No wall-bounded or transitional row has been solved. Draft code did solve free-shear row cases, unverified and
unscored (see "Exposure"). No model has been scored.

(a) laminar exact solution: largest error in units of 0.01 % (pass <= 1). (c) second code: largest difference in units
of 0.1 % (pass <= 1). Status: the grid-doubling and two-start rules of SPEC section 4 on the verification case.

| flow (verification case) | (a) laminar | (c) S-A | (c) k-omega | (c) SST | status of the case |
|---|---|---|---|---|---|
| channel | 0.05 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent, one answer (all three) |
| pipe | 0.09 PASS | 0.06 PASS | 0.05 PASS | 0.05 PASS | turbulent, one answer (all three) |
| pipe_high | 0.23 PASS | 0.02 PASS | 0.06 PASS | 0.06 PASS | turbulent, one answer (all three) |
| open_channel | 0.03 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent, one answer (all three) |
| couette | 0.00 PASS | 0.04 PASS | 0.04 PASS | 0.03 PASS | turbulent, one answer (all three) |
| annulus | 0.19 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent, one answer (all three) |
| cp_kkh | 0.00 PASS | 0.03 PASS | 0.03 PASS | 0.03 PASS | turbulent, one answer (all three) |
| cp_flowrate | 0.08 PASS | 0.04 PASS | 0.03 PASS | 0.03 PASS | turbulent, one answer (all three) |
| cp_cpqs | 0.00 PASS | 0.04 PASS | 0.04 PASS | 0.04 PASS | turbulent, one answer (all three) |
| cp_cheng | 0.01 PASS | 0.05 PASS | 0.04 PASS | 0.04 PASS | turbulent, one answer (all three) |
| rotating_channel | 0.03 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent, one answer (all three) |
| rotating_pipe | 0.08 PASS | 0.06 PASS | 0.05 PASS | 0.04 PASS | turbulent, one answer (all three) |
| curved_channel | 0.31 PASS | 0.04 PASS | 0.03 PASS | not settled | sst: unconverged |
| injection | 0.00 PASS | 0.02 PASS | 0.02 PASS | 0.02 PASS | turbulent, one answer (all three) |
| rough_pipe | 0.18 PASS | 0.04 PASS | 0.02 PASS | 0.00 PASS | turbulent, one answer (all three) |
| rough_channel | 0.00 PASS | 0.06 PASS | 0.02 PASS | 0.03 PASS | turbulent, one answer (all three) |
| compressible_channel | 0.05 PASS | 0.02 PASS | 0.02 PASS | 0.02 PASS | turbulent, one answer (all three) |
| compressible_pipe | 0.11 PASS | 0.02 PASS | 0.05 PASS | 0.05 PASS | turbulent, one answer (all three) |
| sink | 0.26 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent, one answer (all three) |
| rotating_channel (inertial side) | 0.15 PASS | 0.02 PASS | 0.06 PASS | 0.05 PASS | turbulent, one answer (all three) |
| rotating_pipe (inertial side) | 0.08 PASS | 0.02 PASS | 0.05 PASS | 0.05 PASS | turbulent, one answer (all three) |

## (b) Manufactured solutions
Observed order 2.00 or better and error below 0.1 % at n = 800 for every unknown, every model: planar, cylindrical,
on a pipe axis, azimuthal momentum, transpiration, compressible (planar and cylindrical), similarity (sink) terms.
Rough walls (added after the first run, test side only, no solver change): the S-A Robin condition and both omega
conditions, planar and cylindrical, orders 1.94 or better, with k_s+ from 8 to 30 at the walls (SST: both branches of
its S_R; k-omega: only the branch above k_s+ = 5, the other is in neither (b) nor (c)).
Not covered by (b): the sink outer edge.

## Transitional roughness (the two measures of the six rows)
Verification cases `solver_cases_f5t.json` (not rows): centre-line and bulk Delta U+. (a) laminar PASS; (c) all three
models agree with the second code (largest 0.07 in units of 0.1 %) PASS; two starts give one turbulent answer. The equations
are those of the rough channel above.

## Free shear: not part of this report
Handed to a separate session (branch `claude/b1d-solver-free`). Left here: the constant-eddy-viscosity check (passes for
the seven row flows) and a manufactured-solution check of this draft solver (`turbmom_b1d_solver_free_mms.log`: 3
round-jet entries miss the committed tolerance). Do not score F7 with `b1d_free.py`. At commit 6385aad
`turbmom_b1d_solver_free_exact.py` no longer runs to the end: the verification flow `mixing_r03` added to the solver
has no domain width in that script.

## Exposure (free shear)
The draft `b1d_free.py`, uncommitted on top of cc83a68 and first committed at 972977a, printed S to the session's screen:
- plane jet, round jet, plane wake, mixing r = 0 and r = 0.6, each with S-A, k-omega and SST: n = 200 intervals, half
  width 0.6 (wakes 6), first start, no ambient sequence. SST on the two jets and on r = 0 were unconverged iterates.
- plane jet, SST: further unconverged iterates at n = 200 while march steps were tried.
- Round wake and mixing r = 0.9: never solved with a model.
- The constant-viscosity check printed S (not a model's) for all seven flows until 864f0a9.
No S is in any committed file from a model. The session had read the measured ranges (`rows_f7_f5t.md` section 5). No
setting that remains in the code was chosen by these values: the march-step caps tried while looking at SST iterates were
all discarded.

## Solver changes made after the first run of the checks
All committed logs were produced after these changes, and are replayed at the close-out commit.
1. **Sink omega floor** (`SINK_OMEGA_FLOOR = 1e-7 U_e/L`, sink flow only). Without it the doubled-domain check of SPEC
   section 4 fails: omega falls without bound in the free stream and phi = omega^(-1/2) grows until the solve fails.
   Measured through the full procedure (`turbmom_b1d_solver_sinkfloor.log`, verification case):
   - k-omega: turbulent for every floor from none to 1e-3; Re_theta and H differ from the 1e-7 values by less than 1e-8
     relative up to 1e-5, and by 1e-6 at 1e-3.
   - SST: **the floor decides the status.** Unconverged with no floor, 1e-9 and 1e-8; turbulent from 1e-7 to 1e-3, with
     the same values (1e-6 relative). The chosen 1e-7 is next to the edge, so a sink row could end differently.
2. **Sink iteration cap** raised from 600 to 3000, and the **doubled domain** now continues from the converged solution
   (a fresh solve on the wide domain fell to the laminar solution).

## Curved channel: the operator clarification
- Before: the curved-channel line of `solver_equations.md` section 6 read "r (R-1/2)..(R+1/2), both walls, velocity `w`",
  without "m=1"; section 1 defined the cylindrical operator.
- Code changed: the second code only (its turbulence equations were planar there; momentum was cylindrical). The first
  code did not change. The annulus line was made explicit too; no code changed for it.
- Difference between the codes (units of 0.1 %, convex / concave), before -> after: S-A 1.32 / 1.93 -> 0.04 / 0.04;
  k-omega 2.04 / 2.33 -> 0.03 / 0.03. SST: not settled in either code before or after.

## What failed or is open
- **SST on the curved channel is unconverged in both codes** (verification case R = 5). No limiter was smoothed in
  either code; the second code's author tried a smoothed maximum on a scratch copy as a diagnostic, not used anywhere.
  Probable cause, an analysis
  and not a proof: where the limiter is active on the concave side, mu_t = rho a1 k / W and the shear stress falls as
  |dw/dr| grows, so the problem loses ellipticity. The second code found the max(a1 omega, W F2) kink responsible.
  Real curved rows may end "unconverged" for SST.

## Single-code
- Curved channel with SST: no settled value in either code.
- The domain-doubling check of the sink flow and the status rules of SPEC section 4 are in the first code only.

## Not done
- Side columns: S-A rotation/curvature correction on F3; Wilcox mass-transfer omega condition on injection.
