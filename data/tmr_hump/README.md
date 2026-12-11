# NASA TMR 2-D wall-mounted hump (no plenum): grid and SA reference results

Source: NASA Langley Turbulence Modeling Resource (TMR), case 2DWMH "2D NASA Wall-Mounted Hump Separated Flow
Validation Case", pages "Grids (no plenum)" and "SA Model Results (no plenum)", taken on 2026-12-11 from the mirror
https://tmbwg.github.io/turbmodels/ (nasahump_val.html, nasahump_grids.html, nasahump_val_sa.html; the primary site
turbmodels.larc.nasa.gov was unreachable). Grid from the TMR archive
https://www.nasa.gov/wp-content/uploads/2026/02/nasahump-grids.zip (Nasahump_grids/). US Government work (NASA),
distributed openly by TMR.

Experiment behind the case (not used for scoring here; see data/hump_greenblatt2006): Greenblatt, D., Paschal, K. B.,
Yao, C.-S., Harris, J., Schaeffler, N. W. & Washburn, A. E., "Experimental investigation of separation control
Part 1: baseline and steady suction", AIAA J. 44(12), 2820-2830, 2006, doi:10.2514/1.13817.

Case (as stated on the pages and in the CFL3D input file): chord c = 1, Re_c = 936,000, M = 0.1 (CFL3D, FUN3D are
compressible codes run "essentially incompressible"). Bottom wall viscous over the whole length (inflow plane
x/c = -6.39 to outflow x/c = 4); upper boundary an inviscid (slip) wall contoured to approximate the end-plate
blockage; inflow: total pressure and temperature (CFL3D BC 2009, Pt/p_inf = 1.0070, Tt/T_inf = 1.0020, i.e. the
free-stream total state at M = 0.1); outflow: static pressure p/p_inf = 0.99962 (BC 2002). SA freestream
nu~/nu = 3. TMR: "The CFD codes predict the flow separation to occur near x/c = 0.661 and reattachment near
x/c = 1.26-1.27 (in experiment these were 0.665 and 1.1)"; results on the 817x217 grid; "thorough grid studies were
not performed ... representative, but not truth".

Files (verbatim TMR copies)
- `hump2newtop_noplenumZ409x109.p2dfmt.gz`: 2-D PLOT3D grid, 409 x 109 points (formatted, one block; i streamwise,
  j wall-normal, j = 1 is the bottom wall). The coarser TMR levels 205x55 and 103x28 are exactly every 2nd and 4th
  point of it (checked on download: max |difference| = 0), so they are not stored. The 817x217 and 1633x433 grids
  are in the archive above (2.1 MB and 8.7 MB gzipped), not committed.
- `hump2newtop_noplenumZ409x109.nmf`: TMR neutral map file (boundary-condition patches of the 3-D version).
- `nasahump_cfl3d_cf_noplenum_sa.dat`: CFL3D SA bottom-wall C_f vs x/c, 817x217 grid. Zero crossings (linear
  interpolation): separation x/c = 0.6609, reattachment x/c = 1.2667 (plus a tiny bubble at the hump leading edge,
  -0.0060 < x/c < 0.0042).
- `nasahump_cfl3d_cp_noplenum_sa.dat`: CFL3D SA bottom-wall C_p vs x/c, 817x217 grid. The file header says the C_p
  has been shifted by -0.015 to match the experimental reference upstream; the solver comparison undoes the shift.
- `nasahump_cfl3d_typical_noplenum_sa.inp`: the typical CFL3D input file (boundary conditions and their data).

Used by `validation/turbmom_rans2d_curv_hump*.py` (incompressible equivalent of the boundary conditions: see
`validation/turbmom_rans2d_curv_hump_common.py`).
