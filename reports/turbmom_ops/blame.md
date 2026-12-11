# Failure-cause table (generated from blame.json; do not edit by hand)

Failure-cause table. For each group of benchmark rows that the best single rule (and the default) fails, which ledger assumption (reports/turbmom_ops/discriminator/assumptions.md) is responsible. kind: measured = an oracle or assumption test put a number on it (cite the log); hypothesis = named, not yet tested (becomes a planner item); unknown = no candidate yet. Attribution is per solver/closure: a number measured in one closure does not transfer to another. Never mark 'measured' without a committed log.

Causes: 15 measured, 2 hypothesis, 1 unknown.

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
| target | measured | all (scoring) | the row is computed, not solved: Rm = sqrt(tf-2a)*Re. Every model's logged moving-wall error is rebuilt from its fixed-wall error alone to <=1.3 pt (k-w 2006 too, which has no cap W). Amplification Rf^2/Rm^2 = 9.6 (CP2), 76 (CP3): +-3% on Rm needs Rf to 0.31% / 0.04%. With the header a and stated Rf a perfect model scores +8.4% (CP2), -15.4% (CP3); header a differs from the DNS-gradient a by -1.8% (CP2). Cap W cannot be the cause. | validation/turbmom_kkh_conditioning.log |

## APG boundary layers at x = 600 (5 rows) (bl)

Rows failed: every model fails: R61 -26.3% to -17.6%, default -21.8% to -16.2%, k-omega -11.7% to -9.5%, S-A -22.4% to -16.0%

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| near-wall p+ response (principle damping, no p+ term) | measured | principle / R61 | a-priori near-wall deficit on the LES profile at x 600 itself (no march, no inflow): drag proxy -17.6 to -21.8%, against the marched principle error -16.2 to -21.8% (ratio 0.90-1.01). Kays-Crawford damping cuts it to -3.9 to -7.2% a priori, as R73 found marched. Inflow nu_t is unused by the principle and R61; S-A starts from the LES nu_t and fails alike. Downstream the marched error is only 20-60% of the a-priori deficit (outer-layer compensation), so the passing x 1500-2300 rows partly rest on cancellation. Saturation is the wrong fix (validation/turbmom_apg_lplus_saturation.log). | validation/turbmom_apg_x600_apriori.log<br>validation/turbmom_scorecard_k.log<br>reports/turbmom_results/R73.md |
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
| 4 | measured | k-L family (data fact; not a cause for R61, which has no C or T) | nu_t/(sqrt(k) T) differs 2x between mixing layer (0.06) and wakes/jets (0.10-0.13): one C cannot fit all | reports/turbmom_derivations.md (D30) |
| 5 | measured | k-L family (data fact; not a cause for R61, which has no C or T) | Lam/T ranges 0.61-1.34 across free layers | reports/turbmom_derivations.md (D30) |
| solver stop test | measured | R61 | two rows count as failed because the similarity solve hit its iteration cap (*) | validation/turbmom_unify_r61_scorecard.log |

## held-out: round-jet profiles a1-a3, wake S b2, mixing-layer r_m c1, round wake d1-d2 (free)

Rows failed: R61 7/8

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| R61 length shape (zeros of l on the axis and at the virtual front, stress factor tau^p) | measured | R61 | round jet: model/data nu_t at eta 0.02-0.10 = 0.55/0.84/0.96/0.96/0.87 at matched half-width (max/min 1.76; data flat to 3%); peak -uv -22% and nu_t -13% at matched width (-29%/-21% at own S, which includes the S error). One coefficient or outer length rescales nu_t uniformly, so #4/#5 cannot remove this shape error | validation/turbmom_heldout_r61.log<br>reports/turbmom_results/R61.md<br>reports/turbmom_results/R63.md |
| family-wide low mixing-layer rate (R61: shear singularity on the dividing streamline plus zero length at the front) | measured | R61 and others | c1 is r_m = 0.211 S, the same miss as the converged mixing-layer S row, not an independent failure. r_m 0.0114 vs 0.014-0.022; principle 0.0122, R50 0.0104, R53 0.0089, k-omega 0.0091; only S-A 0.0141. The k-width closure R74 needs c_L 1.32 | validation/turbmom_r62_heldout.log<br>validation/turbmom_r74_kwidth.log<br>reports/turbmom_results/R61.md |
| mixing layer in k-width closures: energy level (R74) and target choice (K2) | measured | R74 / K2 | R74 and K2 both obey r_m = 0.545 C_solver sqrt(k_max)/dU within 0.4% (R74 0.01101/(0.1374*0.147); K2 0.01369/(0.1457*0.173)). R74 k is low (sqrt(k_max)/dU 0.147 vs DNS 0.170): restoring the DNS level gives about 0.0127, so the level explains about 13 of the 21 points R74 is short of 0.014. K2 already has the measured level (0.173, inside 0.170-0.180, R97) and gives r_m 0.0137, 2% below the DNS 0.014; its gap to the experimental 0.018 is a target choice. Residual ~9 pts in R74 (k shape #1 vs dissipation length #6 vs C W) not separated; oracle design on file, not run (R74 superseded by K2). | validation/turbmom_r74_kwidth.log<br>validation/turbmom_r97_mixing.log<br>reports/turbmom_ops/discriminator/mixing_layer_level_design.md |
| plane wake b2: target definition | measured | R61 | S 0.066 is below the forced-generator range 0.072-0.103 but inside the unforced DNS 0.060 and temporal plane jet 0.0715; R61 passes the scorecard row 0.060-0.105. A target-choice question, not a model cause; the rate is ill-conditioned (d ln S / d ln a1 about 5) | validation/turbmom_heldout_r61.log<br>validation/turbmom_d30_wake_energy_integral.log |
| round wake decay | measured | all transported closures | R61 S 0.052 vs 0.27-0.68; every transported closure fails (0.038-0.17, R62). Decay-fed (P/eps 0.09-0.33, R64): #4 and #5 both break, in opposite directions (M 0.27-0.38 vs 0.12-0.19; L_eps/L 0.59-0.86 vs 1.06-1.72). The rate needs the generator's inlet intensity (D21). Further data-only attribution would be tautological (wake stress = S x shape) | validation/turbmom_heldout_r61.log<br>validation/turbmom_r62_heldout.log<br>reports/turbmom_results/R64.md<br>validation/turbmom_round_wake_budget.log |

## separated flows (whole family) (sep)

Rows failed: no benchmark rows; no solver

| Assumption | Kind | Closure | Size | Evidence |
|---|---|---|---|---|
| capability | measured | all | no 2-D solver with reversed flow; rans2d being built | reports/turbmom_ops/separated_benchmark_proposal.md |
