# B1D 1-D solver: verification (SPEC section 8)

Logs: `validation/turbmom_b1d_solver_{laminar,mms,compare,status,f5t,free_exact}.log`. Plan and tolerances, committed before the first
run: [`solver_verification_plan.md`](solver_verification_plan.md). No row has been solved; no model has been scored.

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
Not covered by (b): the S-A rough-wall condition and the rough-wall omega conditions, and the sink outer edge.

## Transitional roughness (the two measures of the six rows)
Verification cases `solver_cases_f5t.json` (not rows): centre-line and bulk Delta U+. (a) laminar PASS; (c) all three
models agree with the second code (largest 0.07 in units of 0.1 %) PASS; two starts give one turbulent answer. The
equations are those of the rough channel above; one of the six rows has a doubtful input (`solver_1d_STATE.md`).

## Free shear: NOT verified
| check | state |
|---|---|
| (a) constant eddy viscosity, momentum equation, all 7 flows | PASS (largest 0.76 in units of 0.01 %) |
| (b) manufactured solutions of the turbulence equations | not done |
| (c) second code | not done (none written) |
| SPEC sequence (ambient levels, domain, grid doubling, two starts) | coded, never run through on any case |

Do not run or score F7 with `b1d_free.py` yet. SST does not converge on the two jets and mixing r = 0.

## What failed or is open
- **SST on the curved channel does not converge** (verification case R = 5), in either code. Probable cause, an analysis
  and not a proof: where the limiter is active on the concave side, mu_t = rho a1 k / W and the shear stress falls as
  |dw/dr| grows, so the problem loses ellipticity. The second code found the max(a1 omega, W F2) kink responsible.
  Real curved rows may end "unconverged" for SST.
- Found and fixed during the checks: the second code solved the curved channel turbulence equations with the planar
  operator (the equations sheet did not say m = 1 in that line; it does now). The first code needed a floor on omega in the
  sink free stream (1e-7 U_e/L, numerical; results move by about 1e-6 between 1e-7 and 1e-3) and a domain-doubling
  check continued from the converged solution rather than started afresh.

## Single-code
- Curved channel with SST: no settled value in either code.
- The domain-doubling check of the sink flow and the status rules of SPEC section 4 are in the first code only.

## Not done
- Side columns: S-A rotation/curvature correction on F3; Wilcox mass-transfer omega condition on injection.
