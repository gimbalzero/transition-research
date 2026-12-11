# Failure-cause table (generated from blame.json; do not edit by hand)

Failure-cause table. For each group of benchmark rows that the best single rule (and the default) fails, which ledger assumption (reports/turbmom_ops/discriminator/assumptions.md) is responsible. kind: measured = an oracle or assumption test put a number on it (cite the log); hypothesis = named, not yet tested (becomes a planner item); unknown = no candidate yet. Attribution is per solver/closure: a number measured in one closure does not transfer to another. Never mark 'measured' without a committed log.

Causes: 11 measured, 4 hypothesis, 1 unknown.

## plane Couette drag (6 rows) (wall)

Rows failed: R61 5/6, default 5/6

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| P1 (principle: l = kappa y D in Couette, no outer change) | measured | principle (sigma 'principle') | R73 a-priori band split (-2dU/U, drag points) at Re_tau 509: damping +1.05, log -3.85, mid 0.2-0.6 -1.01, outer >=0.6 -3.33 (total -7.14). Outer band -3.3 to -3.8 at 509-1033, -1.4 at 1975, about 0 at 170-258; l_DNS/y at the centreline 0.53-0.65 vs 0.40 (spanwise rollers). The log-band deficit (-3 to -4) also occurs in the channel, where the damping band cancels it, so the Couette-specific residual is the outer band. | validation/turbmom_wall_residuals_r73.log<br>reports/turbmom_results/R73.md |
| 2b | measured | cpflow D7 (k-L) | outer cap W costs 8.1-9.0 drag points (DEF - R1) at Re_tau 500-2000 | validation/turbmom_r99_couette_decomposition.log<br>validation/turbmom_r100_couette_tabulated.log<br>validation/turbmom_r101_couette_lm501.log |
| 2 | measured | cpflow D7 (k-L) | core length excess (Lam_DNS vs 2.86y beyond y/h 0.45) worth +3.3 to +3.6 points at Re_tau ~500; +0.7 to +1.5 at 1975 (HO) | validation/turbmom_r101_couette_lm501.log<br>validation/turbmom_r100_eps_convention.log |
| 1 | measured | data (DNS) | sigma_eff 1.4-2.8 in the core at Re_tau ~500; a core nu_t multiplier moves drag by only 0.6 point in cpflow (R99 R4) | validation/turbmom_hunt1_couette_lm501.log<br>validation/turbmom_r99_couette_decomposition.log |

## Couette-Poiseuille moving wall CP2/CP3 (2 rows) (wall)

Rows failed: R61 2/3, default 2/3; every model fails

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| 9 | hypothesis | cpflow D7 | where the layer ends (y0 vs gap; total vs Reynolds-stress zero) untested on KKH budgets | reports/turbmom_ops/RESTART.md |

## APG boundary layers at x = 600 (5 rows) (bl)

Rows failed: every model fails: R61 -26.3% to -17.6%, default -21.8% to -16.2%, k-omega -11.7% to -9.5%, S-A -22.4% to -16.0%

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| inflow/history | hypothesis | all | first station after the x = 347 inflow; every closure fails in the same direction, which points to the inflow state rather than the closure | reports/turbmom_results/scorecard_k.md |
| 11 | hypothesis | D7 | APG outer cap 0.14-0.16 delta (strong APG) not derived | reports/turbmom_ops/independent_active_caps.md |

## APG boundary layers x 1500-2300 (4 of 20 rows for R61) (bl)

Rows failed: R61 4/20, default 18/20

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| 11 | hypothesis | D7 / principle | outer limit under strong APG | none |

## ZPG boundary layer, low Re (2 of 9 rows for R61) (bl)

Rows failed: R61 2/9, default 3/9

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| low-Re inflow | unknown | R61 | ? | none |

## round jet S, wall jet S, ratio rows (free)

Rows failed: R61: round jet, wall jet S, round/plane ratio; plus starred (unconverged) plane wake and wake/jet ratio

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| 4 | measured | data (DNS/LES) | nu_t/(sqrt(k) T) differs 2x between mixing layer (0.06) and wakes/jets (0.10-0.13): one C cannot fit all | reports/turbmom_derivations.md (D30) |
| 5 | measured | data | Lam/T ranges 0.61-1.34 across free layers | reports/turbmom_derivations.md (D30) |
| solver stop test | measured | R61 | two rows count as failed because the similarity solve hit its iteration cap (*) | validation/turbmom_unify_r61_scorecard.log |

## held-out: round-jet profiles a1-a3, wake S b2, mixing-layer r_m c1, round wake d1-d2 (free)

Rows failed: R61 7/8

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| 4 | measured | R61 | round-jet nu_t 13-21% low and -uv peak 22-29% low | validation/turbmom_heldout_r61.log |
| round wake decay | measured | R61 | round wake S -81%; R64: decay-dominated (P/eps 0.09-0.33), needs the inlet intensity as an input | validation/turbmom_heldout_r61.log<br>reports/turbmom_results/R64.md |
| initial conditions | measured | data | mixing-layer r_m converges to 0.0114 vs 0.014-0.022; free-shear rates depend on how the flow started | validation/turbmom_heldout_r61.log |

## separated flows (whole family) (sep)

Rows failed: no benchmark rows; no solver

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| capability | measured | all | no 2-D solver with reversed flow; rans2d being built | reports/turbmom_ops/separated_benchmark_proposal.md |
