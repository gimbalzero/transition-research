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
- `grid_273x193_{x,y}.txt`, `grid_137x97_{x,y}.txt`, `grid_69x49_{x,y}.txt`: the 1-D coordinate lines of
  the TMR grids `flatplate_clust2_1leveldown_273x193.p2dfmt` (from the TMR grid archive
  https://www.nasa.gov/wp-content/uploads/2026/02/flatplategrids-grids.zip),
  `flatplate_clust2_2levelsdown_137x97.p2dfmt` and `flatplate_clust2_3levelsdown_69x49.p2dfmt` (mirror).
  Tensor-product grids; extracted with `python -I extract_grid.py <file> <prefix>`, which checks the
  tensor-product property. The grids are nested (every other point of the next finer grid).

Conversions: none (values copied verbatim).

## Added 2026-12-17 (SU2 reference-code verification, `reports/turbmom_ops/solver_audit/su2_tmr_flatplate.md`)

Downloaded 2026-12-17 from the TMR mirror https://tmbwg.github.io/turbmodels/ (GitHub repository TMBWG/turbmodels,
which TMR moved to in Feb 2026) and from the NASA grid archive named above. Copied verbatim; no conversions.
- `cf_convergence_sstv.dat`, `drag_convergence_sstv.dat`: C_f(x = 0.970084071) and C_D vs grid, CFL3D and FUN3D,
  SST-Vm (page `flatplate_sst.html`, files `FlatPlate/SST/*.dat`). Finest (545x385): C_f CFL3D 0.269085355e-2,
  FUN3D 0.269054633e-2; C_D CFL3D 0.285332397e-2, FUN3D 0.2844174e-2. SST-Vm freestream (same page):
  k = 9e-9 a_inf^2, omega = 1e-6 rho_inf a_inf^2 / mu_inf (Tu = 0.039 %, mu_t/mu = 0.009).
- `cf_plate.dat` (SA) and `cf_plate_sstv.dat` (SST-Vm): C_f(x) on the plate from CFL3D and FUN3D on the 545x385 grid
  (`FlatPlate/SA/cf_plate.dat`, `FlatPlate/SST/cf_plate_sstv.dat`).
- `grid_545x385_{x,y}.txt`: the 1-D coordinate lines of `flatplate_clust2.p2dfmt` (545x385, from
  `flatplategrids-grids.zip`), extracted with `extract_grid.py` as above. The full PLOT3D grids stay in the gitignored
  `data/sources/tmr_flatplate/` (SHA-256 of the five `.p2dfmt` files is in the audit report).
- Boundary conditions, from the TMR sketch `plateBCpic.jpg` and the neutral map files `flatplate_clust2_*.nmf` in the
  same archive: symmetry on y = 0 for -0.33333 <= x < 0 (i = 1..97 on the 545 grid), adiabatic no-slip wall for
  0 <= x <= 2 (449 points), inflow Pt/Pref = 1.02828 and Tt/Tref = 1.008, outflow p/pref = 1, farfield Riemann on
  y = 1; T_ref = 540 R.

Terms of use found: the TMBWG/turbmodels repository is released under CC0 1.0 (its `LICENSE` file); the TMR content is
a work of the US Government (NASA Langley) and the site asks to be cited as the source. Cite as above (Rumsey et al.,
NASA Turbulence Modeling Resource), with the mirror URL.

## Added 2026-12-19 (Wilcox 2006 k-ω in SU2, patch 0002; `reports/turbmom_ops/solver_audit/su2_kw06.md`)

Downloaded 2026-12-19 from the TMR mirror https://tmbwg.github.io/turbmodels/ (page `flatplate_w06.html`,
"Wilcox2006-klim-m Expected Results"; files `FlatPlate/W06/*.dat`). Copied verbatim; no conversions.
- `cf_convergence_w06.dat`: C_f(x = 0.970084071) vs grid, CFL3D and FUN3D (same bytes as
  `data/tmr_sa_kw06_verification/w06_cf_convergence_x097.dat`). Finest (545x385): CFL3D 0.271510473e-2, FUN3D
  2.717700787e-3.
- `drag_convergence_w06.dat`: C_D vs grid. Finest: CFL3D 0.29030108870e-2, FUN3D 0.2895669e-2.
- `cf_plate_w06.dat`: C_f(x) on the plate, CFL3D and FUN3D, 545x385.
- `mut_0.97_w06.dat`, `w06_omega_k.dat`, `flatplate_u+y+_w06.dat`: μ_t, k, ω and u⁺(y⁺) at x = 0.97 (CFL3D; FUN3D
  where given), 545x385.
- Model variant (page text): Wilcox2006-klim-m = Wilcox (2006) k-ω (wilcox.html) with the k production limited to
  20 β* ρ ω k, P = μ_t S² and the 2/3 ρk term dropped in momentum and energy. Freestream as SST-Vm: k = 9e-9 a_inf²,
  ω = 1e-6 ρ_inf a_inf²/μ_inf (μ_t/μ = 0.009). Codes: CFL3D and FUN3D, Roe, UMUSCL, first-order turbulence advection.
