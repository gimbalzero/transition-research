# Greenblatt et al. 2006: NASA wall-mounted hump, no flow control (CFDVAL2004 Case 3)

Source: D. Greenblatt, K. B. Paschal, C.-S. Yao, J. Harris, N. W. Schaeffler & A. E. Washburn, "Experimental
investigation of separation control Part 1: baseline and steady suction", AIAA J. 44(12), 2820-2830 (2006),
doi:10.2514/1.13817; skin friction: J. W. Naughton, S. A. Viken & D. Greenblatt, AIAA J. 44(6), 1255-1265 (2006),
doi:10.2514/1.14192. Files and the reattachment value from NASA TMR case 2DWMH
(https://tmbwg.github.io/turbmodels/nasahump_val.html) and the CFDVAL2004 Case 3 data page
(https://tmbwg.github.io/turbmodels/Other_exp_Data/CFDVAL2004/case3expdata.html). Separation location and LES
values from A. Uzun & M. R. Malik, "Wall-resolved large-eddy simulation of flow separation over NASA wall-mounted
hump", AIAA paper (NTRS 20170000736, open PDF, read 2026-12-11; section on mean skin friction, page 12 of 22, and the conclusions). Papers not
redistributed; the .dat files are US-government works distributed openly by TMR.

Files (verbatim TMR copies, downloaded 2026-12-11):
- `noflow_cp.exp.dat`: centre-span mean C_p vs x/c.
- `noflow_cf.exp.dat`: centre-span mean C_f (oil film) vs x/c with uncertainty. Note the data gap 0.62 < x/c < 0.75,
  which contains the separation point.
- `cf_zero_crossings.py` / `.log`: linear-interpolation zero crossings (cross-check below).

Flow: Glauert-Goldschmied hump, chord c = 420 mm, Re_c = 936,000 (TMR; paper 929,000), M = 0.1,
U_ref about 34.6 m/s, incoming turbulent boundary layer about 35 mm (8% c) thick at x/c = -2.14, end plates 1.4c
apart. Reference conditions at x/c = -2.14. Separation is on the smooth aft ramp (pressure-gradient induced).

Definitions: x_sep, x_reat = streamwise locations where mean C_f changes sign (Uzun & Malik use this criterion for
the LES); bubble length L_b = x_reat - x_sep. All over c.

| Source | x_sep / c | x_reat / c | L_b / c |
|---|---|---|---|
| Experiment, CFDVAL2004 page (oil flow) | | **1.11 +- 0.003** | |
| Experiment, as quoted by Uzun & Malik (p. 12; conclusions) | **0.665** | 1.11 | **0.445** |
| `cf_zero_crossings.log` (this directory, linear interpolation) | (0.746, unreliable: data gap 0.62-0.75) | 1.116 | |
| Uzun & Malik WRLES, narrow span (p. 12) | 0.659 | 1.095 | |
| Uzun & Malik WRLES, wide span 0.4c (refined grid) | 0.661 | 1.091 | 0.43 |
| Uzun & Malik WRLES, wide span, back-pressure variation (figure legends) | | 1.0587-1.0646 | |
| RANS (Rumsey et al., as summarised in the introduction of Uzun & Malik) | | | overpredicted by about 35% |

Spread: experiment x_reat +-0.003 c; wall-resolved LES gives 1.06-1.095 depending on span, tunnel back pressure and
grid (Uzun & Malik attribute part of the residual to missing end-plate effects). x_sep is consistent at 0.659-0.665.

Consequence for scoring: proposed bands x_sep/c = 0.65-0.68 (experiment 0.665, LES 0.659-0.661, plus a C_f-gap
allowance), x_reat/c = 1.06-1.15 (spans the LES set-up sensitivity below and +3.5% above the measured 1.11), and
L_b/c = 0.40-0.49 (+-10% of 0.445). Standard RANS (+35% bubble, about 0.60c) fails these bands, so the row
discriminates. Scoring needs the TMR geometry and contoured top wall.

## Velocity and Reynolds-stress profiles (added 2026-12-11)

Files (verbatim TMR copies, downloaded 2026-12-11 from https://tmbwg.github.io/turbmodels/nasahump_val.html,
US-government works):
- `noflow_vel_and_turb.exp.dat`: 2-D PIV, tunnel centre plane, no flow control: U, V, uu, vv, uv over U_inf (U_inf
  about 34.6 m/s) at x/c = 0.65, 0.66, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3 (492 points). This is the TMR extract of the
  CFDVAL2004 file `Extract_velandturb_2DPIV` (Case 3 data page, https://tmbwg.github.io/turbmodels/Other_exp_Data/CFDVAL2004/case3expdata.html);
  the full 2-D PIV field (`Giveout_Case3_2DPIVnew`, 0.63 < x/c < 1.39) is posted there too and was not needed.
- `noflow_u_inflow.exp.dat`: inflow U(y) at x/c = -2.14, dimensional (y in mm above the splitter plate, U in m/s).
- `sa_cfl3d/nasahump_cfl3d_{cf,cp,vel,uv}_noplenum_sa.dat`: posted TMR CFL3D SA results (no plenum, 817 x 217,
  second-finest grid; TMR: separation x/c 0.661, reattachment 1.26-1.27; "thorough grid studies were not
  performed"). Code baseline only, https://tmbwg.github.io/turbmodels/nasahump_val_sa.html.
- `make_profiles.py` / `.log`: writes `profiles_piv.csv` and `inflow_u.csv`
  (`python -I data/hump_greenblatt2006/make_profiles.py`).

Coordinates: x/c, y/c in tunnel coordinates (origin on the splitter plate at the hump leading edge, model centre
line). y is not wall distance; at x/c = 0.65-0.66 the PIV does not reach the wall (lowest measured U about 0.6 U_inf).
The stereo-PIV set (x/c 1.0-1.3) is not used: Greenblatt et al. (2006) report that it under-predicted the velocity by
about 3% of U_inf and was not relied upon for model evaluation (quoted on the Case 3 data page).

Measurement uncertainty (from the source): Greenblatt, Paschal, Yao, Harris, Schaeffler & Washburn, AIAA paper
2004-2220 (open conference version of the AIAA J. paper, NTRS 20040084074, read 2026-12-11), section IV.B and the
Appendix "PIV Error Estimation": 2-D PIV mean velocity within 1% of a flattened Pitot probe at the inflow station
(except very near the wall, where neither is reliable); Reynolds stresses downstream of the hump: "the estimated
uncertainty, taking into account the bias error, is 20% or less" (in a zero-pressure-gradient check the stress
components agreed with classical data to typically < 10% of peak values; PIV over-predicts low rms levels because
of system noise); static C_p repeatable to +-0.001. The Case 3 data page adds, for PIV regions 3-4 at x/c = 1.3,
agreement with hot wire and stereo PIV within 2-3% in the mean.

Derived targets (`validation/turbmom_step_profile_targets.log`, data only):

| Target | Value | Spread |
|---|---|---|
| d(delta_omega)/dx, 0.8 <= x/c <= 1.1 (4 stations) | **0.171** (E1, Savitzky-Golay slope) | estimators 0.171-0.222; LSQ s.e. 0.024-0.055; 0.66-1.1: 0.196-0.217 |
| delta_omega/c at x/c = 0.8, 0.9, 1.0, 1.1 (E1) | 0.042, 0.069, 0.084, 0.094 | E3 0.027 at 0.8 (estimator spread largest there) |
| peak -uv/U_inf^2 at x/c = 0.8, 0.9, 1.0, 1.1, 1.2, 1.3 | 20.3, 22.5, 30.4, 27.3, 21.1, 17.6 (x 1e-3) | |
| maximum backflow U_min/U_inf | -0.258 at x/c = 0.9 (y/c = 0.0116) | |
| inflow at x/c = -2.14 | delta_99 29.4 mm (0.070 c; TMR states about 35 mm), delta* 4.20 mm, theta 3.11 mm, H12 1.35 | first point 0.27 mm |

Posted SA (`validation/turbmom_step_profile_sa_baseline.log`): peak -uv/U_inf^2 10.9-15.3e-3 at x/c 0.8-1.1, about
half the data; U_min -0.33 (data -0.26). Consequence for scoring: peak -uv in the separated shear layer
(x/c 0.8-1.1) discriminates strongly (SA at about 50% of the data, outside the source's 20% stress uncertainty); the
vorticity-thickness growth does not (SA E1 delta_omega within 0.005 c of the data at x/c 0.8-1.1).
