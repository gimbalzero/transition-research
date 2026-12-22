# B1D 1-D solver: verification (SPEC section 8)

Solver at commit 6b620d6, after the judge's findings (`../judge/b1d_solver_wall_gate1.md`). Logs:
`validation/turbmom_b1d_solver_{laminar,mms,compare,status,f5t,sinkfloor}.log` and `turbmom_b1d_sweep_*.log`. Plans,
committed before the runs they govern: [`solver_verification_plan.md`](solver_verification_plan.md) and
[`solver_sweep_plan.md`](solver_sweep_plan.md). **Correction (2026-12-22):** sweep case `rough_pipe` 2 (r/k 15, Re_D 1013911) is the row `rough_pipe.lambda.rk15.logRe6.006`. It was solved with all three models, both starts and both codes; only states and code differences were printed, and nothing was compared with the target. No other wall-bounded or transitional row has been solved. Draft code did
solve free-shear row cases, unverified and unscored (see "Exposure"). No model has been scored.

## Off-row sweep against the second code
19 flows, 12 cases each, every model, each start (and the smooth and rough solve of a roughness function) judged
separately: same state, every output within 0.1 %. Statuses come from the scorer's own functions.

| flow | passed | failed | second code not settled |
|---|---|---|---|
| annulus | 72 | 0 | 0 |
| channel | 72 | 0 | 0 |
| compressible_channel | 72 | 0 | 0 |
| compressible_pipe | 72 | 0 | 0 |
| couette | 70 | 0 | 2 |
| cp_cheng | 72 | 0 | 0 |
| cp_cpqs | 72 | 0 | 0 |
| cp_flowrate | 72 | 0 | 0 |
| cp_kkh | 72 | 0 | 0 |
| curved_channel | 66 | 0 | 6 |
| injection | 72 | 0 | 0 |
| open_channel | 72 | 0 | 0 |
| pipe | 72 | 0 | 0 |
| rotating_channel | 72 | 0 | 0 |
| rotating_pipe | 72 | 0 | 0 |
| rough_channel | 216 | 0 | 0 |
| rough_pipe | 52 | 0 | 20 |
| rough_trans | 216 | 0 | 0 |
| sink | 70 | 0 | 2 |
| **total** | **1626** | **0** | **30** |

Not settled in the second code (its own change under refinement is 2e-4 or more, or it did not converge): rough pipe
(mostly low r/k), curved channel SST (cases 2, 3, 8), Couette SST (case 11), sink SST (case 0). The first code is
turbulent in all of them; those values are **single-code**. No pair of starts differed.

The judge's cases now give the turbulent answers: k-omega channel at Re_tau 120, 160, 200; Couette at Re_c 3060.0072;
SST rough pipe at r/k 14, 16, 18 (lambda 0.02276, 0.02271, 0.02266); rough channel with a smooth solve reported
laminar. They are permanent tests (`tests/test_turbmom_b1d.py`).

## Checks on the verification cases
(a) laminar exact solution: largest error in units of 0.01 % (pass <= 1). (c) second code: largest difference in units
of 0.1 % (pass <= 1). Status: SPEC section 4 on the verification case, at the plan's 0.02 % grid limit.

| flow (verification case) | (a) laminar | (c) S-A | (c) k-omega | (c) SST | status |
|---|---|---|---|---|---|
| channel | 0.05 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent from both starts |
| pipe | 0.09 PASS | 0.06 PASS | 0.04 PASS | 0.04 PASS | turbulent from both starts |
| pipe_high | 0.23 PASS | 0.05 PASS | 0.05 PASS | 0.04 PASS | turbulent from both starts |
| open_channel | 0.03 PASS | 0.03 PASS | 0.02 PASS | 0.06 PASS | turbulent from both starts |
| couette | 0.00 PASS | 0.04 PASS | 0.03 PASS | 0.02 PASS | turbulent from both starts |
| annulus | 0.19 PASS | 0.03 PASS | 0.06 PASS | 0.06 PASS | turbulent from both starts |
| cp_kkh | 0.00 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent from both starts |
| cp_flowrate | 0.08 PASS | 0.04 PASS | 0.03 PASS | 0.03 PASS | turbulent from both starts |
| cp_cpqs | 0.00 PASS | 0.04 PASS | 0.03 PASS | 0.03 PASS | turbulent from both starts |
| cp_cheng | 0.01 PASS | 0.05 PASS | 0.03 PASS | 0.03 PASS | turbulent from both starts |
| rotating_channel | 0.03 PASS | 0.03 PASS | 0.02 PASS | 0.06 PASS | turbulent from both starts |
| rotating_pipe | 0.08 PASS | 0.06 PASS | 0.04 PASS | 0.03 PASS | turbulent from both starts |
| curved_channel | 0.31 PASS | 0.04 PASS | 0.02 PASS | not settled | sst: unconverged |
| injection | 0.00 PASS | 0.06 PASS | 0.05 PASS | 0.05 PASS | turbulent from both starts |
| rough_pipe | 0.18 PASS | 0.04 PASS | 0.01 PASS | 0.02 PASS | turbulent from both starts |
| rough_channel | 0.00 PASS | 0.06 PASS | 0.01 PASS | 0.00 PASS | turbulent from both starts |
| compressible_channel | 0.05 PASS | 0.02 PASS | 0.03 PASS | 0.04 PASS | turbulent from both starts |
| compressible_pipe | 0.11 PASS | 0.02 PASS | 0.01 PASS | 0.01 PASS | turbulent from both starts |
| sink | 0.26 PASS | 0.03 PASS | 0.02 PASS | 0.02 PASS | turbulent from both starts |
| rotating_channel (inertial side) | 0.15 PASS | 0.02 PASS | 0.05 PASS | 0.03 PASS | turbulent from both starts |
| rotating_pipe (inertial side) | 0.08 PASS | 0.02 PASS | 0.04 PASS | 0.04 PASS | turbulent from both starts |

(b) Manufactured solutions: every entry passes (observed order 1.8 or better, error below 0.1 % at n = 800), now with
omega itself as the unknown on rough walls. Transitional-roughness measures (`_f5t`): all pass.

## What failed or is open
- **SST on the curved channel, R = 5, Re_b 30000: not fixed.** It converges on 200 and 400 intervals and the two agree
  within 0.1 %, so it passes SPEC's two-grid test at 0.1 % (the sweep counts it as turbulent). On 800 intervals and
  finer the iteration does not converge and the concave-wall C_f moves by about 2 %. At the checks' 0.02 % limit it is
  "unconverged" after doubling to 25600. **A verdict on two coarse grids can therefore be wrong where finer grids
  fail**; that is a property of SPEC step 2 as written, not only of this case. The loss-of-ellipticity explanation given
  here earlier is withdrawn (judge, finding 7); no limiter was smoothed.
- An unconverged case is expensive: each start takes about 25 to 40 minutes to reach 25600 intervals.
- The ambient sequence of the sink flow is still settled on the coarsest grid only (judge, finding 4).
- The inertial-frame side values are not returned by `run_case` (finding 11).
- `turbmom_b1d_solver_free_exact.py` (free shear, not mine to change now) does not run to the end at this commit.

## What the judge's findings were and what changed
1. False laminar (k-omega): cause confirmed: the first step of the segregated warm-up took mu_t/mu from 18 to 1e-21.
   Replaced for every flow and model by physical time marching from the SPEC start, then Newton; where Newton does not
   converge (many nodes on a limiter switch) the march is run to the tolerance.
2. Rough channel: the records hold the smooth and the rough solve separately; the scorer judges each.
3. SST rough pipe: two causes. The unknown omega^(-1/2) admitted a spurious state next to the wall, and the
   convergence test measured an update against the field's maximum, so omega running to 1e24 at one node passed as
   converged. Rough walls now solve for omega itself; positive unknowns are measured against their local value.
4. An exception is a status with its reason; a failed grid is never one of the two compared; "cannot run" exists for
   the sink ambient sequence; only quantities that rows score decide their doubling.
5. A failed coarse grid no longer ends the doubling (`KEEP_DOUBLING_AFTER_FAILURE`; owner to confirm).
6. `run_case` returns the raw records of `scoring.md`, without status words. There is one set of status rules, the
   scorer's.

## Solver changes and the sink floor
**Sink omega floor** (`SINK_OMEGA_FLOOR = 1e-7 U_e/L`, sink flow only; numerical). `_sinkfloor` log, verification case:
k-omega is turbulent for every floor from none to 1e-3 (values within 1e-5 relative). **For SST the floor decides the
status**: unconverged with none, mixed (one quantity or start) at 1e-9 and 1e-8, turbulent from 1e-7 to 1e-3 with the
same values. It belongs in SPEC, with this table beside each SST sink row (judge, finding 8).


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

## Not done
- Side columns: S-A rotation/curvature correction on F3; Wilcox mass-transfer omega condition on injection.
- Free shear is with a separate session.
- The k-omega rough branch for k_s+ <= 5 is in no check that isolates it (sweep cases reach k_s+ near 4.5 with the
  second code agreeing).
- The long checks were not run through `tools/run_resumable.sh` (their scripts have no checkpoint).
