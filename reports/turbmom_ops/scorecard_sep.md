# Separated-flow scorecard: reference models (SA, Wilcox k-omega 2006)

Status: NOT FINISHED. Benchmark scoring session, 2026-12-11, branch `research/turbmom-scorecard-sep`. No project rule
was run or changed; no band, benchmark file or solver default was changed.

`validation/turbmom_scorecard_sep.py` is committed but has **no log**. Its single full run (started 13:24 UTC, one core)
finished the step (2.2 h) and the hill (2.9 h). A worker restart then killed it during the hump. The table prints only
at the end, so no table was produced. Because of the coordinator's time box, it was not rerun. Until a log exists,
`tools/check_repo.py` fails on this script ("no committed .log"). Every value below comes from an already committed,
verified solver log or from a development run of the same code. Each cell names its source. None of these values
is a scorecard log result, and the progress bar cannot read them.

## Table (provisional; sources in the notes below)

| Row | Quantity | Target | Flag | S-A | k-w 2006 |
|---|---|---|---|---|---|
| backward-facing step x_r (Driver & Seegmiller, Re_H 36000) | x_r/H | 6.00-6.60 | TMR-verified | 6.111 ✓ | not finished * |
| periodic hill x_reat (Re_H 10595) | x_reat/H | 4.40-4.80 | no code ref. | 7.757 ✗ | not finished |
| NASA hump bubble length (Re_c 936000) | L_b/c = x_reat - x_sep | 0.40-0.49 | TMR-verified | 0.607 ✗ | not finished (diverged) * |
| NACA 4412 x_sep (alpha 13.87 deg, Re 1.52e6) | x_sep/c, upper surface | 0.78-0.87 | no solver | – | – |
| circular cylinder L_r (Re_D 3900) | L_r/D | 1.30-1.60 | no solver | – | – |

Notes (two grid values per cell, primary / coarse):
- Step, S-A: 6.1107 (TMR level 2, 424x224) / 6.1929 (level 3, 212x112), change -1.33%. Both runs met the stop test
  (1155 and 343 iterations). Source: `validation/turbmom_rans2d_backstep_l2.log` (committed; verify_logs OK on its
  branch). The killed scorecard run repeated both solves with the same calls and reached the same iteration counts.
  Uses the fast linear solver (`rans2d_fast`, eta 1e-3, momentum CFL 200).
- Step, k-omega 2006: level 3 gives 6.2844 (1352 iterations, stop test met; development run of the committed script
  code, whose iteration count the killed run matched). Level 2 hit the 4000-iteration cap without meeting the stop test
  (killed run, 6159 s). Its value was lost with the run. Two-grid check: not finished. Uses `rans2d_fast`
  (momentum CFL 50). A development run on level 4 gave 5.633 (989 iterations), so k-omega moves 11% between levels 4
  and 3.
- Hill, S-A: 7.7573 (192x128) / 7.7314 (96x64), change +0.34%. Both runs met the stop test. Source:
  `validation/turbmom_rans2d_curv_hill.log` (committed, replayed OK). The killed run reached the same iteration counts
  and U_b. Direct LU with reused factors (`lu_reuse` 10), not `rans2d_fast`.
- Hill, k-omega 2006: 96x64 gives 7.5269 (3058 iterations, stop test met; development run, iteration count matched
  by the killed run). 192x128 met the stop test (5481 iterations, U_b 0.999954, 9243 s), but its value was lost with
  the run. Two-grid check: not finished.
- Hump, S-A: L_b/c 0.6065 (409x109: x_sep 0.6615, x_reat 1.2680) / 0.6108 (205x55: 0.6624, 1.2732), change -0.7%.
  Both runs met the stop test. Source: `validation/turbmom_rans2d_curv_hump.log` (committed, replayed OK). A
  development run of the scorecard code reproduced the 205x55 values to all printed digits. Not `rans2d_fast`.
- Hump, k-omega 2006: no converged solution. Started from uniform flow, 205x55 diverged in the start-up phase
  (singular factor near iteration 120). Started from the SA solution with the common recipe (turbulence CFL 1,
  momentum CFL 50), omega fell to its floor in the low-k free stream above the bubble (x/c about 1, y about 0.4) and
  the run diverged at about iteration 400. With turbulence CFL 0.3, momentum CFL 20 and relaxation 0.2, the velocity
  change still oscillated between 2e-3 and 4e-2 after 1500 iterations. The primary grid was not attempted. TMR has
  no Wilcox2006 hump page. On the step, TMR notes that CFL3D's Wilcox2006 run did not reach a steady state and was
  run time-accurately. A steady k-omega solution of the hump may therefore not exist on these grids. A suspect on the
  numerical side, not changed here (outside relaxation/CFL): the lagged non-orthogonal diffusion in the curvilinear
  scalar step can drive omega negative.
- NACA 4412 and cylinder: '–' for both models. rans2d is Cartesian. rans2d_curv has a single block, no C-grid branch
  cut and no far-field boundary, and is steady only, while the cylinder's L_r is a mean over vortex shedding.

Marks (scorecard_k format): value then ✓/✗ against the frozen band of `progress_benchmark.json` (family "sep");
† = primary and coarse grids differ by more than 2%; * = a solver stop test was not met; – = the solver cannot run the
row. Flag: whether the solver reproduces a reference code's SA solution of that case.

## Set-up per case

| Row | Solver and grids (primary / coarse) | Set-up | Stop test |
|---|---|---|---|
| Backward-facing step | `rans2d.py` + `rans2d_fast` (eta 1e-3); TMR level 2 (424x224) / level 3 (212x112) | Cartesian TMR case of `turbmom_rans2d_backstep.py`: Re_H 36000, uniform inflow at x/H = -110 where both walls start, outlet x/H = 50, incompressible (TMR M 0.128). x_r = last sign change of floor C_f in 0.5 < x/H < 30 | relative velocity and turbulence changes < 1e-8 before 4000 outer iterations |
| Periodic hill | `rans2d_curv.py`; own algebraic grid 192x128 (first cell 1e-3 H) / 96x64 (2e-3 H) | `turbmom_rans2d_curv_hill_common.py`: ERCOFTAC UFR 3-30 contour, period 9H, height 3.035H, both walls no-slip, x-periodic; Re_H 10595 on the crest-section bulk velocity, held by rescaling the body force by U_b^-2 between converged solves. x_reat = last wall-shear zero in 2 < x/H < 8.5 | each solve < 1e-8 / 1e-6 (force rounds) before its cap; the force loop ends on |U_b - 1| < 1e-5 within 12 rounds |
| NASA hump | `rans2d_curv.py`; TMR grids 409x109 / 205x55 | `turbmom_rans2d_curv_hump_common.py`: TMR 2DWMH no plenum, Re_c 936000, total-pressure inflow, static-pressure outflow, slip contoured top wall; incompressible equivalent of CFL3D's M 0.1 boundary values. L_b = x_reat - x_sep from the C_f zeros in 0.3 < x/c < 1.6 | < 1e-8 before the cap (start-up phase < 1e-6 before 1500) |
| NACA 4412, cylinder | none | – | – |

k-omega: same grids; TMR free-stream values for two-equation models (mu_t/mu = 0.009 at the TMR Mach number);
each k-omega run starts from the converged SA solution on its grid (u, v, p; omega from local equilibrium
sqrt(S^2/beta*), k = nu_t omega), with one iteration recipe for all cases (turbulence pseudo-time CFL 1, nu_t
relaxation 0.3, momentum CFL 50, Anderson 8, cap 4000). Probes: from uniform flow the hump diverged in the start-up
phase (singular factor) and on step level 4 the SA recipe (k-omega CFL 3, momentum CFL 200) limit-cycled at dvel 0.3;
with CFL 1 / 50 step level 4 converged (989 iterations, x_r/H 5.63). These change the iteration path only.

The k-omega port to `rans2d_curv` (`KOmega2006`, new class, opt-in) reproduces `rans2d.KOmega2006` on the Cartesian
channel at Re_tau 550: C_f differs by -1.2e-9 (96 cells) and -2.8e-9 (160 cells) at tolerance 1e-10, falling with
the tolerance (`validation/turbmom_rans2d_curv_komega_channel.log`; test `test_komega_channel_matches_rans2d`).

## Runtimes (one core, the killed full run)

Step: 7913 s (SA level 3 97 s, SA level 2 1315 s, k-omega level 3 338 s, k-omega level 2 6159 s, at its cap). Hill:
10531 s (SA 164 s + 490 s, k-omega 633 s + 9243 s). Hump: not reached in the final run. The SA hump takes about
9 min. The k-omega hump diverges within about 4 min. A complete run would take about 5.2 h on one core, too long
for one script. Suggestion: split it into per-case scripts (step, hill, hump), each with its own log, and record a
value line before any later case starts.

## Reference codes for the same model (CFL3D on TMR)

| Row | Model | CFL3D (TMR, second-finest grid) | Ours (primary) |
|---|---|---|---|
| Step x_r/H | SA | 6.07 (zero of the committed C_f file; TMR text "near 6.1") | 6.111 (level 2) |
| Step x_r/H | Wilcox2006-klim-m | 6.815 (zero of `backstep_cfl3d_cf_w06.dat`; TMR text "near 6.8"; quasi-steady, time-accurate run; MRR level 2) | 6.284 on level 3; level 2 not finished |
| Hump L_b/c | SA | 1.2667 - 0.6609 = 0.606 (817x217) | 0.6065 (409x109) |
| Hump L_b/c | SST (for orientation; no Wilcox2006 page) | about 1.25-1.27 - 0.654 = 0.60-0.62 | – |
| Hill | – | no TMR case; no committed code reference | – |

SA reproduces CFL3D on both TMR cases (step +0.7%, hump L_b +0.1%; rans2d.md, rans2d_curv.md). k-omega on the
step sits about 8% below CFL3D's Wilcox2006-klim-m at the level reached (6.28 on level 3 vs 6.815 on the
second-finest grid). Our k-omega is still moving with the grid (5.63, then 6.28 on levels 4 and 3). The variants also
differ: our omega wall value is 6 nu/(beta d^2) held in the wall cell with no k-production limiter; CFL3D uses its own
wall omega and klim, and its run is quasi-steady (time-accurate). The k-omega step comparison is open, not a
verification.

## Limits

- Step: Cartesian version of the TMR set-up (inflow at x/H = -110 instead of TMR's farfield inflow at -130 with
  symmetry to -110; no back-pressure adjustment), incompressible. SA x_r is still moving about 1% per TMR level
  (rans2d.md: observed order 0.44 over levels 4-3-2); level 1 is out of reach on one core.
- Hill: our own algebraic grid; no solver-vs-solver reference exists in the repository, so the row is a closure
  result on an unverified (but grid-converged in x_reat) set-up. Separation is not grid-converged (it is not the row
  quantity). Set-up check against `data/periodic_hill_breuer2009`: Re_H on the crest-section bulk velocity (same
  definition); ERCOFTAC polynomial contour (coefficients checked against the Almeida/Mellen polynomials in mm divided
  by 28); height 3.035H (Krank et al. use 3.036H, a 0.03% difference); mass flow held by the body-force loop (final
  U_b printed in the log); 2-D RANS of a flow whose resolved simulations are 3-D (spanwise 4.5H). No difference that
  would change the row was found, so the cells are not marked * for set-up.
- Hump: incompressible equivalent of CFL3D's boundary conditions; upstream C_p level 0.0036 below CFL3D (reference
  pressure definition; rans2d_curv.md). Not relevant to the C_f zeros.
- k-omega wall condition: omega = 6 nu/(beta d^2) held in the wall-adjacent cells (Wilcox's smooth-wall value, as
  komega.py); CFL3D uses its own wall omega (Menter-type). Results depend on the first-cell height (rans2d.md, channel
  row 2b). The grids were not refined for k-omega. k-omega in these solvers is verified only on the channel, not
  against a reference separated-flow solution.
- NACA 4412 and cylinder: no solver (C-grid branch cut and far field; unsteady shedding). Both models score "–".
- No scorecard log exists yet (see Status). The SA values come from committed solver logs; the k-omega level-3 and 96x64 values come from development runs and are not reproducible from a log.

## Sources

Rumsey et al., NASA Turbulence Modeling Resource (TMBWG mirror, pages 2DBFS SA and Wilcox2006-klim-m results,
2DWMH no-plenum SA and SST results), register key Rumsey_TMR; Driver & Seegmiller 1985 (doi:10.2514/3.8890, step
band); Greenblatt et al. 2006 (doi:10.2514/1.13817) and Uzun & Malik 2017 (hump band); Krank, Kronbichler & Wall
2018 (doi:10.1002/fld.4712) and Breuer et al. 2009 (hill band); ERCOFTAC UFR 3-30 (hill geometry); Spalart &
Allmaras 1992; Wilcox 2006/2008 (doi:10.2514/1.36541). All are in `reports/turbmom_ops/papers.md`.
