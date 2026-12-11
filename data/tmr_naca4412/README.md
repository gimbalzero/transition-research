# NASA TMR 2-D NACA 4412 trailing-edge separation (case 2DN44): C-grid and SA reference results

Source: NASA Langley Turbulence Modeling Resource (TMR), case 2DN44 "2D NACA 4412 Airfoil Trailing Edge Separation",
pages naca4412sep_val.html, naca4412sep_grids.html and naca4412sep_val_sa.html, taken on 2026-12-11 from the mirror
https://tmbwg.github.io/turbmodels/ . Grids from the TMR archive
https://www.nasa.gov/wp-content/uploads/2026/02/naca4412sep-grids.zip ; the CFL3D files from the TMBWG repository
(NACA4412sep_validation/). US Government work (NASA), distributed openly by TMR. Experiment behind the case (the
measured target, not used here): data/naca4412_coles_wadcock1979.

Case (pages and input files): NACA 4412 with the thickness term 0.1015 x^4 replaced by 0.1036 x^4 (sharp trailing
edge at x = 1), chord 1, alpha = 13.87 deg, Re_c = 1.52e6, M = 0.09 (CFL3D and FUN3D are compressible codes run
"essentially incompressible"), fully turbulent, SA freestream nu~/nu = 3. Single-block C-grid, far field at 100
chords; boundary conditions in the neutral map file: viscous wall on the airfoil, one-to-one connection on the wake
cut (j = 1, i = 1..97 meets i = 449..353), Riemann far field elsewhere (CFL3D BC 1003; no point-vortex correction is
stated). TMR: "thorough grid studies were not performed for validation cases such as this one ... representative,
but not truth"; results on the 897x257 grid.

Reference numbers (SA page, 897x257): CFL3D C_L = 1.7210, C_D = 0.02861 (C_Dp 0.02156, C_Dv 0.007042); FUN3D
C_L = 1.7170, C_D = 0.02947 (C_Dp 0.02246, C_Dv 0.007006). Upper-surface separation from the CFL3D C_f file
(first + to - zero crossing, linear interpolation, computed here): x_sep/c = 0.789.

Files (verbatim TMR copies)
- `n4412_449-129.p2dfmt.gz`: 2-D PLOT3D grid 449 x 129 (formatted, one block; i wraps from the lower downstream far
  field, along the lower surface, around the leading edge, along the upper surface to the upper downstream far
  field; j away from the wall; 257 points on the airfoil, 97 on each wake half). The levels 225x65 and 113x33 are
  exactly every 2nd and 4th point of it (checked on download: max |difference| = 0), so they are not stored. The
  897x257 (3.5 MB) and 1793x513 (14 MB) grids are in the archive above, not committed.
- `n4412_449-129.nmf`: TMR neutral map file (boundary patches of the 3-D version).
- `n4412_cfl3d_cp_sa.dat`: CFL3D SA surface C_p vs x/c, 897x257 grid (513 points, both surfaces).
- `n4412_cfl3d_cfupper_sa.dat`: CFL3D SA upper-surface C_f vs x/c, 897x257 grid (positive for flow towards the
  trailing edge).
- `n4412_cfl3d_typical_sa.inp`, `fun3d.nml_typical_sa`: the codes' input files (boundary conditions, scheme: CFL3D
  kappa = 1/3 upwind-biased, no limiter).

Conversions: none (all quantities are already normalised by chord and free-stream conditions; C_p and C_f use the
free-stream dynamic pressure).
