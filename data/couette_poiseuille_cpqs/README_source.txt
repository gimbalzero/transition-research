Mean-velocity and Reynolds-stress PROFILES for the zero-skin-friction plane Couette-Poiseuille DNS of
G. N. Coleman, S. Pirozzoli, M. Quadrio & P. R. Spalart (CPQS), "Direct numerical simulation and theory of a
wall-bounded flow with zero skin friction", Flow Turbulence Combust. 99, 553-564 (2017), doi 10.1007/s10494-017-9834-x
(open access copy: https://re.public.polimi.it/bitstream/11311/1031396/6/COLEG_OA_01-17.pdf). The case parameters
(Table 1) are already in data/couette_poiseuille/coleman2017_table1.dat; this directory adds the profiles.

Source (downloaded 2026-12-08): NASA Turbulence Modeling Resource, "2-D Couette-Poiseuille Flow with Zero Wall Skin
Friction - DNS", data provided by G. Coleman:
  https://turbmodels.larc.nasa.gov/Other_DNS_Data/couette_poiseuille_zero_cf.html
  files .../Other_DNS_Data/Couette_poiseuille_zero_cf/READMEv1.txt and CP0.dat (Tecplot ASCII, six zones).
  turbmodels.larc.nasa.gov currently serves a mismatched TLS certificate; the identical files were fetched from the
  official GitHub mirror https://tmbwg.github.io/turbmodels/Other_DNS_Data/Couette_poiseuille_zero_cf/CP0.dat
Only "Case C" (spectral code C of the paper) is posted; other cases are available from the first author on request.

Configuration: walls at y = -h (FPG wall, moving at -Uw, carries all the friction) and y = +h (APG wall, moving at +Uw,
mean shear tuned to ~0). Re = Uw h/nu. Box 4 pi h x 2h x 2 pi h. The zero-stress plane is AT the APG wall (by design),
so the eddies on the FPG side span the whole gap 2h.

Files (one per source zone; 257 points, 385 for C12000a; y from -1 to +1):
  file               Re     u_tau/Uw  Re_tau,FPG  tau_APG/tau_FPG  -(dP/dx)h/(rho Uw^2)   paper (Table 1 / Fig. 2)
  cpqs_C3000a.dat    3000   0.09379   281.4       -1.23e-3         0.004406             C3000: -1.2e-3, 0.0044000, h+ 281
  cpqs_C3000b.dat    3000   0.09386   281.6       -2.56e-3         0.004414             (second averaging of C3000)
  cpqs_C6000a.dat    6000   0.08762   525.7       +3.37e-3         0.003827             C6000a: +3.4e-3, 0.0038240, h+ 526
  cpqs_C6000b.dat    6000   0.08868   532.1       -1.51e-3         0.003941             C6000b: -1.5e-3, 0.0039440
  cpqs_C12000a.dat  12000   0.08161   979.3       +6.49e-3         0.003310             C12000a: +6.5e-3, 0.0032894, h+ 979
  cpqs_C12000b.dat  12000   0.08313   997.6       +1.62e-3         0.003452             C12000b: +1.6e-3, 0.0034514, h+ 998
  (u_tau, Re_tau and the stress ratio from the wall gradients in the file; the pressure gradient from a linear fit of
  the total stress, which is linear to 0.1-0.2% of the FPG wall stress. C12000a's fitted gradient is 0.6% above the
  Table 1 value; all other numbers agree with the paper.) The paper combines the a/b pair at Re = 6000 and 12000
  linearly to estimate the exact dU/dy = 0 profile at the APG wall.

Columns:
  y/h                 -1 = FPG wall, +1 = APG wall
  U/Uw                mean velocity (walls at -1 and +1)
  u_rms/Uw, v_rms/Uw, w_rms/Uw
  -<u'v'>/Uw^2        Reynolds shear stress. SIGN FLIPPED from the source: the source column is labelled "-u'v'" but
                      holds +<u'v'> (negative where dU/dy > 0); checked by the momentum balance
                      d/dy[(1/Re) dU/dy - <u'v'>] = dP/dx.
  (dU/dy) h/Uw        mean shear as given in the source. Wall stress: tau_w/(rho Uw^2) = (dU/dy h/Uw)/Re.
Units note for C12000a/b: the source file uses a velocity unit in which the walls move at -1.141 and +1.004 (the wall
speeds were re-adjusted when the Re = 6000 field was projected to Re = 12000, paper section 2). With Uw = (1.004 +
1.141)/2 = 1.0725 source units and Re = 12000 = Uw h/nu, the file reproduces the paper's h+ = 979/998 and u_tau/Uw =
0.0816/0.0832 exactly, so velocities were divided by 1.0725 and shifted (Galilean, +0.0685 source units) so that the
walls are at -Uw and +Uw. Re = 3000 and 6000 needed no change except the uv sign.
