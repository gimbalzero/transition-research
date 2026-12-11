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
