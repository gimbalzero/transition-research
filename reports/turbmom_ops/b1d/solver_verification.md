# B1D 1-D solver: verification (SPEC section 8)

Solver files: `src/turbmom/b1d.py`, `b1d_rows_map.py` and `b1d_second.py` as of commit 39a2ce0 (upheld by the judge). Each
solver log names the file hashes on its first line. Judge reports: `../judge/b1d_solver_wall_gate1.md`, `gate2.md`. Logs:
`validation/turbmom_b1d_solver_*.log` and `turbmom_b1d_sweep_*.log`. Plans, committed before the runs they govern:
[`solver_verification_plan.md`](solver_verification_plan.md), [`solver_sweep_plan.md`](solver_sweep_plan.md). Status and
grid rules: SPEC section 4; choices where SPEC is silent: [`solver_equations.md`](solver_equations.md) sections 8 to 10.

**Correction (2026-12-22):** sweep case `rough_pipe` 2 (r/k 15, Re_D 1013911) is the row
`rough_pipe.lambda.rk15.logRe6.006`. It was solved with all three models, both starts and both codes; only states and code
differences were printed, and nothing was compared with the target. The sweep no longer solves it. The verification runs
solved no other wall-bounded or transitional row and scored nothing.

## Off-row sweep against the second code
19 flows, up to 12 cases each, every model, each start (and the smooth and rough solve of a roughness function) judged
separately: same state, every output within 0.1 %. Statuses come from the scorer's own functions.

| flow | passed | failed | second code not settled |
|---|---|---|---|
| annulus, channel, compressible_channel, compressible_pipe, couette, cp_cheng, cp_cpqs, cp_flowrate, cp_kkh | 72 each | 0 | 0 |
| injection, open_channel, pipe, rotating_channel, rotating_pipe | 72 each | 0 | 0 |
| sink (three scripts) | 72 | 0 | 0 |
| rough_channel, rough_trans | 216 each | 0 | 0 |
| curved_channel | 66 | 0 | 6 |
| rough_pipe | 52 | 0 | 14 |
| **total** | **1630** | **0** | **20** |

Not settled in the second code (its own change under refinement is 2e-4 or more, or it did not converge):
- curved channel, SST, cases 1, 3 and 8 (R 3.5, 7 and 27; Re_b 20000 to 27000). The first code is turbulent in all of
  them; those values are **single-code**.
- rough pipe, k-omega and SST, on the sweep's mesh. `_rpfine` compares the second code, refined to 1280 elements, on
  these 12 cases: all pass.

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

(b) Manufactured solutions: every entry passes (observed order 1.8 or better, error below 0.1 % at n = 800), with omega
itself as the unknown on rough walls. Transitional-roughness measures (`_f5t`): all pass.

(d) Accepted states, node by node (`_residual`, `_residual_rt8`; off-row): 740 states, none with a Newton correction above
1e-5 (largest 4.2e-7). `_central` shows why the correction is taken with central differences: a one-sided derivative on a
limiter switch reports up to 2.7e-4 where the central one reports 1.6e-7.

## What failed or is open
- **SST on the curved channel.** On the verification case (R 5, Re_b 30000) it is unconverged: 200 and 400 intervals
  agree within 0.1 %, finer grids fail. Whether 800 intervals converges depends on the path taken to it (the judge got it
  to converge). `_curved` takes every curved case to at least 3200 intervals: no failed or moved grid for S-A or k-omega;
  SST has "finer grid failed" at R 3.5, 5, 7 and 27, and the R 5 concave side of the verification case has no accepted
  pair. So **a verdict on two coarse grids can be wrong where finer grids fail**, and the finer-grid label in SPEC section
  4 is what shows it. The loss-of-ellipticity explanation given earlier is withdrawn (judge, finding 7).
- **Curved-channel values** moved by -0.09 % (S-A) and -0.20 % (k-omega) when the bulk velocity became the r-weighted
  mean (`_curved_bulk`). The plain gap mean is still printed as `gap_mean`.
- An unconverged case is expensive: it is taken to 25600 intervals.
- The inertial-frame side values are not returned by `run_case` (judge, finding 11).
- A held test limit for sink records whose H and Re_theta are accepted on different grids: `solver_equations.md` section 10.

## What the judge's findings changed
1. False laminar (k-omega): the first step of the segregated warm-up took mu_t/mu from 18 to 1e-21. Replaced for every
   flow and model by physical time marching from the SPEC start, then Newton.
2. Rough channel: the records hold the smooth and the rough solve separately; the scorer judges each.
3. SST rough pipe: the unknown omega^(-1/2) admitted a spurious state next to the wall, and the convergence test measured
   an update against the field's maximum. Rough walls now solve for omega itself; positive unknowns are measured against
   their local value.
4. An exception is a status with its reason; a failed grid is never one of the two compared; a check solve that fails to
   iterate gives no accepted pair on that grid and the doubling goes on (SPEC section 4).
5. `run_case` returns the raw records of `scoring.md`, without status words; the status rules are the scorer's.
6. Held rows (Newton correction above 1e-5), finer grids with their labels, and failed checks are recorded per row.

## Sink floor
**Sink omega floor** (`SINK_OMEGA_FLOOR = 1e-7 U_e/L`, sink flow only; numerical; in both codes). `_sinkfloor` log,
verification case: k-omega is turbulent for every floor from none to 1e-3. **For SST the floor decides the status**,
turbulent from 1e-7 to 1e-3 with the same values, and not below that:
- no floor: unconverged. Start 1 has no accepted pair for H or Re_theta (the doubled domain fails to iterate, up to 25600
  intervals); start 2 is accepted on 800 and 1600 intervals.
- floors 1e-9 and 1e-8: mixed. **Re_theta is not converged from either start** (the doubled domain fails to iterate at
  1600, 6400 and 25600 intervals); H is accepted on 200 and 400 intervals from both. The log line reads
  `turbulent/unconverged` and prints no values.

The log was printed by the script's own `main()` from parts run separately on two machines (the slow SST floors one start
per process, `tools/b1d_sinkfloor_halves.py` and a local copy of it). It was not replayed in one piece. Its status and
values lines are those of the earlier log.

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

## What the wall solver's acceptance excludes, and what it does not

A row's value is accepted from a pair of grids, n and 2n intervals, the first pair being 200 and 400, with a tighter
tolerance check and two starts that agree within the step-2 limit; a Newton correction above 1e-5 holds the row. After
the pair the solve goes on to 3200 intervals or more. Those values are recorded and labelled, but a label never changes a
status. Acceptance tests neither the equation residual nor the sign of the solved variables.

So it excludes a state that one start reaches and the other does not, and one that changes by more than the limit between
the two accepted grids. It does **not** by itself exclude a converged but false state on coarse grids: the judge found
such states for a stress model that pass small residuals and, once, a 100/200 pair
([b1d_rsm_failing_parts](../judge/b1d_rsm_failing_parts.md)), and k-omega sink states with a non-positive omega variable
that the held test misses on AVX2 ([`sink_kw_free_stream.md`](sink_kw_free_stream.md)). For the published wall columns
(S-A, k-omega, SST, version 1, k-epsilon; final-check family left out) `validation/turbmom_b1d_published_grids.log` reads
the records: every accepted value stays within 0.1 % on every finer grid recorded (largest 0.032 %) and the two starts
agree (largest 0.010 %); 0.1 % is the largest pair limit, and some rows have a tighter one. **A false state shared by
both starts on every grid to 3200 is not excluded.**

## Not done
- Side columns: S-A rotation/curvature correction on F3; Wilcox mass-transfer omega condition on injection.
- Free shear is a separate solver and is not covered here.
- The k-omega rough branch for k_s+ <= 5 is in no check that isolates it (sweep cases reach k_s+ near 4.5 with the
  second code agreeing).
- The long checks were not run through `tools/run_resumable.sh` (their scripts have no checkpoint).
