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
