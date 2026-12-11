# NASA TMR 2-D backward-facing step (Driver & Seegmiller 1985): SA reference results

Source: NASA Langley Turbulence Modeling Resource, case 2DBFS ("2D Backward Facing Step", validation), page
"SA Model Results", taken on 2026-12-11 from the mirror https://tmbwg.github.io/turbmodels/ (the primary
site turbmodels.larc.nasa.gov was unreachable). US Government work (NASA).

Case (as stated on the pages): Re_H = 36,000 based on step height H, M = 0.128, Re_theta about 5000 and
boundary-layer thickness about 1.5 H before the step; inflow far upstream (the boundary layer develops
naturally over the upstream wall, inflow length chosen to match thickness and C_f near x/H = -4); both
bottom and top walls viscous (short symmetry stretch near the inflow); straight top wall. Experiment:
x_reattach/H = 6.26 +- 0.10 (Driver & Seegmiller, AIAA J. 23(2), 1985, doi:10.2514/3.8890).
SA (CFL3D, FUN3D, WIND) on the second-finest grid: "Reattachment is predicted by the SA model near
x/H = 6.1." Freestream nu~/nu = 3 (CFL3D, FUN3D). Grids: 4-zone structured, nested, finest 513x513,
193x513, 769x897, 257x897.

Files
- `backstep_cfl3d_cf_sa.dat`: CFL3D SA skin friction on the bottom wall vs x/H (second-finest grid).
- `backstep_cfl3d_cf_w06.dat`: CFL3D Wilcox2006-klim-m skin friction on the bottom wall vs x/H (second-finest grid;
  "quasi-steady": the page says the model did not converge readily to a steady state on this grid and was run
  time-accurately; "Reattachment is predicted near x/H = 6.8"; zero crossing of this file 6.815; free-stream
  turbulence intensity 0.061%, mu_t/mu 0.009). Page "Wilcox2006-klim-m Model Results"
  (https://tmbwg.github.io/turbmodels/backstep_val_w06.html), taken 2026-12-11; MRR level 2 on TMR (two codes from
  one organisation). Used by tools/unfinished/scorecard_sep_unfinished.py (unfinished).py (reference-code value for k-omega 2006).
- `cf.exp.dat`: Driver & Seegmiller C_f data, bottom wall (x/H, C_f, error).
- `backstep_cfl3d_vel_sa.dat`, `backstep_cfl3d_uv_sa.dat`: CFL3D SA profiles u/U_ref and u'v'/U_ref^2 at x/H = -4,
  1, 4, 6, 10 (Tecplot-interpolated onto preset points, per TMR; the x/H = -4 u'v' extraction is at the nearest cell
  centre, x/H = -3.954); `backstep_cfl3d_cp_sa.dat`: CFL3D SA C_p (shifted to about 0 near x/H = 40). Added
  2026-12-11, same page. Code baseline only; the measured profiles are in data/backstep_driver1985_profiles and
  the comparison at matching stations is validation/turbmom_step_profile_sa_baseline.log.

Used by validation/turbmom_rans2d_backstep.py. Grid lines: `grid_{1,2,3,4}levdn_{x,y}.txt`, extracted with `python -I extract_grid.py <backstep5_Nlevdn.p2dfmt> <prefix>` from the TMR grid archive https://www.nasa.gov/wp-content/uploads/2026/02/backstep-grids.zip (level 4 = coarsest 33x33/13x33/49x57/17x57; level 2 = 129x129/49x129/193x225/65x225; level 1 = 257x257/97x257/385x449/129x449, added 2026-12-11 from `backstep5_1levdn.p2dfmt` in the same archive; the same extraction reproduces the committed level-2 files byte for byte).
