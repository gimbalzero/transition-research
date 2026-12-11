# NASA TMR 2-D zero-pressure-gradient flat plate: SA verification references and grids

Source: NASA Langley Turbulence Modeling Resource (TMR), case VERIF/2DZP, pages "2D Zero Pressure Gradient
Flat Plate Verification Case" and "SA Expected Results". turbmodels.larc.nasa.gov was unreachable on
2026-12-11 (503 / certificate for a redirect host), so the files were taken from the TMR mirror maintained
by the Turbulence Model Benchmarking Working Group, https://tmbwg.github.io/turbmodels/ (files
`flatplate.html`, `flatplate_sa.html`, `flatplate_grids.html`, `FlatPlate/SA/*.dat`,
`FlatPlate_validation/cf_incomp_results_sa.dat`, `FlatPlate/Grids/*.p2dfmt`). US Government work (NASA).
Cite as: Rumsey, C. L., et al., NASA Turbulence Modeling Resource, https://turbmodels.larc.nasa.gov.

Case (as stated on the pages): M = 0.2, Re = 5 million per unit length, plate (adiabatic no-slip wall) from
x = 0 to 2, symmetry on y = 0 for -0.33333 < x < 0, domain top y = 1 (farfield Riemann), inflow total
pressure/temperature, outflow static pressure. Body reference length 2: C_D = (1/2) int_0^2 C_f dx.
SA freestream nu~/nu = 3. CFL3D and FUN3D used first-order advection for the turbulence model.
Five nested grids 35x25 ... 545x385 (N = 816 ... 208896 cells).

Files
- `cf_convergence.dat`: C_f at x = 0.970084071 vs grid, CFL3D and FUN3D, compressible (M = 0.2), SA.
  Finest grid (545x385): CFL3D 0.270562e-2, FUN3D 0.270540e-2.
- `drag_convergence.dat`: C_D vs grid, same codes. Finest: CFL3D 0.285985e-2, FUN3D 0.2852469e-2.
- `cf_incomp_results_sa.dat`: C_f at x = 0.97 vs grid from incompressible codes (FUN3D incompressible,
  SC/TETRA), SA. FUN3D incompressible: 545x385 2.729090e-3, 273x193 2.728461e-3, 137x97 2.726642e-3,
  69x49 2.720381e-3. No incompressible drag is given on the page.
- `grid_137x97_{x,y}.txt`, `grid_69x49_{x,y}.txt`: the 1-D coordinate lines of the TMR grids
  `flatplate_clust2_2levelsdown_137x97.p2dfmt` and `flatplate_clust2_3levelsdown_69x49.p2dfmt`
  (tensor-product grids; extracted with `python -I extract_grid.py <file> <prefix>`, which checks the
  tensor-product property). The 273x193 file is only on GitHub as a gzip and was not fetched; the
  validation script uses the 137x97 grid bisected in both directions instead (not identical to TMR's
  273x193, which has the same points at every other index but its own intermediate points).

Conversions: none (values copied verbatim).
