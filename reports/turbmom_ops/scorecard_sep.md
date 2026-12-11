# Separated-flow scorecard: reference models (SA, Wilcox k-omega 2006)

Status: benchmark scoring session, 2026-12-11, branch `research/turbmom-scorecard-sep`. No project rule was run or
changed; no band, benchmark file or solver default was changed. Numbers are PROVISIONAL until verification.md
records PASS. Script and log: `validation/turbmom_scorecard_sep.py` / `.log` (runs every case; RUNTIME on one core).

## Table

TABLE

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

## Grid evidence

GRID

## Reference codes for the same model (CFL3D on TMR)

| Row | Model | CFL3D (TMR, second-finest grid) | Ours (primary) |
|---|---|---|---|
| Step x_r/H | SA | 6.07 (zero of the committed C_f file; TMR text "near 6.1") | REFSTEPSA |
| Step x_r/H | Wilcox2006-klim-m | 6.815 (zero of `backstep_cfl3d_cf_w06.dat`; TMR text "near 6.8"; quasi-steady, time-accurate run; MRR level 2) | REFSTEPKW |
| Hump L_b/c | SA | 1.2667 - 0.6609 = 0.606 (817x217) | REFHUMPSA |
| Hump L_b/c | SST (for orientation; no Wilcox2006 page) | about 1.25-1.27 - 0.654 = 0.60-0.62 | – |
| Hill | – | no TMR case; no committed code reference | – |

COMMENTREF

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
- Every number is from one run per grid; the log is replayed by verify_logs (run alone, long slot).

## Sources

Rumsey et al., NASA Turbulence Modeling Resource (TMBWG mirror, pages 2DBFS SA and Wilcox2006-klim-m results,
2DWMH no-plenum SA and SST results), register key Rumsey_TMR; Driver & Seegmiller 1985 (doi:10.2514/3.8890, step
band); Greenblatt et al. 2006 (doi:10.2514/1.13817) and Uzun & Malik 2017 (hump band); Krank, Kronbichler & Wall
2018 (doi:10.1002/fld.4712) and Breuer et al. 2009 (hill band); ERCOFTAC UFR 3-30 (hill geometry); Spalart &
Allmaras 1992; Wilcox 2006/2008 (doi:10.2514/1.36541). All are in `reports/turbmom_ops/papers.md`.
