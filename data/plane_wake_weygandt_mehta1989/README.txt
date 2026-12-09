Weygandt, J.H. & Mehta, R.D. 1989 "Asymptotic behavior of a flat plate wake", JIAA TR-95,
Stanford University (NASA-CR-185917), open on NASA NTRS:
  https://ntrs.nasa.gov/api/citations/19890019956/downloads/19890019956.pdf
The PDF itself is not redistributed. Values below were digitised by eye from the scanned figures
(page rendered at 200 dpi, axis ticks used for calibration; reading error about +-1 px, i.e.
+-0.7 in (U_e/U_0)^2 and (b/theta)^2 and +-0.001 in the peak stresses).

Generator: smooth splitter plate, both boundary layers tripped (1.5 mm wire 15 cm upstream of the
trailing edge), U_e = 15 m/s both sides, zero pressure gradient. Trailing-edge boundary layer
(Fig. 1 table): delta = 0.85 cm (printed "85cm"), theta_0 = 0.09 cm, c_f = 0.0048, H = 1.46,
so Re_theta0 = 15 m/s x 0.09 cm / 1.5e-5 m^2/s = 900. Wake: theta = 0.178 cm (x_max = 189.4 cm at
x/theta = 1064), Re_theta = 1750, b_max = 3.43 cm.
b = FULL wake width between the two half-deficit points (Fig. 1 sketch), so y_1/2 = b/2.
U_0 = centreline velocity deficit. x measured from the trailing edge.

stations_mean.dat : mean-flow stations (Figs. 3 and 4; station values from the Fig. 2 legend)
  x/theta   (U_e/U_0)^2   (b/theta)^2
stations_turb.dat : peak Reynolds stresses (Figs. 11-14, "present data"; turbulence stations)
  x/theta   (u'^2/U0^2)max   (v'^2/U0^2)max   (w'^2/U0^2)max   (u'v'/U0^2)max

Derived (validation/turbmom_wake.py): S = (U_e/U_0) dy_1/2/dx from consecutive stations,
0.079 (x/theta 351-464), 0.085 (464-750), 0.085 (750-1093).
