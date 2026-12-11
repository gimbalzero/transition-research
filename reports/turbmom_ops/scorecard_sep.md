# Separated-flow scorecard: reference models (SA, Wilcox k-omega 2006) - STATUS: NOT FINISHED

Session of 2026-12-11, branch `research/turbmom-scorecard-sep`. No project rule was run or changed, and no band,
benchmark file or solver default was changed. This page is a status table, not a result. The progress bar has no log
to read for this family.

What happened: one script ran every case on one core. It finished the step (2.2 h) and the hill (2.9 h). A worker
restart then killed it during the hump. The table prints only at the end, so no log was produced. The coordinator's
time box had passed, so it was not rerun. The script is kept, unregistered, as
`tools/unfinished/scorecard_sep_unfinished.py`. It sits outside `validation/` because it has no log.

## Status table

| Row | Quantity | Target | S-A | k-w 2006 |
|---|---|---|---|---|
| backward-facing step x_r | x_r/H | 6.0-6.6 | 6.111 ✓ (provisional, see below) | not finished |
| periodic hill x_reat | x_reat/H | 4.4-4.8 | 7.757 ✗ | not finished |
| NASA hump bubble length | L_b/c | 0.40-0.49 | 0.607 ✗ | not finished |
| NACA 4412 x_sep | x_sep/c | 0.78-0.87 | – | – |
| circular cylinder L_r | L_r/D | 1.3-1.6 | – | – |

S-A cells, each cited to a committed log that has been verified (primary / coarse grid; both runs met their stop
test):
- Step: 6.1107 (TMR level 2) / 6.1929 (level 3), grid change -1.33%. Source: `validation/turbmom_rans2d_backstep_l2.log`.
  **Provisional**: it uses the fast linear solver `rans2d_fast` (eta 1e-3, momentum CFL 200). The coordinator
  reports, and this session did not check, that this solver currently fails on the CI runner (singular factor in two
  logs, different iteration counts in a third) and has a known mode at CFL 200 where it silently converges to a wrong
  fixed point under perturbation. On level 3 the default solver gives the same value (6.19290;
  `validation/turbmom_rans2d_fast_l3ref.log`). Level 2 has no default-solver run. CFL3D SA gives 6.07 (TMR,
  second-finest grid).
- Hill: 7.7573 (192x128) / 7.7314 (96x64), grid change +0.34%. Source: `validation/turbmom_rans2d_curv_hill.log`
  (direct LU with reused factors, not `rans2d_fast`). Our own grid; no code reference exists. The set-up matches
  data/periodic_hill_breuer2009: Re_H on the crest-section bulk velocity, ERCOFTAC polynomial contour (coefficients
  checked), height 3.035H against Krank et al.'s 3.036H, mass flow held by the body-force loop (final U_b 0.99995).
- Hump: 0.6065 (409x109: x_sep 0.6615, x_reat 1.2680) / 0.6108 (205x55), grid change -0.7%. Source:
  `validation/turbmom_rans2d_curv_hump.log` (not `rans2d_fast`). CFL3D SA on 817x217 gives 0.606.

k-omega cells: not finished, for these reasons:
- Step: the level-2 run hit its 4000-iteration cap without meeting the stop test (1.7 h, `rans2d_fast`, momentum
  CFL 50). Its value was lost with the killed run.
- Hill: the 192x128 run met its stop test (5481 iterations, 2.6 h), but its value was lost with the killed run.
- Hump: no converged solution on 205x55 with any setting tried (below). The primary grid was not attempted.

NACA 4412 and cylinder: neither solver can run them. rans2d is Cartesian. rans2d_curv has a single block, no C-grid
branch cut and no far-field boundary, and is steady only, while the cylinder's L_r is a mean over vortex shedding.

Development runs, not evidence (no log can reproduce them): k-omega step level 4 x_r/H 5.633, level 3 6.284; k-omega
hill 96x64 x_reat/H 7.527. For comparison only, CFL3D's Wilcox2006-klim-m on the step gives 6.815 (zero of
`data/tmr_backstep/backstep_cfl3d_cf_w06.dat`; quasi-steady, run time-accurately; TMR MRR level 2).

## What was completed

- `rans2d_curv.KOmega2006`: rans2d's Wilcox (2006) k-omega ported to the curvilinear solver as a new opt-in class.
  Nothing else changed in either solver, and no default changed. Identity check on the Cartesian channel at
  Re_tau 550: C_f differs from rans2d by -1.2e-9 (96 cells) and -2.8e-9 (160 cells) at iteration tolerance 1e-10, and
  the difference falls with the tolerance. Log: `validation/turbmom_rans2d_curv_komega_channel.log`. Test:
  `tests/test_rans2d_curv.py::test_komega_channel_matches_rans2d`. Replay on 2026-12-11:
  `tools/verify_logs.py validation/turbmom_rans2d_curv_komega_channel.py` OK (commit e05e0ad, python 3.13.18,
  numpy 2.5.3, scipy 1.18.1). Full pytest: 212 passed, 1 skipped (316 s). No registration was missing: verify_logs
  `--all` and `--changed` pick up every `validation/turbmom*.py` that has a `.log`. The log had simply never been
  replayed, because it was written from a manual run.
- `data/tmr_backstep/backstep_cfl3d_cf_w06.dat` (CFL3D Wilcox2006-klim-m step C_f) with its README entry; paper
  register updated.

## How to finish

1. Split the unfinished script into three validation scripts, one case each, each with its own log. Each script
   prints its value lines as soon as its case finishes. One core, measured on 2026-12-11:

   | Script | Content | Expected time |
   |---|---|---|
   | `turbmom_scorecard_sep_step.py` | SA levels 3 and 2 (or cite backstep_l2), k-omega levels 3 and 2 | about 2.2 h (k-omega level 2 alone 1.7 h at the 4000 cap) |
   | `turbmom_scorecard_sep_hill.py` | SA 96x64 and 192x128 (or cite curv_hill), k-omega both grids | about 2.9 h (k-omega 192x128 alone 2.6 h) |
   | `turbmom_scorecard_sep_hump.py` | SA 205x55 and 409x109 (or cite curv_hump), k-omega 205x55, then 409x109 only if 205x55 meets its stop test | about 15 min while k-omega diverges |

   A table script may then assemble the three logs, but only by reading committed, verified logs, never caches.
2. Before the step k-omega run: decide whether `rans2d_fast` may be used, given its CI failures. Without it, level 2
   costs about 5 s per iteration, i.e. more than 5 h at 4000 iterations. Raising the k-omega step cap or settling it
   time-accurately would be a numerics change and needs approval first.
3. k-omega on the hump: what was tried on 205x55, all with Anderson depth 8:
   - started from uniform flow with the SA recipe (k-omega CFL 3, momentum CFL 50): diverged in the start-up phase
     (singular factor at about iteration 120);
   - started from the converged SA solution (u, v, p; omega = sqrt(S^2/beta*) floored at free stream, k = nu_t omega)
     with k-omega CFL 1, momentum CFL 50, nu_t relaxation 0.3: omega fell to its floor in the low-k free stream above
     the bubble (x/c about 1, y about 0.4), then diverged at about iteration 400;
   - same start with k-omega CFL 0.3, momentum CFL 20, relaxation 0.2: no divergence, but the velocity change
     oscillated between 2e-3 and 4e-2 for 1500 iterations.

   Candidates, each a numerics change that needs approval:
   - omega positivity in the curvilinear scalar step: the lagged non-orthogonal diffusion is explicit and can drive
     omega negative;
   - the "full" source linearisation used for SA in rans2d_curv;
   - time-accurate settling, as TMR did for Wilcox2006 on the step.

## Sources

NASA Turbulence Modeling Resource (Rumsey et al.; TMBWG mirror; pages 2DBFS SA and Wilcox2006-klim-m, 2DWMH no-plenum
SA), register key Rumsey_TMR; Driver & Seegmiller 1985 (doi:10.2514/3.8890); Greenblatt et al. 2006
(doi:10.2514/1.13817); Uzun & Malik 2017; Krank, Kronbichler & Wall 2018 (doi:10.1002/fld.4712); Breuer et al. 2009;
ERCOFTAC UFR 3-30; Spalart & Allmaras 1992; Wilcox 2006/2008 (doi:10.2514/1.36541). All are in
`reports/turbmom_ops/papers.md`.
