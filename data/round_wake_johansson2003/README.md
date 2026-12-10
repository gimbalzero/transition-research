# Johansson, George & Gourlay 2003: the self-similar (high local Re) axisymmetric wake

Source: P. B. V. Johansson, W. K. George & M. J. Gourlay, "Equilibrium similarity, effects of initial
conditions and local Reynolds number on the axisymmetric wake", Phys. Fluids 15, 603-617 (2003),
doi:10.1063/1.1536976. Numbers read from the preprint reproduced as Paper 5 of P. B. V. Johansson's thesis
"The axisymmetric turbulent wake" (Chalmers, 2002), openly posted at turbulence-online.com. Not redistributed.

Definitions (paper eqs. 1, 2, 10, 11, 16):
- theta^2 = (1/U_inf^2) int_0^inf U (U_inf - U) r dr;  delta*^2 = (1/Uo) int_0^inf (U_inf - U) r dr; Uo = centreline deficit.
- High-local-Re (x^(1/3)) solution: delta*/theta = a ((x - xo)/theta)^(1/3), Uo/U_inf = b ((x - xo)/theta)^(-2/3);
  momentum: Uo delta*^2 = U_inf theta^2, i.e. a^2 b = 1.
- Mean-deficit fit (eq. C7), eta = r/delta*: f = (1 + 0.049 eta^2 + 0.128 eta^4) exp(-0.345 eta^2 - 0.134 eta^4).
  It gives r_1/2/delta* = 1.375 (int f eta d eta = 1.026, consistent with the delta* definition).

| Set | a | b | a^2 b | regime fitted | S = (U_inf/Uo) dr_1/2/dx = 1.375 a/(3 b) |
|---|---|---|---|---|---|
| Johansson disk wake (KTH MTL tunnel), Re_theta 7300, hot-wire rakes, x/theta 120-552 | 1.14 | 0.77 | 1.001 | x^(1/3), local Re > 500 | 0.679 |
| Gourlay et al. temporal DNS (Gaussian start + noise), Re_theta 1240, x/theta 1000-8000 | 0.84 | 1.44 | 1.016 | x^(1/3), local Re > 500 | 0.267 |

Paper's findings used here:
- Mean-deficit profiles collapse on one shape (figs 4, 13), but the growth rate (a/b) depends on the initial
  conditions: the two x^(1/3) data sets differ by a factor 2.5 in S. Most older experiments (Carmody,
  Uberoi & Freymuth, Bevilaqua & Lykoudis, Cannon) are shown not to be in the high-Re similarity regime.
- Turbulence intensity u'max/Uo is about 1.0-1.2 in the disk wake (fig 10a) and about half that in the DNS.

Consequence for scoring: a memoryless closure predicts one S. The citable measured range is S = 0.27-0.68
(DNS to disk experiment). The ratio round wake / plane wake from the measured ranges is 0.27/0.103 = 2.6 to
0.68/0.072 = 9.4 (plane wake: Wygnanski et al. 1986, data/plane_wake_wygnanski1986).
Not used: Pope (2000) Table 5.3 is reported to list 0.51 for the Uberoi & Freymuth sphere; it could not be
checked against the printed table here, so it is not a target.

## Turbulence data added for Result 64 (from the same thesis, Johansson 2002)

The thesis PDF (turbulence-online.com/Publications/Theses/Johansson02.pdf, 143 pages) was downloaded to
data/sources/johansson2002/ (gitignored, not redistributed). Only single hot wires were used in the disk
experiment: **u' is the only turbulence component measured. No -uv, v', w' or dissipation profiles exist in the
thesis** (the DNS of Gourlay et al. is shown only as u'max/Uo). Paper 8 = "The far downstream evolution of the high
Reynolds number axisymmetric wake behind a disk. Part 1. Single point statistics" (Johansson & George).

| File | Content | Source | Reading error |
|---|---|---|---|
| `u_rms_profile_disk.csv` | u'/Uo vs r/delta*, collapsed x/D 30-150 (x/theta 110-552); both sides and the symmetrised mean | Paper 8 fig 13 (= Paper 5 fig 6) | +-0.03 by eye at 300 dpi |
| `u_rms_max.csv` | u'max/Uo vs x/theta, disk (x/theta 37-552) and DNS (x/theta 1030-8430) | Paper 5 figs 10a, 12a | +-0.02 |
| `spectrum_centreline.csv` | centreline F11/(<u^2> delta*) vs k1 delta* (Taylor, U_inf convection), median of x/D 30-150 and the station band | Paper 8 fig 17, pixel digitised by `digitize_spectrum.py` | about 2% in log F; band_max at k1 delta* 0.9-1.9 is contaminated by the -5/3 guide line |

Cross-checks: the profile peak (1.10-1.12) agrees with the separately plotted u'max/Uo plateau 1.12-1.15 (fig 10a);
the centreline value 0.92 sits below the off-axis peak, as in the paper's figures.
Spectrum: the digitised curve follows -5/3 for k1 delta* 3-15 (compensated F k^(5/3) = 0.29-0.32). Its integral over
the plotted range plus a -5/3 tail is about 0.6, not 1, so the plotted normalisation is not a plain one-sided
spectrum with unit integral (the convention is not stated in the paper); Result 64 brackets this.

Findings used:
- Disk: u'max/Uo = 1.13 constant for x/theta > 110 (S = 0.679). DNS: u'max/Uo = 0.60 constant for x/theta
  1000-8000 (S = 0.267). The intensity ratio differs by 1.9x between the two initial conditions, the growth rate by 2.5x.
- With u0 ~ x^(-2/3) and u'/u0 constant, k ~ x^(-4/3) on the axis.
- The intensity profile extends well beyond the mean deficit: u'/Uo = 0.27 at r/delta* = 2.5 where f = 0.004.
