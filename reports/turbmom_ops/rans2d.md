# 2-D steady incompressible RANS solver (infrastructure): `src/turbmom/rans2d.py`

Status: infrastructure for the "Separated flows" family of the progress bar. No new physics, no tuning, no claim
about any rule. Branch `research/turbmom-infra-rans2d`. All numbers below are PROVISIONAL until verification.md
records PASS.

## Summary

- Steps 1 and 2 of the brief are verified; step 3 is done for the flat plate (3 TMR grids) and partly for the
  backward step (2 coarse TMR levels).
- Laminar: Poiseuille is second order. Gartling's Re 800 step: x_r = 12.16 h against 12.20 h (-0.3%).
  Note the brief's "~6.0 h" is 6.1 H (channel heights) = 12.2 h (step heights).
- Channel at Re_tau 550: SA matches sa.py to +0.11% in C_f. k-omega 2006 matches komega.py on identical
  wall-normal points to within 0.3%, but sits -0.8% from komega.py's default grid. That gap is the grid
  sensitivity of Wilcox's first-point omega condition, which the 1-D code shares; it is not a 2-D error.
- TMR flat plate with SA on the TMR grids: C_f(0.97) = 0.002723 (-0.2% vs FUN3D incompressible),
  C_D = 0.002855 (-0.2% vs CFL3D compressible), grid change 0.15% / 0.7%.
- TMR backward step with SA: x_r/H = 6.19 on TMR level 3 (+2.1% vs CFL3D's 6.07, 1.8% from level 4) and
  6.11 on TMR level 2 (+0.7%, -1.3% from level 3), run with the optional fast linear solver (next section).
- Fast path (2026-12-11, `src/turbmom/rans2d_fast.py`, opt-in): level 3 in about 1.5 min instead of 13 min,
  level 2 in about 20 min instead of an estimated 2-3.5 h; converged values agree with the default solver to
  1e-5 relative or better. Level 1 is still out of reach (see "Fast linear solver").
- Curved-wall separated flows (hump, hill, airfoil, cylinder) need a body-fitted extension (see the last section).

## Design

| Item | Choice |
|---|---|
| Equations | steady 2-D incompressible RANS, Boussinesq eddy viscosity, full stress (nu + nu_t)(du_i/dx_j + du_j/dx_i); the -2/3 k delta_ij part is absorbed in the (modified) pressure |
| Grid | tensor-product Cartesian grid with arbitrary stretching; rectangular domain plus blocks of `solid` cells (no-slip on every fluid-solid face) |
| Variables | staggered (MAC): u on x-faces, v on y-faces, p and turbulence scalars at cell centres; no checkerboarding, no Rhie-Chow |
| Coupling | u, v, p assembled into one sparse system per outer iteration (Picard: mass fluxes and nu_t lagged), solved by SuperLU (`scipy.sparse.linalg.spsolve`); optional local pseudo-time term (`cfl`) |
| Turbulence | segregated, one implicit pseudo-time step per outer iteration (first-order upwind convection, central diffusion, production explicit, destruction implicit/linearised); nu_t passed to momentum under-relaxed (`nut_relax`) |
| Acceleration | optional Anderson mixing on the whole state (u, v, p, scalars); guarded against breakdown |
| Convection (momentum) | first-order upwind implicit + deferred correction to a limited second-order face value (van Leer limiter on the gradient ratio, written for non-uniform spacing); first order at the first face next to a boundary (stencil leaves the one-cell ghost layer) |
| Boundaries | one ghost ring of mirror cells; per-face kinds WALL (optional tangential speed), INLET (Dirichlet u, v, scalars), OUTLET (fixed p at the ghost centre, zero-gradient velocity/scalars), SYM; periodic in x with a body force |
| Wall treatment | wall-resolved (y+ ~ 1 or below), no wall functions; wall distance = exact distance to all WALL faces and fluid-solid faces |
| Closures | interface: `names`, `init(sol)`, `nut(sol, st, grads)`, `step(sol, st, grads)`; helpers `Solver.scalar_step` (implicit transport operator with the right ghost/wall relation for each scalar) and `Solver.wall_dist` |
| Provided closures | `Laminar`; `SA` = standard Spalart-Allmaras without trip, the TMR "SA-noft2" (constants from sa.py; TMR note 1(c) for negative S~, option `clip="sa1d"` for sa.py's 0.3 Omega clip); `KOmega2006` = Wilcox 2006 with komega.W06 constants, cross diffusion, stress limiter C_lim = 7/8 (option `limiter=False`), f_beta = 1 in 2-D, omega = 6 nu/(beta d^2) held in wall-adjacent cells (Wilcox's smooth-wall value, as komega.py) |
| Project closures | not implemented. closures.py / sigma.py (algebraic nu_t from wall distance and shear) fit `nut()` directly; the k-L closure of klwidth.py fits `step()` via `scalar_step` (k and L transported, sources from `grads`) |
| Newton option | `newton=True` adds the exact Jacobian of the first-order convection (checked against finite differences to 2.5e-7). With the lagged second-order correction it diverges, so it is off by default |

No existing module or default was changed.

## Verification table

Every row: two (or three) grids; "change" is the change between the two finest grids.

| # | Case | Quantity | Reference | Ours, coarse | Ours, fine | Error (fine) | Grid change | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1a | Periodic Poiseuille, stretched grid | max error of u / u_max | exact | 9.6e-3 (ny 20) | 2.5e-3 (ny 40) | observed order 1.96 | - | PASS |
| 1b | Inlet/outlet Poiseuille, uniform grid | u error; dp/dx error | exact | 6.9e-3; -1.7% (ny 10) | 2.1e-3; -0.44% (ny 20) | second order | - | PASS |
| 1c | Laminar step, Re 800 (Gartling) | lower reattachment x_r/h | 12.20 (Gartling); 11.48-12.20 (7 solvers) | 12.12 (300x80) | 12.16 (450x120) | -0.3% | +0.38% | PASS |
| 1c | same | upper bubble length / h | 11.26 (Gartling) | 11.30 (300x80) | 11.27 (450x120) | +0.1% | -0.2% | PASS |
| 2a | Channel Re_tau 550, SA | C_f vs sa.py (default grid) | 0.005893 | 0.005915 (96 cells) | 0.005899 (192 cells) | +0.11% | -0.27% | PASS (< 0.5%) |
| 2b | Channel Re_tau 550, k-omega 2006 | C_f vs komega.py on the same wall-normal points | 0.005822 / 0.005879 / 0.005894 | 0.005835 (192, y1+ 0.25) | 0.005902 (240, y1+ 0.1) | +0.13% | - | PASS (< 0.5%) |
| 2b | same | C_f vs komega.py default grid | 0.005951 | 0.005897 (160, y1+ 0.1) | 0.005902 (240, y1+ 0.1) | -0.82% | +0.08% | FAIL at 0.5%: closure wall-condition sensitivity, see below |
| 3a | TMR flat plate, SA | C_f at x = 0.97 | 0.0027291 (FUN3D incompressible, 545x385); on the same grids 0.0027266 (137x97), 0.0027285 (273x193) | 0.002719 (137x97) | 0.002723 (273x193) | -0.21% vs finest FUN3D; -0.20% vs FUN3D on 273x193 | +0.15% (69x49 -> 137x97: +0.08%) | PASS |
| 3a | same | C_D (reference length 2) | 0.002860 (CFL3D, M 0.2, 545x385) | 0.002835 (137x97) | 0.002855 (273x193) | -0.18% | +0.7% (69x49 -> 137x97: +1.0%) | PASS (compressible reference; no incompressible C_D published) |
| 3b | TMR backward step, SA | reattachment x_r/H | 6.066 (CFL3D C_f file, second-finest grid; TMR page: "near 6.1") | 6.304 (TMR level 4) | 6.193 (TMR level 3) | +2.1% | -1.8% | PASS at 2% between grids; 2.1% above CFL3D |
| 3b | same | upstream C_f(x/H = -4) / U_c^2 | 0.002978 (CFL3D) | 0.003089 | 0.002991 | +0.4% | -3.2% | grid change > 2% |
| 3b | same, TMR level 2 (fast path) | x_r/H; C_f(-4)/U_c^2 | 6.066; 0.002978 | 6.193; 0.002991 (level 3) | 6.111; 0.002975 (level 2) | +0.7%; -0.1% | -1.3%; -0.5% | PASS at 2% between grids; x_r not yet asymptotic (order 0.44) |

Level 2 (424x224 cells after trimming, one level below TMR's reference grid) was out of reach with the
default solver (5.1 s per outer iteration). It now runs with the fast path; see "Fast linear solver" below
for the three-grid table.

Reading the k-omega row: Wilcox's smooth-wall condition omega = 6 nu/(beta y1^2) at the first point makes the
discrete solution depend on the first point's height in both codes. komega.py moves -4.7% / -2.2% / -1.2% when it
is run on the 2-D grid's wall-normal points (y1+ = 0.25 / 0.125 / 0.05 at the first point) instead of its default
grid (first point y+ 0.05, 400 geometric points). On identical points the 2-D and 1-D codes agree to +0.13% to
+0.30% (192 and 240 cells), i.e. the 2-D discretisation of the closure matches; the residual -0.8% against the
default 1-D grid is the closure's own wall-resolution sensitivity, which needs a finer first cell than the 2-D
runs could converge (320 cells diverged).

Reading the step rows: x_r is a solver-vs-solver comparison (TMR's own references are compressible codes at
M = 0.128 on finer grids; the TMR page itself says the SA reference is "representative, not truth"). The inflow
is a uniform velocity at x/H = -110 where TMR's walls start (TMR: farfield inflow at -130 with symmetry up to
-110 and a back pressure set to the upstream Mach number); the confined core therefore accelerates to
U_c = 1.056 at x/H = -4, and C_f is compared after referring it to that velocity (by the inflow velocity it is
12% high).

## Runtimes (one core, OMP_NUM_THREADS=1)

| Script | Cases | Wall time |
|---|---|---|
| turbmom_rans2d_laminar.py | Poiseuille (5 solves), Gartling step at 150x40, 300x80, 450x120 | 21 s + 147 s + about 6 min |
| turbmom_rans2d_channel.py | SA 2 grids, k-omega 4 grids, 1-D references | about 3 min (each 2-D channel 10-50 s, 1500-3000 iterations) |
| turbmom_rans2d_flatplate.py | TMR 69x49 (274 it), 137x97 (444 it) | 16 s + 213 s |
| turbmom_rans2d_flatplate_273.py | TMR 273x193 (787 it, about 5.4 s per iteration) | 71 min (too long for routine verification; run alone) |
| turbmom_rans2d_backstep.py | TMR levels 4 (442 it), 3 (1199 it) | 40 s + 797 s |
| turbmom_rans2d_fast.py | step levels 4 (both solvers, CFL 50 and 200) and 3 (fast, CFL 50 and 200) | about 7 min |
| turbmom_rans2d_fast_l3ref.py | step level 3, default solver, more digits | 13 min |
| turbmom_rans2d_backstep_l2.py | step levels 4, 3, 2, fast path, CFL 200 | about 25 min (run alone) |
| tests/test_rans2d_fast.py | 4 tests | 2 s |
| tests/test_rans2d.py | 4 tests | 22 s |

## Limitations

- **Geometry**: Cartesian tensor-product grids with solid blocks only. Curved walls cannot be represented at
  y+ ~ 1 (a staircase is not acceptable). The backward step is exact; the NASA hump, periodic hill, airfoil and
  cylinder are not.
- **Cost**: each outer iteration factorises the coupled (u, v, p) system with SuperLU. On one core: 24k cells
  (TMR step level 3) about 0.7 s per iteration and 1200 iterations; 52k cells (flat plate 273x193) several s per
  iteration with the default solver. The fast path (below) brings step level 2 (95k cells) to about 20 min;
  step level 1 (380k cells) needs more than 12 s per outer iteration even with it, i.e. hours.
- **Convergence**: the segregated turbulence update makes the outer iteration linear and sometimes oscillatory.
  Robust recipe used for the separated case: SA `cfl=3`, `nut_relax=0.3`, momentum pseudo-time `cfl=50`,
  Anderson depth 8 (plain Picard limit-cycles at 4e-3 on step level 3). Newton is implemented for the first-order
  convection but diverges with the lagged second-order correction.
- **Accuracy**: momentum convection is first order at faces next to a boundary; turbulence convection is
  first order everywhere (as in the TMR CFL3D/FUN3D reference runs). In blocked cells, nu_t is taken as 0 in
  corner averages next to a solid wall (exact at the wall, approximate at the first cell).
- **Wilcox omega wall condition**: omega = 6 nu/(beta d^2) held in the wall cell makes k-omega results depend
  on the first-cell height (the 1-D komega.py has the same sensitivity: it moves 1.2% in C_f between its own
  default points and the 2-D cell centres). For k-omega, compare at first-cell centre y+ <= 0.05, or use a
  smooth-wall condition that is less sensitive (e.g. Menter's omega_wall = 10 * 6 nu/(beta1 d1^2)) — not
  implemented.
- **Incompressible only**: the TMR references are compressible codes at M = 0.2 (flat plate) and M = 0.128 (step).
  On the flat plate the incompressible FUN3D C_f(0.97) is 0.85% above the compressible one; there is no
  incompressible drag reference, so C_D is compared with the compressible value.
- **Steady only**: no time accuracy (URANS). Bluff bodies with shedding (cylinder) need it.
- **Boundary conditions**: velocity inlet + fixed-pressure outlet; no characteristic or total-pressure inflow.
  Inflow profiles can be prescribed per face (Side.un, Side.ut, Side.scal).

## Fast linear solver (`rans2d_fast`, optional, 2026-12-11)

Infrastructure only; no physics changed. Branch `research/turbmom-infra-rans2d-speed`.

**Hook.** `Solver.linsolve` (default `None`) is the only change to `rans2d.py`: when set, the coupled u-v-p
solve in `iterate` and the scalar solve in `scalar_step` call `linsolve(A, rhs, x0, tag)` instead of
`spsolve` (x0 = the current state, tag = "flow" or the scalar's node map). With `None` the code path is the
same calls as before, so every existing log replays unchanged (checked with verify_logs, below).

**Method (`rans2d_fast.install(solver, eta=1e-3)`).** Per system kind (flow, each scalar):
1. a geometric nested-dissection ordering of the unknowns, computed once from the MAC positions (separator =
   unknowns within half a cell of the cut, which decouples the halves for this stencil; tested);
2. SuperLU on the permuted matrix with its own ordering off and pivot threshold 0.01;
3. the factors are reused across outer iterations as the right preconditioner of a small restarted GMRES on the
   current matrix, started from the current state; refactorise when GMRES needs more than 12 iterations or does
   not converge in 40;
4. the solve stops when the residual has dropped by `eta` from its value at the current state. That initial
   residual is the residual of the discrete steady equations (the pseudo-time term vanishes at the current
   state), so a converged outer iteration satisfies the same discrete equations as the default path; only the
   path to the fixed point changes. `eta=0` gives a fresh factorisation and a direct solve every call.

**Second change: momentum pseudo-time CFL 200 instead of 50.** It is an iteration-path parameter (the
pseudo-time term vanishes at convergence) and cuts the outer iterations 1.7x (level 4) to 3x (level 3), with
either solver. The published backstep script keeps CFL 50; the new scripts use 200.

**What was measured and rejected.**
- Reusing a stale default (COLAMD) LU as a GMRES preconditioner: 30-140 GMRES iterations per solve early
  in the run (the matrix changes a lot between Picard/Anderson iterates), 6-11 near convergence. Useful only
  with a cheaper factorisation and an inexact stop.
- Better orderings than geometric nested dissection: leaf size, choosing the cut by smallest separator, and
  SuperLU's MMD orderings change fill by less than 5% (42-44M nonzeros at level 2) or are far slower to compute.
- Threads: SuperLU's triangular solve gives no speed-up with 4 threads in one process; OpenBLAS threads do not
  help the factorisation. The method is single-core; four cores run four cases.
- `eta` 0.1 and 0.3: Anderson stalls at dvel 1e-5 (the inexact map is too noisy). 1e-2 and 1e-3 both converge;
  1e-3 needs fewer outer iterations on level 2 (1155 vs 1480) and is the default.
- scipy's `gmres`: 40 ms overhead per iteration at level 3 and frequent false non-convergence on the scalar
  systems; replaced by a 40-line right-preconditioned FGMRES (`rans2d_fast.fgmres`).
- Not tried: a pressure-Schur (SIMPLE-type) or AMG preconditioner (pyamg is not in requirements-turbmom.txt and
  was not added), and Newton-Krylov (the existing exact-Jacobian Newton diverges with the lagged second-order
  correction; the outer iteration count is set by the segregated SA update, not by the linear solver).

**Timings** (one core per case; measured while 3-4 cases ran at once on 4 cores, so single-case times are
somewhat lower; seconds unless noted):

| TMR level (cells) | default, CFL 50 (published) | default, CFL 200 | fast, CFL 50 | fast, CFL 200 |
|---|---|---|---|---|
| 4 (106x56) | 442 it, 42 | 253 it, 24 | 422 it, 16 | 293 it, 13 |
| 3 (212x112) | 1199 it, 820 | not run | 1021 it, 249 | 343 it, 93 |
| 2 (424x224) | 5.1 s/it; not run (est. 2-3.5 h) | not run (est. 1200-1500 it x 5.1 s = 1.7-2 h) | eta 1e-2: limit cycle, dvel 2-4e-2 after 1800 it (stopped) | 1155 it, 1185-1242 (three runs, identical values; eta 1e-2: 1480 it, 1438) |
| 1 (848x448) | - | - | - | not reached (> 12 s/it, 5.9 GB) |

Per outer iteration on level 2: default 5.1 s (2.4 s per coupled SuperLU solve); fast about 1.0 s
(nested-dissection factorisation 2.0 s, done about every 20-40 iterations; triangular solve 0.065 s, about 6
per flow solve; assembly and the scalar step about 0.3 s, unchanged Python in rans2d.py).

**Agreement** (`validation/turbmom_rans2d_fast.log`; level-3 default values from
`validation/turbmom_rans2d_fast_l3ref.log`):

| level | run | it | x_r/H | C_f(-4) | min C_f | largest relative difference from default |
|---|---|---|---|---|---|---|
| 4 | default CFL 50 | 442 | 6.30433 | 0.0034634 | -0.0017943 | - |
| 4 | fast CFL 200 | 293 | 6.30433 | 0.0034634 | -0.0017943 | 4e-9 |
| 3 | default CFL 50 | 1199 | 6.19290 | 0.0033359 | -0.0018337 | - |
| 3 | fast CFL 200 | 343 | 6.19290 | 0.0033359 | -0.0018337 | 1.0e-5 (min C_f), 1.2e-7 (x_r) |

All four solver/CFL combinations on level 4 and both fast runs on level 3 agree to 4 significant digits (the
outer tolerance is 1e-8 on the relative change per iteration, so differences of order 1e-5 are expected).

**Verification on this branch** (session-side; the parent's verification.md entry is still due): verify_logs OK
for turbmom_rans2d_laminar, _channel, _flatplate, _backstep (default path, edited script: run() gained optional
arguments), _fast, _fast_l3ref and _backstep_l2; pytest 204 passed, 1 skipped. Not replayed: _flatplate_273
(71 min; default path, same calls as before).

**Robustness at CFL 200: divergence guard (2026-12-11, branch `infra/fast-solver-robustness`).** On the CI runner
`turbmom_rans2d_fast.py` and `turbmom_rans2d_backstep_l2.py` stopped with `RuntimeError: Factor is exactly singular`
from `LaggedLU._factor`. Reproduced here by perturbing every linear right-hand side by a relative 1e-13..1e-10
(seeded) on level 4: at CFL 200 the fast path failed in 2 of 20 runs (one "exactly singular", one run that met the
stop test at x_r/H = 21.85 with max nu~ = 1.5e76, i.e. a diverged state accepted as converged), at CFL 50 in 0 of
20; the default path at CFL 200 diverged in 1 of 10 (NaN to the 4000-iteration cap, no error raised). The
unperturbed runs need 250-460 iterations and the perturbed ones that converge give the same x_r/H to 1e-8: the
iteration path, not the answer, depends on rounding.
Cause: the explicit cb2/sigma |grad nu~|^2 source of the SA step (`SA.step` in rans2d.py) is quadratic in the
gradient and is not bounded by the pseudo-time step (dt = cfl/rate, rate without this term). Once a cell holds a
nu~ far below its neighbours (after the clip at 0 or an Anderson extrapolation), dt*C grows from 1e-2 to 1e5 in 40
iterations, at the same cells (i = 99, j = 17-29 on level 4) in every diverging run; velocity follows, and the
scalar matrix finally holds 1026 non-finite entries, which SuperLU reports as "exactly singular".
Safeguard (behind options; with `guard=None`, the default, the solver is unchanged): `Solver.solve(guard={...})`
compares the 2-norm of the full-state fixed-point residual with its running minimum; above 100x that minimum (or
non-finite) it resets to the best iterate and clears the Anderson history, and raises FloatingPointError after 5
resets instead of returning. `rans2d_fast.install` switches it on; `LaggedLU` raises FloatingPointError on a
non-finite system and solves a finite one that the nested-dissection LU cannot pivot with the default direct solve.
In the unperturbed runs the ratio stays below 1.8 (9.7 in the slowest perturbed run that converged); in the
diverging runs it passes 100 at iterations 131-155 and then grows without bound. With the guard the three diverging
cases converge after one reset to x_r/H = 6.30433. A run in which the guard never fires is bit-identical.

**Three grids** (`validation/turbmom_rans2d_backstep_l2.log`; levels 4, 3, 2, fast path, CFL 200):

| level | cells | it | x_r/H | vs CFL3D 6.066 | C_f(-4)/U_c^2 | vs CFL3D 0.002978 | min C_f |
|---|---|---|---|---|---|---|---|
| 4 | 106x56 | 293 | 6.3043 | +3.9% | 0.003089 | +3.7% | -0.0017943 |
| 3 | 212x112 | 343 | 6.1929 | +2.1% | 0.002991 | +0.4% | -0.0018337 |
| 2 | 424x224 | 1155 | 6.1107 | +0.7% | 0.002975 | -0.1% | -0.0018523 |

Changes between levels 3 and 2: x_r -1.33%, C_f(-4)/U_c^2 -0.52%, min C_f +1.0%. Every step number now passes
the project's two-resolution rule (< 2%); the upstream C_f, which failed it between levels 4 and 3 (3.2%), passes
between 3 and 2. The x_r sequence is not in the asymptotic range: the observed order is 0.44 (changes -0.111,
-0.082), so the Richardson value 5.880 (-3.1% from CFL3D) and the fine-grid GCI of 4.7% are not reliable error
bars. Read the level-2 value as "within 0.7% of CFL3D's second-finest-grid value, still moving about 1% per
level". min C_f converges at observed order 1.09 (extrapolated -0.001869, GCI 1.1%). A level-1 run would settle
the order but needs more than 12 s per outer iteration (5.9 GB) with the fast path: hours, not attempted to the
end. Note that the Cartesian set-up keeps the x = 0 wall-normal distribution everywhere and starts the inflow
at x = -110 (see "Reading the step rows"), so it is not TMR's grid sequence point for point.

## What the separated-flow benchmark cases need

| Case | What is missing | Effort (rough) |
|---|---|---|
| Backward-facing step (Driver & Seegmiller) | nothing: runs now (Cartesian + solid block); needs the finest grids for a 2% x_r and an iterative linear solver to make them affordable | small |
| Periodic hill (Re_h 10595) | body-fitted grid (curvilinear finite volume: metric terms, contravariant fluxes, or a non-orthogonal collocated scheme with Rhie-Chow); periodic x with a body force already exists | large (new discretisation) |
| NASA wall-mounted hump | body-fitted grid as above; TMR provides grids and SA/SST reference solutions (solver-vs-solver check possible) | large |
| Airfoil near stall (e.g. NACA 4412, TMR) | body-fitted C-grid, far-field boundary conditions, lift/drag integration; high cost at y+ ~ 1 | large |
| Circular cylinder | body-fitted O-grid and time accuracy (URANS) for shedding; steady RANS is not meaningful at most Re | large |
| Project closures | wrap as closure objects: algebraic nu_t (closures.py, sigma.py) via `nut()` with `wall_dist` and `grads`; non-local rules that need wall-normal lines need a line-search on the grid; the k-L closure (klwidth.py) via `step()` with `scalar_step` | small to medium each |
| Speed | replace the direct LU by preconditioned GMRES (ILU or algebraic multigrid on the pressure Schur complement), or a full Newton including the turbulence equations | medium |

## Data and scripts

- `validation/turbmom_rans2d_laminar.py` / `.log`, `validation/turbmom_rans2d_channel.py` / `.log`,
  `validation/turbmom_rans2d_flatplate.py` / `.log` (69x49, 137x97), `validation/turbmom_rans2d_flatplate_273.py` /
  `.log` (273x193, 71 min), `validation/turbmom_rans2d_backstep.py` / `.log` (TMR levels 4, 3).
- `tools/verify_logs.py` replay on 2026-12-11: OK for laminar, channel, flatplate and backstep (the 273x193 log
  was not replayed: 71 min).
- `tests/test_rans2d.py` (about 22 s): Poiseuille order and force balance, inlet/outlet mass balance, SA channel
  vs sa.py, TMR flat plate on the 69x49 grid vs FUN3D-incompressible on the same grid.
- `data/tmr_flatplate/`, `data/tmr_backstep/`, `data/gartling_bfs/`: references with READMEs and citations.
  turbmodels.larc.nasa.gov was unreachable on 2026-12-11 (503 and a certificate for a redirect host); the TMR
  pages and data came from the TMBWG mirror (tmbwg.github.io/turbmodels) and the TMR grid archives on
  nasa.gov. Gartling's values are quoted from Katsoudas et al. (2025), Table 2 (the 1990 paper itself was not
  obtained).

## References used (with DOI and open copy)

| Used for | Citation | DOI | Open copy |
|---|---|---|---|
| TMR cases, reference solutions, grids | Rumsey, C. L., et al., NASA Langley Turbulence Modeling Resource, https://turbmodels.larc.nasa.gov (pages: 2DZP flat plate verification and SA results; 2DBFS backward step and SA results; grids). Taken from the TMBWG mirror and the nasa.gov grid archives on 2026-12-11 | none (website) | https://tmbwg.github.io/turbmodels/ ; grids https://www.nasa.gov/wp-content/uploads/2026/02/flatplategrids-grids.zip , https://www.nasa.gov/wp-content/uploads/2026/02/backstep-grids.zip |
| SA model (constants via sa.py; TMR "SA-noft2", note 1(c)) | Spalart, P. R. & Allmaras, S. R., "A one-equation turbulence model for aerodynamic flows", AIAA Paper 92-0439, 1992; also La Recherche Aerospatiale 1994(1), 5-21 | 10.2514/6.1992-439 | no open copy found (equations on the TMR SA page: https://tmbwg.github.io/turbmodels/spalart.html) |
| k-omega 2006 (constants via komega.py; stress limiter, cross diffusion) | Wilcox, D. C., "Formulation of the k-omega turbulence model revisited", AIAA J. 46(11), 2823-2838, 2008; Wilcox, D. C., Turbulence Modeling for CFD, 3rd ed., DCW Industries, 2006 | 10.2514/1.36541 (paper); book has none | no open copy (equations on the TMR Wilcox page: https://tmbwg.github.io/turbmodels/wilcox.html) |
| Backward step experiment and case definition (cited for the TMR case; experimental data file committed, not used for scoring) | Driver, D. M. & Seegmiller, H. L., "Features of a reattaching turbulent shear layer in divergent channel flow", AIAA J. 23(2), 163-171, 1985 | 10.2514/3.8890 | no open copy |
| Laminar step benchmark | Gartling, D. K., "A test problem for outflow boundary conditions - flow over a backward-facing step", Int. J. Numer. Methods Fluids 11(7), 953-967, 1990 | 10.1002/fld.1650110704 | no open copy (values taken via Katsoudas et al., below) |
| Source of the quoted Gartling/Erturk/other Re 800 values | Katsoudas, Chrimatopoulos, Xenos & Tzirtzilakis, "A Finite Volume and Levenberg-Marquardt Optimization Framework for Benchmarking MHD Flows over Backward-Facing Steps", Mathematics 13, 2953, 2025 | journal DOI not checked | https://arxiv.org/pdf/2507.16509 |
| Spread of laminar step values (quoted in data/gartling_bfs) | Erturk, E., "Numerical solutions of 2-D steady incompressible flow over a backward-facing step, Part I: High Reynolds number solutions", Computers & Fluids 37, 633-655, 2008 | 10.1016/j.compfluid.2007.09.003 | not verified; repository record https://acikerisim.gtu.edu.tr/items/ec35353d-70f6-40ca-8ff3-5d493d464603/full |
| TMR step page cross-reference (inflow at x/H = -4 gives nearly identical results) | NASA/TM-2008-215537 (Rumsey, C. L., November 2008), as cited on the TMR step SA page | none | NTRS, report number NASA/TM-2008-215537 (URL not checked) |

Not used: Armaly et al. (1983) (named in the brief; the laminar check uses Gartling's 2-D benchmark, because Armaly's
experiment is three-dimensional at Re 800).
