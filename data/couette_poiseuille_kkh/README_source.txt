Plane Couette-Poiseuille flow, DNS of A. Kuroda, N. Kasagi & M. Hirata (University of Tokyo), three cases with an
interior zero-stress plane and different friction on the two walls.

Source (downloaded 2026-12-08):
  ERCOFTAC Classic Collection case 046, "Couette Flow with Plane Fixed Wall",
  http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case046
  archive: http://cfd.mace.manchester.ac.uk/ercoftac/lib/exe/fetch.php?media=cdata:case046:psct-allfiles.zip
  (files pc12_pg_wl1.dat, pc12_pg_wl2.dat, pc12_pg_wl3.dat). The same files are the THTLAB DNS database entries
  PC12__PG.WL1..3, http://thtlab.jp/DNS/dns_database.html.
References:
  Kuroda, Kasagi & Hirata, "Direct numerical simulation of turbulent plane Couette-Poiseuille flows: effect of mean
  shear on the near-wall turbulence structures", Proc. 9th Symp. Turbulent Shear Flows, Kyoto, 1993, pp. 8.4.1-8.4.6.
  Kuroda, Dr. Eng. thesis, University of Tokyo, 1990. The database header asks that any use cite the database and these
  references.

Configuration: lower wall (y = 0) FIXED, upper wall (y = 2 delta) MOVING at Uw in the direction of the pressure-driven
flow, dP/dx < 0. Spectral (Fourier-Chebyshev) DNS, box 5 pi delta x 2 delta x 2 pi delta, 128 x 97 x 128.
The flow is Poiseuille-type: the mean velocity has an interior maximum, and the shear on the moving wall has the
opposite sign to that on the fixed wall (dU/dy < 0 there).

Case parameters (imposed / as given in the file):
  file        Uw delta/nu  -(delta/(rho Uw^2)) dP/dx  Re_tau,f = u_tau_f delta/nu  Re_tau,m = u_tau_m delta/nu
  kkh_cp1.dat   1800         4.34e-3                     148                         79.0
  kkh_cp2.dat   2640         1.86e-3                     152                         49.0
  kkh_cp3.dat   3000         1.33e-3                     154                         17.7
Derived here from the profiles (not in the source):
  zero of total stress dU+/dy+ - <u'v'>+ :  y/delta = 1.556 (CP1), 1.813 (CP2), 1.974 (CP3) from the fixed wall
  (linear-stress estimate 1/G with G = a (Uw delta/nu)^2/Re_tau,f^2: 1.558, 1.782, 1.981);
  zero of -<u'v'>: y/delta = 1.573 (CP1), 1.899 (CP2), none resolved (CP3);
  maximum of U: y/delta = 1.471 (CP1), 1.659 (CP2), 1.974 (CP3).
  Wall gradients reproduce the stated friction: moving-wall dU+/dy+ = -0.282, -0.102, -0.0134 vs -(Re_tau,m/Re_tau,f)^2
  = -0.285, -0.104, -0.0132. Total stress is linear to 0.5% of the fixed-wall stress for CP1 and CP3 and to 2% for CP2
  (CP2 is the least converged case).

Columns of kkh_cp?.dat (97 Chebyshev points, cleaned from tables 4.1 of the source; budgets, spectra, correlations,
vorticity and higher moments are in the source archive and were not copied):
  y/delta   distance from the FIXED wall over the half-width (0..2)
  U+        mean velocity / u_tau_f (U+ = Uw/u_tau_f at y = 2 delta)
  u_rms+, v_rms+, w_rms+, p_rms+   rms fluctuations / u_tau_f (p over rho u_tau_f^2)
  -uv+      -<u'v'>/u_tau_f^2 (positive near the fixed wall)
All quantities are in fixed-wall wall units (u_tau_f, nu). To change to moving-wall units multiply velocities by
Re_tau,f/Re_tau,m.
