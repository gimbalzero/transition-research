# 2-D steady incompressible RANS on body-fitted structured grids (infrastructure): `src/turbmom/rans2d_curv.py`

Status: infrastructure for the "Separated flows" family (planner item `rans2d-curvilinear`). No new physics, no
tuning, no project closure used. Branch `research/turbmom-infra-rans2d-curv`. All numbers are PROVISIONAL until
verification.md records PASS.

## Summary

- New module `src/turbmom/rans2d_curv.py` (rans2d.py untouched; no default changed): steady 2-D incompressible RANS
  on single-block body-fitted structured grids, collocated finite volumes with Rhie-Chow coupling, the same coupled
  Picard / SuperLU / Anderson outer iteration and the same closure interface as rans2d, Spalart-Allmaras (SA-noft2)
  reused from rans2d by subclassing.
- Scheme order (laminar, exact solutions): Kovasznay flow on a sinusoidally distorted grid: velocity L2 error falls
  at order 2.04-2.17 (u) and 1.89-2.17 (v); pressure L2 at 1.40-1.43 (its largest errors sit in the boundary cells).
  Poiseuille on a sheared (parallelogram) periodic grid: order 2.00.
- Cartesian identity with rans2d (periodic channel, Re_tau 550, SA, two grids): C_f agrees to 6.5e-8 / 7.6e-8 at
  iteration tolerance 1e-8 and to 3.7e-10 / 1.8e-9 at 1e-10, i.e. the two codes solve the same discrete equations.
  These difference sizes depend on the rounding path (CI runner: 8.2e-11 / 2.9e-8 at 1e-8), so since 2026-12-11 the log
  states them only as within fixed bounds (|C_f rel diff| < 1e-6, du < 1e-6, dnu~ < 1e-5, |v| < 1e-8). On some rounding
  paths (numpy AVX-512 kernels disabled; 4 of 24 solves with the initial SA state perturbed by 1e-13) one of the two
  codes misses its stop test on the 96-cell grid at SA cfl 1 with Anderson 8, and the log row then reads 'no' / 'NO'
  (see the script's docstring).
- NASA TMR hump, SA, TMR grids 205x55 and 409x109 vs CFL3D (817x217): separation x/c 0.6624 / 0.6615 (CFL3D
  0.6609: +0.24% / +0.09%), reattachment 1.2732 / 1.2680 (CFL3D 1.2667: +0.51% / +0.10%); grid change -0.14% /
  -0.41%. PASS on the task's 2% standard. C_f and C_p along the wall follow CFL3D (table below); one stated gap: the
  upstream C_p level is 0.0036 below CFL3D's (reference-pressure definition, see the hump section).
- Periodic hill Re_h 10595 (capability, no code reference exists in the repo): runs (x-periodic, body force rescaled until the crest bulk velocity is 1) on our own algebraic grid: SA gives separation x/h 0.236 / 0.222 and reattachment 7.731 / 7.757 on 96x64 / 192x128; reattachment grid change +0.34%, separation -5.7% (not grid-converged at 2%). As expected for SA, the bubble is far longer than the DNS/LES 4.51-4.69 (a closure property, not a code check).
- Cost on one core: 0.29-0.36 s per outer iteration at 205x55 (11k cells) and 1.0-1.1 s at 409x109 (44k cells) with
  the reused-LU GMRES option (direct LU each iteration: 0.43 s and about 3.2 s). The hump replay takes about 9 min
  for both grids.

## Design

| Item | Choice |
|---|---|
| Module | new `src/turbmom/rans2d_curv.py`; imports `WALL/INLET/OUTLET/SYM`, `Laminar`, `SA` and the van Leer face function `_tvd` from `rans2d.py`, which is unchanged; no default anywhere changed |
| Grid | one structured block of quadrilaterals given by its vertices X[i, j], Y[i, j] (i along the wall, j away from it, right-handed); `read_plot3d_2d` reads TMR PLOT3D files; `cartesian_vertices` builds a tensor grid; periodic in i optional (shift vector from the end columns) |
| Variables | collocated: u, v, p and the turbulence scalars at cell centroids |
| Pressure-velocity coupling | momentum interpolation (Rhie-Chow): F_f = u_bar_f . S_f - D_f [(p_N - p_P) - grad(p)_bar_f . d_PN], D_f = (V/a_P)_f |S|^2/(S . d). a_P excludes the pseudo-time term, so the steady solution does not depend on the pseudo-time step; D_f = 0 at non-periodic boundary faces |
| Coupled solve | as rans2d: momentum and continuity in one sparse system per outer iteration (Picard: mass fluxes and nu_t lagged), SuperLU; optional `lu_reuse=k` keeps the LU factor for k iterations and solves by GMRES preconditioned with it (same fixed point, less cost); optional Anderson mixing; local pseudo-time term a_P/CFL |
| Convection | first-order upwind implicit plus deferred correction to rans2d's limited (van Leer) face value, applied along grid lines with distances along the line. The diagonal carries minus the cell's net mass outflow (zero at convergence), which keeps the upwind operator diagonally dominant while the iterate's fluxes are not yet divergence-free (without it the first Picard step on the hump grid produced u = 7.5) |
| Diffusion | full stress (nu + nu_t)(grad u + grad u^T); (nu + nu_t)|S|^2/(S . d)(phi_N - phi_P) implicit, non-orthogonal correction and the transpose part (nu_t only, as rans2d) lagged; face viscosity = arithmetic mean (as rans2d) |
| Gradients | vertices: Green-Gauss on the dual cell through the four surrounding cell centres (exact for linear fields on any grid); cells: mean of the four vertex gradients; faces: mean of the two end vertices; closure scalars: central differences in index space with the chain rule (`central_grad`). On a Cartesian grid these reduce to rans2d's staggered corner-averaged velocity differences and to its central scalar difference |
| Face pressure and velocity | midpoint plus a lagged gradient correction to the face centre (exact for linear fields); the velocity correction is off at WALL and SYM faces, whose normal flux the ghost relation fixes exactly |
| Boundaries | one ghost ring; ghost centres are mirror images across the face (periodic images if periodic). Every ghost value is a sparse linear function of the unknowns plus boundary constants, so symmetry planes (which couple u and v) and corner ghosts are uniform. WALL: no slip (optional wall velocity); INLET: Dirichlet velocity at the foot of the perpendicular from the cell centre (`boundary_points`), or a total pressure p0 (speed sqrt(2(p0 - p_face)) normal to the face, updated each outer iteration and relaxed by `p0_relax`); OUTLET: static pressure at the face, zero-gradient velocity and scalars; SYM: slip. Pressure at walls, inlets and symmetry planes: linear extrapolation with the lagged cell gradient (`p_extrap=True`) |
| Wall distance | exact distance to the WALL faces (polyline; k-d tree preselection), periodic images included |
| Closure interface | rans2d's: `names`, `init(sol)`, `nut(sol, st, grads)`, `step(sol, st, grads)`, with `Solver.scalar_step` (same signature), `scalar_map` (`.values()` gives the ghost-extended field), `wall_dist`, `nu`, `grads()` (same keys: dudx, dvdy, dudy, dvdx, vort, S2, uc, vc). Closures that also index Cartesian arrays (`xce`, `dx`) need a small subclass |
| SA | subclass of rans2d's SA (same `_terms`, same steady equations, SA-noft2 with the TMR negative-S~ treatment); gradient of nu~ from `central_grad`, pseudo-time rate from the face mass fluxes. Stepping option `linearize="full"` (default in this module) moves max(-dS/dnu~, 0) of the whole local source to the implicit side; rans2d's stepping (`"destruction"`) limit-cycles at the hump's leading edge (next to the inflow, chi about 3, fv2 < 0) at any useful pseudo-time step |
| Not ported | rans2d's KOmega2006 (it indexes Cartesian arrays); solid blocks (not needed with body-fitted grids) |

## Verification table

| # | Case | Quantity | Reference | Coarse | Fine | Error (fine) | Change | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1a | Kovasznay Re 40, distorted grid (amplitude 0.05), Dirichlet velocity | L2 error u; v; p | exact | n 32: 2.52e-3; 1.03e-3; 5.17e-3 | n 64: 6.11e-4; 2.78e-4; 1.92e-3 | order 2.04; 1.89; 1.43 | - | PASS (velocity second order; pressure 1.4) |
| 1b | Kovasznay, uniform grid | L2 error u; v; p | exact | n 32: 1.94e-3; 7.65e-4; 4.60e-3 | n 64: 4.31e-4; 1.90e-4; 1.61e-3 | order 2.17; 2.01; 1.52 | - | PASS |
| 1c | Poiseuille, periodic, sheared grid x = xi + 0.3 y | max error of u / u_max | exact | ny 20: 2.50e-3 | ny 40: 6.25e-4 | order 2.00 | - | PASS |
| 2 | Channel Re_tau 550, SA, Cartesian | C_f vs rans2d, same grid | rans2d 0.005914788 (96 cells), 0.005899290 (192) | tol 1e-8: -6.5e-8 / +7.6e-8 | tol 1e-10: -3.7e-10 / -1.8e-9 | falls with the tolerance | - | PASS (identical to solver tolerance) |
| 3a | TMR hump, SA | separation x/c | CFL3D 0.6609 (817x217) | 0.6624 (205x55) | 0.6615 (409x109) | +0.09% | -0.14% | PASS |
| 3b | same | reattachment x/c | CFL3D 1.2667 | 1.2732 | 1.2680 | +0.10% | -0.41% | PASS |
| 3c | same | C_f at x/c = -2.14 (reference station) | CFL3D 0.002813 | 0.002867 | 0.002843 | +1.1% | -0.8% | within 2% |
| 3d | same | C_f at x/c = 1.0 (in the bubble) | CFL3D -0.001430 | -0.001329 | -0.001397 | -2.3% | +5.1% | not grid-converged at 2% |
| 3e | same | C_p at x/c = 0.5 (suction peak region) | CFL3D -0.8426 (file shift undone) | -0.8501 | -0.8472 | -0.0046 in C_p | 0.003 | consistent with the level offset below |

Order: log2 of the error ratio between grids n and 2n. Channel identity: rans2d's own discrete equations are
reproduced (vertex-averaged velocity gradients = rans2d's corner-averaged staggered differences, central scalar
gradients, same face viscosities and wall ghosts), so the remaining difference is the iteration error of the two
runs; it falls 100-fold when the tolerance falls 100-fold. The C_p column of the log also shows a level offset:
upstream C_p is -0.0066 against CFL3D's -0.0030 (x/c = -2.14) and -0.0090 against -0.0055 (x/c = -1); the
difference (about 0.0036) is nearly uniform along the wall, so it is a reference-pressure offset, not a shape error.
Our p_inf is the free-stream static pressure implied by the inflow total pressure (p0 - 1/2); CFL3D's is the
normalising free-stream pressure, and the TMR page says its reference pressure "is different from the experiment".
Compressibility at M 0.1 (p0 - p exceeds q by M^2/4 = 0.25%) is a further small difference. Not corrected.

Hump details (log `validation/turbmom_rans2d_curv_hump.log`): incompressible equivalent of CFL3D's boundary
conditions = inflow total pressure p0 = 0.52803 (U_inf = 1), outflow p = 0 (outlet-core speed 1.02765 from CFL3D's
Pt/p_inf = 1.0070 and p_out/p_inf = 0.99962 at M 0.1); inflow speed found 0.9902 (205x55) and 0.9890 (409x109).
Both grids show the main bubble only (two C_f zeros in 0.3 < x/c < 1.6); CFL3D's tiny bubble at the hump leading
edge (-0.006 < x/c < 0.004, C_f about -1e-4) is not resolved (C_f 0.00008 and 0.000005 there, falling with the
grid). Iteration checkpoints on 409x109 (development run, same settings): separation and reattachment were identical to
5 digits at iteration tolerances 1e-5, 1e-6, 1e-7 and 1e-8, so the reported values carry no iteration error.

## Runtimes (one core, OMP_NUM_THREADS=1)

| Script / case | Iterations | Wall time | Per outer iteration |
|---|---|---|---|
| turbmom_rans2d_curv_order.py (Kovasznay 6 grids, Poiseuille 3) | 21-34 each | about 15 s | - |
| turbmom_rans2d_curv_channel.py (both codes, 2 grids, 3 tolerance/stepping rows) | 1400-4300 each | not timed separately; it replayed inside the 3-job verify_logs run (all three scripts finished in under 15 min) | 4 x 96/192 cells: < 0.01 s |
| turbmom_rans2d_curv_hump.py, 205x55 from uniform flow | 231 (fixed inflow) + 142 (p0 inflow) | 134 s | 0.36 s (lu_reuse 10; direct LU 0.43 s) |
| same, 409x109 from the injected 205x55 solution | 346 | 387 s | 1.12 s (lu_reuse 10; direct LU about 3.2 s) |
| turbmom_rans2d_curv_hill.py (96x64, then 192x128) | 678 (96x64, 8 force updates) + 470 (192x128) | 185 s + 512 s | 0.27 s; 1.09 s |
| tests/test_rans2d_curv.py (6 tests) | - | 31 s | - |

The direct LU (SuperLU, COLAMD ordering) is 90-95% of the cost. Orderings tried on the hump matrices: COLAMD 0.40 s,
MMD_ATA 0.41 s, cell-interleaved (u, v, p) COLAMD 0.35 s, MMD_AT_PLUS_A 158 s (205x55). An extrapolation to
817x217 (176k cells, 530k unknowns) gives 20-30 s per factorisation: not affordable for routine verification.

## Convergence notes (what failed on the way, and the fixes kept)

- Plain Picard on the hump diverged in two iterations: the iterate's mass fluxes over the curved wall are not
  divergence-free and the conservative upwind operator lost diagonal dominance. Fix: the diagonal carries minus the
  cell's net outflow (zero at convergence).
- SA alone (frozen velocity) limit-cycled at the leading-edge inflow cells at any SA pseudo-time step >= 0.5 x the
  default: the explicit production has a strongly negative derivative there (chi about 3.5, fv2 < 0). Fix: whole
  local source linearised (`linearize="full"`); rans2d's stepping kept as an option and used for the channel identity.
- The limited (van Leer) deferred correction gives 2-cycles in plain Picard (also in rans2d); Anderson mixing
  (depth 8) removes them, as in rans2d.
- The total-pressure inflow is unstable during the start-up transient (inflow speed ran to 33). Fix: phase 1 with a
  fixed inflow speed, then the p0 update relaxed by 0.1 per iteration.
- Restricting the face-velocity skew correction to interior faces broke second order on skewed grids with Dirichlet
  inflow (boundary data sit at the foot of the perpendicular, not the face centre); applying it everywhere put a
  spurious 5e-5 mass flux through walls. Kept: on at interior, periodic, inlet and outlet faces, off at walls and
  symmetry planes.
- A body-force controller acting every outer iteration (periodic hill) diverged with Anderson mixing, since the force
  is outside the mixed state. Kept: converge at fixed force, rescale the force by U_b^-2, repeat (warm start).

## Limitations

- Single structured block, quadrilateral cells, right-handed index order; no C-grid branch cut, no multi-block, no
  solid blocks.
- Steady only; incompressible only (the TMR hump references are compressible codes at M 0.1).
- Pressure converges at order 1.4 (L2) in the all-Dirichlet Kovasznay test; the largest errors are in boundary
  cells (linear pressure extrapolation to the boundary with a lagged gradient).
- Dirichlet boundary data that vary along a boundary must be given at `boundary_points(side)` (the foot of the
  perpendicular from the cell centre) for second order on skewed grids; uniform inflow and walls are unaffected.
- Turbulence convection first order (as in rans2d and the TMR reference runs); momentum second order except at
  faces whose stencil leaves the ghost ring.
- Only SA is ported; KOmega2006 needs a subclass like SA's (gradients via `central_grad`, rates via `conv_rate`).
- Cost: the direct LU limits routine use to about 50k cells (409x109 at 1 s per iteration).

## What remains for the other separated-flow cases

| Case | Status | What is missing |
|---|---|---|
| Periodic hill, Re_h 10595 | runs: set-up in validation/turbmom_rans2d_curv_hill_common.py (ERCOFTAC polynomial contour, algebraic grid bent to the wall normal near the floor, body force rescaled by U_b^-2 between warm-started solves). SA: x_sep/h 0.236 / 0.222, x_reat/h 7.731 / 7.757 (96x64 / 192x128); reattachment converged (+0.34%), separation not (-5.7%: it needs a finer streamwise grid at the crest, e.g. 384x128, about 4 s per iteration). U_b ends at 0.99995 on the fine grid (the force loop's last check precedes the final tight solve) | No solver-vs-solver reference is committed (TMR has none for this case); a published SA result on a stated grid would give the code check that the hump has. The ERCOFTAC/Breuer grids are not committed (the algebraic grid here is our own). The reference DNS/LES values (x_reat/H 4.51-4.69) are measured targets for a closure, not code checks: SA is expected to miss them. |
| NACA 4412 near maximum lift (TMR) | capability in progress, NOT finished (see the section "C-grid airfoil (NACA 4412)" below) | C-grid, wake cut, far field, TMR grid reader, forces and x_sep are in; SA runs on 113x33 only; 225x65 diverges at the trailing edge; 449x129 not attempted; no two-grid agreement yet |
| Circular cylinder (Re_D 3900) | not started | O-grid (periodic in the angular index: supported) with far field; the mean wake comes from vortex shedding, so a steady RANS solve is a different quantity: needs time accuracy (dual time stepping on top of the present pseudo-time iteration: add a physical d/dt term and iterate each step to convergence). Out of scope here. |
| Speed | partial | `lu_reuse` (frozen LU + GMRES) gives 1.5x. The direct LU dominates: 0.4 s (205x55) and about 3 s (409x109) per factorisation on one core; 817x217 (176k cells) would need about 20-30 s per factorisation and is out of reach for routine verification. Next step: a block preconditioner (SIMPLE-type Schur complement with algebraic multigrid on the pressure block) or a Newton-Krylov solve including SA. |
| Project closures | not started | Algebraic nu_t rules (closures.py, sigma.py) plug into `nut()` with `wall_dist` and `grads`; transported closures (klwidth.py) into `step()` with `scalar_step`, as for rans2d. Rules that need wall-normal lines can use the grid's j-lines on these body-fitted grids (j = 0 is the wall). |


## Data and scripts

- `src/turbmom/rans2d_curv.py`; `tests/test_rans2d_curv.py` (linear-field gradient exactness, sheared Poiseuille
  order, Kovasznay order on a distorted grid, channel identity with rans2d, mass conservation and slip-wall flux on
  a curved channel, reused-LU solve = direct solve).
- `validation/turbmom_rans2d_curv_order.py` / `.log`, `validation/turbmom_rans2d_curv_channel.py` / `.log`,
  `validation/turbmom_rans2d_curv_hump.py` / `.log` (helper `turbmom_rans2d_curv_hump_common.py`),
  `validation/turbmom_rans2d_curv_hill.py` / `.log` (helper `turbmom_rans2d_curv_hill_common.py`).
- `data/tmr_hump/`: TMR 409x109 grid (coarser levels are its subsets), neutral map file, CFL3D SA C_f and C_p,
  CFL3D input file; README with citation.
- verify_logs replay: `python tools/verify_logs.py --jobs 3` on order, channel and hump: all OK (2026-12-11). hill: OK (replayed separately, about 12 min). Full pytest: 206 passed, 1 skipped (295 s).

## References used (with DOI and open copy)

| Used for | Citation | DOI | Open copy |
|---|---|---|---|
| Hump case, grids, CFL3D SA results | Rumsey, C. L., et al., NASA Langley Turbulence Modeling Resource, case 2DWMH (no plenum), taken 2026-12-11 from the TMBWG mirror | none (website) | https://tmbwg.github.io/turbmodels/nasahump_val_sa.html ; grids https://www.nasa.gov/wp-content/uploads/2026/02/nasahump-grids.zip |
| Experiment behind the hump case (cited, not scored) | Greenblatt, D., Paschal, K. B., Yao, C.-S., Harris, J., Schaeffler, N. W. & Washburn, A. E., "Experimental investigation of separation control Part 1: baseline and steady suction", AIAA J. 44(12), 2820-2830, 2006 | 10.2514/1.13817 | conference version AIAA 2004-2220, NTRS 20040084074 |
| SA model (via rans2d / sa.py) | Spalart, P. R. & Allmaras, S. R., AIAA Paper 92-0439, 1992 | 10.2514/6.1992-439 | equations: https://tmbwg.github.io/turbmodels/spalart.html |
| Exact solution for the order test | Kovasznay, L. I. G., "Laminar flow behind a two-dimensional grid", Proc. Cambridge Philos. Soc. 44, 58-62, 1948 | not checked | none found (standard closed form) |
| Momentum interpolation | Rhie, C. M. & Chow, W. L., "Numerical study of the turbulent flow past an airfoil with trailing edge separation", AIAA J. 21(11), 1525-1532, 1983 | not checked | none found |
| Periodic hill geometry and definition | ERCOFTAC knowledge base wiki, UFR 3-30 "Test Case" page (polynomial contour, Re definition), read 2026-12-11; Mellen, Fröhlich & Rodi (2000) and Almeida et al. (1993) as cited there | none (website) | https://kbwiki.ercoftac.org/w/index.php?title=UFR_3-30_Test_Case |
| Periodic hill resolved-simulation values (orientation only) | Breuer, Peller, Rapp & Manhart, Comput. Fluids 38(2), 433-457, 2009; Krank, Kronbichler & Wall DNS (data/periodic_hill_breuer2009) | see data/periodic_hill_breuer2009 | arXiv:1705.08813 |

## C-grid airfoil (NACA 4412, TMR 2DN44): capability in progress, NOT finished (2026-12-11)

Branch `research/turbmom-infra-curv-cgrid`. No project law was run. The single-level result below is NOT
grid-converged and NOT a verification.

### What is in (all behind options; defaults unchanged, tests/test_rans2d_curv.py passes unchanged)

| Piece | Where | Option |
|---|---|---|
| Wake cut (one-to-one, reversed i on side S: face k = face nx-1-k) | rans2d_curv: ghost centre = partner centre, ghost value = partner value (uvp and scalar maps), far-upwind index across the cut for the convection stencil, Rhie-Chow on cut faces, the two copies of a cut face share one face gradient (exactly conservative) | `CSide` kind `CUT` on side S |
| Per-face outflow pressure; boundary values changed after construction; hook per outer iteration | rans2d_curv | `CSide.pout`, `Solver.set_boundary_values`, `bc_hook` |
| Far field: inflow faces fixed velocity, outflow faces fixed static pressure (classified once by U_inf . n); optional point vortex at the quarter chord with Gamma = C_L/2 following the lift (relaxed 0.2) and Bernoulli outflow pressure | rans2d_airfoil.FarField | `vortex=True/False` |
| C-grid split, airfoil set-up, C_p, C_f (signed LE to TE), C_L, C_D (pressure, viscous), x_sep | rans2d_airfoil.cgrid_split, Airfoil | - |
| TMR grids | data/tmr_naca4412 (449x129 committed; 225x65, 113x33 are every 2nd / 4th point, checked); read with the existing `read_plot3d_2d` | - |
| Implicit corrections (same discrete equations, only the iteration changes): Rhie-Chow gradient term; face pressure and face velocity skew corrections; non-orthogonal diffusion and the nu_t transpose stress (momentum and scalars) | rans2d_curv.assemble, scalar_step | `rc_implicit`, `implicit_skew` |
| kappa-scheme convection (unlimited; kappa = 1/3 as CFL3D on this case), as deferred correction or in the matrix | rans2d_curv | `dc_kappa`, `dc_implicit` |
| Wall / inflow ghost pressure by linear extrapolation along the grid line (fixed ghost-map row, no lagged gradient) | rans2d_curv._pline | `p_extrap="line"` |
| GMRES on the full matrix preconditioned by the LU of the compact matrix (inexact); per-cell pseudo-time CFL array; faces without deferred correction | rans2d_curv | `prec_compact`, `cfl` array, `dc_off` (experimental; not used by the committed script) |

Tests (tests/test_rans2d_curv_cgrid.py, 4 tests, 9 s): every implicit option reproduces the lagged default's
solution on the distorted-grid Kovasznay problem to 1e-12 and the implicit kappa scheme equals the deferred one;
cut detection on the TMR grid, closed airfoil surface, opposite fluxes on the two copies of each cut face;
free-stream preservation on the 113x33 C-grid across the cut with the far field and all options on (to 1e-8 from
a perturbed start); point-vortex velocity.

### Instabilities found (why the implicit options exist)

On the TMR C-grid the lagged terms that converge on the hump and hill grids make plain Picard diverge:
1. Rhie-Chow gradient term (lagged cell gradient): blow-up near the leading edge in the start-up at Re 1.5e6
   (laminar at Re 1e3 converges). Implicit: cured.
2. Deferred correction across j-faces in the far wake (x > 5 c), where the free stream crosses cells of aspect
   ratio up to 3000 at 14 deg: divergence for van Leer and for unlimited kappa = 1/3, at any pseudo-time CFL >= 2.
   Implicit kappa scheme: cured. (On a separate block with the same far-wake geometry but no cut, the lagged
   pressure skew correction alone also diverges; the issue is the skewed, stretched cells, not the cut.)
3. Trailing edge: the lagged non-orthogonal diffusion with the large wall-normal gradients on the skewed last
   cells of the upper surface (vertex dual cells there are thin slivers) gives velocity changes of order 1-50 per
   iteration at the TE cells. Implicit: cured on 113x33.
4. With the corrections in the matrix but only a compact-stencil preconditioner (inexact GMRES), the far field
   below the cut oscillates; with the LU of the full matrix (reused 20 iterations) the 113x33 solve converges
   (without vortex to dvel 2e-5 in 200 phase-2 iterations; with the vortex feedback the change stalls at about 1e-2
   while C_L, C_D and x_sep are steady to 1e-4 over the last 100 iterations).
5. Still open: on 225x65 the first-order phase diverges at the trailing edge (last upper-surface cell, i = 175)
   after about 110 iterations, with the SA change at 1.0; starting second order directly (CFL ramp to 50) or with
   CFL 10 also ends in a singular factor. The SA scalar's non-orthogonal diffusion was made implicit afterwards
   (the 225x65 rerun after that change diverged the same way). Cause not identified.

Cost: the full-stencil matrix has about 3x the nonzeros of the compact one; SuperLU on it takes 0.8 s (113x33),
7.8 s (225x65, 36M nonzeros in the factors) and 54 s (449x129, 208M, about 2.5 GB). A geometric nested-dissection
ordering with SuperLU's own ordering off was far slower (stopped after 12 min on 225x65) and was removed. Note: the
Krylov path here is rans2d_curv's own (SuperLU + scipy GMRES); it does not use rans2d_fast.

### Single-level capability run (113x33, NOT grid-converged, NOT a verification)

`tools/unfinished/rans2d_curv_naca4412_unfinished.py` (no committed log since 2026-12-12: the run stops at its iteration cap unconverged, final velocity change about 1e-2, and its forces differ between machines by 1-2% in C_L and 4% in C_D; the numbers below are from one machine and are not a result) (about 6 min): SA-noft2, first-order phase 150 iterations, second order 500.

| Quantity | 113x33, vortex far field | 113x33, no vortex | CFL3D 897x257 | Status |
|---|---|---|---|---|
| C_L | 1.4582 | 1.4565 | 1.7210 (FUN3D 1.7170) | one grid only; -15%, not grid-converged |
| C_D | 0.02770 | 0.02924 | 0.02861 | one grid only |
| C_Dp / C_Dv | 0.01376 / 0.01394 | 0.01528 / 0.01396 | 0.02156 / 0.00704 | C_Dv twice the reference: suspect (below) |
| x_sep/c | 0.5653 | 0.5665 | 0.7892 | one grid only; far upstream of the reference |

Far-field sensitivity on 113x33 (no vortex vs vortex): C_L -0.11%, x_sep +0.21%, C_D +5.5%.
Suspect, not explained: upstream of x/c = 0.5 the upper-surface C_f is 2.5-3 times CFL3D's (0.033 vs 0.011 at
x/c = 0.1) and C_Dv is twice CFL3D's; C_p on the upper surface is 0.3 less negative than CFL3D's. The 113x33 grid
has 65 points on the airfoil and a first cell at y = 3.3e-5 (y+ of order 5 under the suction peak), so a large grid
error is expected, but a factor 3 in C_f should be checked on 225x65 (or on the flat plate with a comparably coarse
wall spacing) before any number from this capability is used.

### What remains (to be reassigned)

1. Make 225x65 converge (open item 5 above): find what diverges at the trailing edge in phase 1 (candidates: the
   SA source / wall distance at the sharp TE cells, the cut-wall corner ghosts, the first-order start itself).
2. Run 225x65 and 449x129 and check the 2% agreement for C_L, C_D, x_sep/c, C_p and C_f stations; compare with the
   TMR CFL3D/FUN3D numbers (897x257). 449x129 with the full-matrix LU costs about 54 s per factorisation and about
   2.5 GB: a cheaper preconditioner (or fewer refactorisations) is needed to keep a replay under about 60 min.
3. Check the C_f level (factor 3 on 113x33, above).
4. The measured target is recorded (data/naca4412_coles_wadcock1979/README.md, section "Spread of the x_sep/c
   target": band 0.77-0.88, measurement 0.80-0.85, tunnel / incidence about +-0.03 c kept separate).

Sources (open URLs): TMR 2DN44 pages https://tmbwg.github.io/turbmodels/naca4412sep_val.html and
naca4412sep_val_sa.html, grids https://www.nasa.gov/wp-content/uploads/2026/02/naca4412sep-grids.zip; Wadcock
NASA CR-152263 https://ntrs.nasa.gov/api/citations/19790012839/downloads/19790012839.pdf; Wadcock NASA CR-177450
https://ntrs.nasa.gov/api/citations/19880003089/downloads/19880003089.pdf; Jespersen, Pulliam & Childs NAS-2016-01
(named, not read) https://tmbwg.github.io/turbmodels/Papers/NAS_Technical_Report_NAS-2016-01.pdf.
