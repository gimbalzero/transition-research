Plane channel with uniform wall injection on one wall and equal suction on the other: an asymmetric channel with
different friction on the two walls. DNS of Y. Sumitani & N. Kasagi (University of Tokyo), THTLAB database code
CH122_BS.WL1 (released 4 Dec 1994).

Source (downloaded 2026-12-08): http://thtlab.jp/DNS/CH122_BS.WL1 (index: http://thtlab.jp/DNS/dns_database.html).
References (as listed in the database file): Y. Sumitani & N. Kasagi, "Direct numerical simulation of turbulent
transport with uniform wall injection and suction", AIAA J. 33 (12), 1995; and "A direct numerical simulation of
turbulent channel flow with injection and suction", AIAA Paper 93-3101 (1993). Both paywalled; the numbers here come
from the database file only. (Paper read 2026-12-22: it is AIAA J. 33 (7), 1220-1228, doi 10.2514/3.12363, not no. 12; it
prints C_f = 6.29e-3 on the injection and 1.27e-2 on the suction wall, as these data give.) The database header asks that any use cite the database and the paper.

Configuration: Fourier-Chebyshev DNS, 5 pi delta x 2 delta x 2 pi delta, 128 x 128 Fourier modes and Chebyshev order 96 (output on 145 points). Mean
wall-normal velocity V = v0 everywhere, v0/u_tau = 0.05 (v0/Um = 0.0034): fluid is blown in at the injection wall
(y = 0) and removed at the suction wall (y = 2 delta). Re_tau = delta u_tau/nu = 150 where u_tau is the average over the
two walls in the sense u_tau^2 = (u_tau_i^2 + u_tau_s^2)/2 (checked: the two wall gradients average to 1.001);
Re_m = 2 delta Um/nu = 4357. Passive scalar (Pr 0.71) also in the source, not copied.
Per-wall friction (from the y+ ranges of the wall-scaled tables in the source):
  injection wall: u_tau_i/u_tau = 0.8146, Re_tau,i = delta u_tau_i/nu = 122.2
  suction wall:   u_tau_s/u_tau = 1.1570, Re_tau,s = 173.6
Zero of the turbulent + viscous stress dU/dy - <u'v'>: y+ = 228 from the injection wall (y/delta = 1.52), at the zero
of <u'v'>; the velocity maximum is at y+ = 222 (y/delta = 1.48). Note that here the total momentum flux also contains
the mean convection v0 U, so dU/dy - <u'v'> is NOT linear in y; dU/dy - <u'v'> - v0 (U - U_wall) is (to 0.2%).

Columns of sumitani_kasagi_bs.dat (all in average-u_tau wall units, y from the INJECTION wall, 0..300):
  y+, U+, u_rms+, v_rms+, w_rms+, p_rms+ (p over rho u_tau^2),
  -uv+ = -<u'v'>/u_tau^2 with v positive away from the injection wall. SIGN FLIPPED from the source column "-uv_gl",
  which holds the opposite sign (the momentum balance above fixes the sign).
The source also gives the same profiles in injection-wall and suction-wall units and full stress/scalar budgets.
Caveat for use as a test: wall transpiration changes the near-wall layer itself (mean convection through the viscous
sublayer), so this is not a pure test of the eddy-length split at the zero-stress plane.
