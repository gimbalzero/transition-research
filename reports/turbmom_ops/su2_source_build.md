# SU2 8.5.0 built from source: build, bit-match check, user-model hook

Helper session, 2026-12-18, branch `claude/su2-source-build`. Engineering only: no physics, no turbulence model.
It follows the owner decision of 2026-12-18 that SU2 is the default solver for 2D and separated rows. SU2 is cited as
Economon2016 in the paper register. Status: **done** (paused once by the coordinator and then resumed). The numbers
are in `validation/turbmom_su2_source_check.log`.

## Outcome in one paragraph
SU2 v8.5.0 builds from its official source in about 4.5 minutes on 4 cores (`tools/su2_build_source.sh`).
**Bit-match:** the source tree built with the conda-forge recipe's compiler and options and `-march=haswell`
reproduces the packaged conda SU2 8.5.0 **bit for bit** on the TMR flat plate with S-A. That covers every double of the
restart file and every row of the residual history over 1000 iterations. The default source build
(`-march=native` here) is **not** bit-identical: its C_f differs by at most 8.6e-15 relative and its solution variables
by at most 8e-13 of their scale. The cause is the build: the target instruction set and the compiler with its flags.
Each one alone leaves roundoff differences; fixing both removes them. SU2's default `-Dcpu-arch=native` resolves on
the build machine. Conda-forge's machine had no AVX-512 and this container has it, so the vector width and the order of
floating-point operations change (SU2 builds with `-ffast-math`). **Stub:** `KIND_TURB_MODEL= USER_ALGEBRAIC` with
mu_t = 0 reproduces SU2's own laminar solver: C_f agrees to 2e-14 relative at every wall node and mu_t is exactly 0
everywhere. The patch leaves S-A bit-identical (defaults untouched).

## 1. Build (`tools/su2_build_source.sh DIR [vanilla|patched|conda-replica]`)
- Source: a shallow `git clone --branch v8.5.0` of https://github.com/su2code/SU2, with the commit checked
  (`12eb826f049ef7f67df974dfcb44cf36ee07c0f8`, "Harrier"). The GitHub release tarball is what conda-forge builds from
  (sha256 `c6463b66...`) and holds the same tree, but the cloud proxy refuses archive downloads (403 on
  github.com/.../archive and codeload.github.com). Git is therefore the route here. SU2's own `./meson.py` then runs
  `git submodule update` for its pinned submodules (meson, ninja, CoDiPack, MeDiPack, ...); that works through the
  proxy.
- `vanilla` and `patched` (the default) use: `--buildtype=release -Dcpu-arch=native -Dwith-mpi=disabled
  -Denable-tecio=false -Denable-cgns=false`, with the system g++ 13.3.0 (Ubuntu 24.04). The effective flags are
  `-O3 -march=native -ffast-math -fno-finite-math-only`. `patched` applies `tools/su2_patches/*.patch` in name order.
- `conda-replica` (diagnostic) uses the recipe's options (`-Dcpu-arch=native -Denable-openblas=true`, MPI on). Run it
  inside a micromamba environment holding conda-forge's gcc 14.3.0 and the recipe's host packages; the command is in
  the script header. The environment's CXXFLAGS apply, so the effective flags are `-O2 -march=native -ffast-math`. The
  AD and pywrapper parts of the recipe are left out because they do not touch the primal `SU2_CFD`.
- `CPU_ARCH=<gcc -march value>` replaces `native` and installs to `DIR/<variant>-<arch>`.
- The script is idempotent. It skips the build when `DIR/<variant>/build_info.txt` holds the same key (commit, patch
  hashes, options, compiler, CXXFLAGS). `build_info.txt` records the compiler, the compile flags of one solver file,
  the host and the timings.
- Timings on the 4-core helper container (Xeon 2.1 GHz, AVX-512), ninja -j4:

| build | configure (incl. submodule fetch) | compile + install |
|---|---|---|
| vanilla, gcc 13.3 | 94 s | 168 s |
| patched, gcc 13.3 | 108 s | 165 s |
| conda-replica, conda gcc 14.3 | 103 s | 239 s |

- Packaged reference: `tools/su2_env.sh` installs conda-forge `su2 8.5.0 py311h97eaa5e_0` (openmpi 5.0.11). Its
  recipe (`info/recipe/build.sh`) is built with conda gcc 14.3.0 using `./meson.py build -Dcpu-arch=native
  -Denable-openblas=true -Denable-pywrapper=true -Denable-autodiff=true -Denable-directdiff=true`, plus one patch to
  `meson_scripts/init.py` that forces the archive download of the submodules.
- Gotchas: a killed build can leave `./ninja` running, because its command line does not name the source path. Stop it
  by PID before rebuilding. On conda-forge, `lapack.pc` comes from `blas-devel`.

## 2. Bit-match check (`validation/turbmom_su2_source_check.py`, `.log`)
- Case: the TMR 2-D zero-pressure-gradient flat plate exactly as `tools/su2_tmr_run.py` writes it (its `config()`), with
  S-A using f_t2. The grid is 137x97, rebuilt from the committed coordinate lines with `tools/su2_plot3d_mesh.write_su2`
  (no download). The runs are serial and do 1000 iterations from uniform free stream; rms[Rho] drops 10.9 orders, as in
  the committed 4-rank run `sa_137`, and C_f(0.970084) equals that run's to all 13 printed digits.
- Comparison: every double of the binary restart (19 fields: solution and primitives), the four flow rms columns of
  every history row, and C_f at all 113 wall nodes.

| runs | build difference | result |
|---|---|---|
| conda (A) vs source vanilla (B) | gcc 13.3 vs 14.3, -O3 vs -O2, serial vs MPI, AVX-512 vs AVX2 target | not identical: C_f 8.6e-15 rel., solution variables ≤ 7.8e-13 of scale (Momentum_y), log10 rms history ≤ 0.010 apart near the 1e-13 floor |
| recipe replica native (F) vs A | AVX-512 vs AVX2 target only | not identical, same size (5.7e-13) |
| recipe replica `-march=haswell` (G) vs A | none we know of | **BIT-IDENTICAL** (all fields, all history rows) |
| gcc 13.3 serial `-march=haswell` (H) vs A | compiler, -O level, MPI | not identical, solution variables ≤ 6e-13 of scale |
| vanilla (B) vs patched (C) | the hook patch | **bit-identical** (defaults untouched) |

- Each binary is deterministic: a second, complete run of A to F after a container restart reproduced every printed
  digit.
- How the cause was found: the conda binary contains no `%zmm` (AVX-512) instruction, against about 40,000 in each
  build made here. It does use AVX2, FMA, BMI2, LZCNT and MOVBE, which points to a Haswell-class or AMD Zen 2/3 build
  host. With the target fixed to haswell, the replica reproduces conda exactly (G). The system gcc 13.3 build with the
  same target (H) still differs at roundoff. Exact reproduction therefore needs both the recipe's compiler and flags
  (gcc 14.3, effective -O2) and the target instruction set; either one alone is not enough.
- What follows for us: results from the default source build differ from the conda reference at roundoff only, far
  below anything we report (2% convergence rule; 0.5% referee level). Anyone who needs exact reproduction across
  containers should use the conda package, or build the conda-replica variant with `CPU_ARCH=haswell` (portable to
  any AVX2 machine). A `-march=native` build gives
  different last digits on hosts with different instruction sets.
- verify_logs: since 2026-12-19 the check is split (the GitHub runners have no SU2; `nightly_drift.md`).
  `tools/su2_source_check_run.py` runs A-H with the builds (about 4 minutes on 4 cores, plus about 25 minutes to
  build them all) and writes `reports/turbmom_ops/solver_audit/su2_source_check/`: history rows as written, wall
  C_f, per-field SHA-256 and maxima, and the per-pair restart-field statistics. The validation script reads only
  those files. The re-run of 2026-12-19 (builds made again in a fresh container) gives the same verdicts; A, F, G
  and H are bit-identical to the first run, B-E (`-march=native` builds) differ in the last digits, as section 2
  explains.

## 3. The user algebraic eddy-viscosity hook (`tools/su2_patches/0001-user-algebraic-stub.patch`)
The patch is 53 added lines in 5 files and changes no existing line of behaviour:
- `Common/include/option_structure.hpp`: `TURB_MODEL::USER_ALGEBRAIC`, the option string
  `KIND_TURB_MODEL= USER_ALGEBRAIC`, and the mapping to `TURB_FAMILY::SA`. The SA family supplies a one-variable
  turbulence solver with its plumbing unchanged: solver factory, numerics, restart I/O, output and MPI halo exchange.
- `Common/src/CConfig.cpp`: the banner line, and an error if LM transition is combined with it.
- `SU2_CFD/src/iteration/CFluidIteration.cpp`: for `USER_ALGEBRAIC` the turbulence `SingleGrid_Iteration` (residuals,
  linear solve, update) is skipped and only `TURB_SOL->Postprocessing` runs, once per iteration, after the flow update.
- `SU2_CFD/src/solvers/CTurbSASolver.cpp/.hpp`: `Postprocessing` branches to the new
  `UserAlgebraic_EddyViscosity`, a point loop that calls `nodes->SetmuT(iPoint, muT)`. The flow solver reads the
  value through `GetmuT` in `CNSSolver::Preprocessing`, exactly as for S-A. The stub sets muT = 0.

Fields available pointwise in that loop, on the finest mesh with halos:
- density and laminar viscosity: `flowNodes->GetDensity / GetLaminarViscosity`;
- wall distance: `geometry->nodes->GetWall_Distance`;
- velocity gradient du_i/dx_j: `flowNodes->GetGradient_Primitive(iPoint)[1+i][j]`, plus `GetVorticity` and
  `GetStrainMag`;
- the rest of the primitive state (velocity, pressure, temperature) and the coordinates.

Non-local input: the SA-family variable is never transported under `USER_ALGEBRAIC`, so it is a per-node scalar
slot. It holds the value read from the restart file (`SOLUTION_FILENAME`, column `Nu_Tilde`, with `RESTART_SOL= YES`)
or the free-stream value. A precomputed field, such as an edge quantity or a length scale computed outside SU2 on the
same mesh, can therefore be supplied with no new I/O code. Its free-stream and inlet values follow the SA options, so
`FREESTREAM_NU_FACTOR` sets the value at the far field.

Stub result (VERDICT 3, PASS): run E (`USER_ALGEBRAIC`, mu_t = 0) against run D (`SOLVER= NAVIER_STOKES`):
- mu_t is exactly 0 at every node;
- C_f agrees to 2.0e-14 relative at all 113 wall nodes, and the solution variables agree to 6.3e-13 of their scale;
- the rms[Rho] histories differ by at most 2.6e-6 in log10;
- the fields are not bit-identical because the RANS path evaluates the viscous fluxes with mu_t = 0.0 added in,
  computed in a different order from the laminar solver;
- sanity check only: C_f sqrt(Re_x) = 0.661 at x = 0.97 (Blasius 0.664).

Cost: the stub runs at about the cost of the laminar solver, 76 to 91 ms per iteration against 101 to 103 ms for S-A
(137x97, serial, runs sharing 4 cores). Skipping the transport equation saves about 15 to 25%. A real algebraic rule
adds one point loop, which costs O(nPoint), small next to the flow residual.

## 4. Porting plan for a turbmom rule (engineering, once a 2D form is derived and judged)
1. The rule's 2D form (R11 in RESTART) is derived and judged first. Nothing is ported before that.
2. Pointwise part: write it in `UserAlgebraic_EddyViscosity` from the fields listed above. Its constants come in through
   a new option block (e.g. `USER_ALGEBRAIC_CONSTANTS= (...)`) read in `CConfig`, so that the frozen constant set
   (versioned, `reports/turbmom_ops/constants/<rule>.json`) appears in every cfg. Each port is a new numbered patch.
3. Non-local part, for profile quantities such as the edge, the stress profile or an outer length:
   - (a) a precompute step outside SU2 writes them into the restart's `Nu_Tilde` column, which is the slot above, and
     a driver alternates SU2 chunks with the precompute, as `tools/su2_tmr_run.py` already chunks;
   - (b) an in-solver computation along wall-normal lines, which works on structured TMR-type grids but needs MPI care;
   - (c) a transported auxiliary field: a real second equation, which is a larger change.
   - Choose (a) first; it needs no new C++ for I/O.
4. Checks for each port:
   - the S-A and SST defaults stay bit-identical (VERDICT 2 style);
   - the 1D in-house solver and SU2 agree on a parallel wall flow within the 0.5% referee level, before any separated
     row;
   - convergence: two grids agree within 2%.
5. Implicit coupling: mu_t is lagged by one iteration, exactly as SU2 lags S-A's mu_t. If a stiff rule stalls,
   under-relaxing mu_t in the point loop is the first remedy.

## 5. Porting the benchmark (plan only; no runs beyond the flat plate)
Scope (coordinator, owner decisions 2026-12-18 22:00 and 22:15 UTC): SU2 becomes the solver of record for every
benchmark row, and every row must run in 1D, 2D and 3D.

### Turbulence models SU2 8.5.0 ships (read from `Common/include/option_structure.hpp` at v8.5.0)
- `KIND_TURB_MODEL`: `NONE`, `SA`, `SST`. Nothing else.
- `SA_OPTIONS`: `NONE` (= SA-noft2), `WITHFT2`, `NEGATIVE`, `EDWARDS`, `QCR2000`, `COMPRESSIBILITY`, `ROTATION`,
  `BCM` (Bas-Cakmakcioglu transition), and `EXPERIMENTAL` (allows non-TMR combinations).
- `SST_OPTIONS`: `V1994m`, `V2003m`, with the modifiers `SUSTAINING`, `VORTICITY`, `KATO-LAUNDER`, `UQ`,
  `COMPRESSIBILITY-WILCOX`, `COMPRESSIBILITY-SARKAR` and `DIMENSIONLESS_LIMIT`. Plain `V1994` and `V2003` are
  commented out of the option map.
- Transition: `KIND_TRANS_MODEL= LM` (Langtry-Menter, with SA or SST).
- Hybrid RANS/LES: `SA_DES`, `SA_DDES`, `SA_ZDES`, `SA_EDDES`.
- LES sub-grid models (`IMPLICIT_LES`, `SMAGORINSKY`, `WALE`, `VREMAN`): FEM-DG solver only.
- **Wilcox k-ω 2006 is NOT among them** in SU2 8.5.0 itself. Update 2026-12-19: patch 0002 adds it as
  `KIND_TURB_MODEL= KW2006` (with `KW2006_KLIM`); verified against TMR and our in-house march, S-A and SST byte-identical
  ([solver_audit/su2_kw06.md](solver_audit/su2_kw06.md)). The original plan follows. There is also no k-ε and no algebraic model. SST-V1994m is Menter's model,
  not Wilcox's. The k-ω (2006) reference column therefore needs a port. It would be a new `TURB_MODEL` in the KW family
  that reuses `CTurbSSTSolver`'s two-equation plumbing with Wilcox's constants, stress limiter and cross-diffusion: a
  patch of a few hundred lines, judged against our 1D k-ω 2006 cells at the 0.5% referee level. Until it is ported,
  that column stays on the in-house solvers.
- **Not reachable through SST options.** SST-V1994m/V2003m blend Wilcox's 1988 inner k-ω (β1 = 0.075, σ_k1 = 0.85,
  σ_ω1 = 0.5) with k-ε outside through F1. No option forces F1 = 1. Even with F1 = 1 the result is not k-ω 2006:
  - k-ω 2006 has β0 = 0.0708, σ = 0.5, σ* = 0.6, σ_d = 1/8;
  - its cross-diffusion is switched on only where ∇k·∇ω > 0;
  - its stress limiter C_lim = 7/8 acts on ω in ν_t, not Bradshaw's a1 limiter;
  - its round-jet correction f_β is absent from SST.
  As a USER patch, k-ω 2006 is a new `TURB_MODEL::KW2006` in `TURB_FAMILY::KW`. It reuses `CTurbSSTSolver`
  (variables, boundary conditions, restart, output) with:
  - a new source numerics class (production, β f_β ω², cross-diffusion with the σ_d switch);
  - the limiter in the solver's mu_t postprocessing;
  - its own constants and wall ω boundary condition.
  It also needs the freestream/inlet values made consistent with our 1D k-ω cells. Size: about 300-500 lines, plus the
  check against the 1D k-ω 2006 cells at the 0.5% referee level.

### General choices
- **Solver:** incompressible `INC_RANS` for every benchmark row. The rows are incompressible, and SU2's
  streamwise-periodic driving (`KIND_STREAMWISE_PERIODIC= PRESSURE_DROP | MASSFLOW`) exists only in the incompressible
  solver, which then also needs `INC_NONDIM= DIMENSIONAL`. Compressible `RANS` is kept only for the supersonic
  held-out checks and for the TMR cases, which are specified compressible.
- **Hook:** the USER_ALGEBRAIC patch runs through `CFluidIteration`, which the incompressible path shares. It still has
  to be shown on `INC_RANS` (one flat-plate run) before any rule uses it.
- **Restrictions:** streamwise periodicity is refused with `AXISYMMETRIC= YES` ("no axisymmetric corrections"). A
  periodic pipe is therefore 3D, or axisymmetric with inflow and outflow.
- **"1D" in SU2:** a 1D-on-average flow runs as a thin 2D slab, streamwise periodic with 4 cells in x. Its "2D" is the
  same slab; its "3D" adds spanwise periodicity, an extrusion with 4 cells in z. The in-house 1D solvers remain the
  reference for these rows.
- **Run-time model:** measured here (TMR flat plate, S-A, 13,056 quads, serial): about 7.7 µs per cell per iteration
  in 2D. The estimates below assume about 12 µs per cell per iteration for 3D hexahedra (more faces per cell), 1000 to
  3000 iterations to converge 2D/3D steady RANS, and a speed-up of about 3.5 on 4 MPI ranks. They are estimates, not
  measurements; each family's first port records the real number.

### Families
Columns: SU2 case type and boundary conditions; 2D mesh / run time; 3D case / mesh / run time.

| family (rows) | 2D case and boundary conditions | 2D mesh, run time | 3D case, mesh, run time |
|---|---|---|---|
| channel (5: Re_τ 186-4179) | INC_RANS slab, `MARKER_PERIODIC` translation in x, `KIND_STREAMWISE_PERIODIC= MASSFLOW` (or PRESSURE_DROP), no-slip walls top and bottom, y+ < 1 with geometric stretching | 4 × 120-250 cells: about 1k cells; seconds to 1 min (periodic slabs can need 5000+ iterations) | spanwise-periodic extrusion, 4 × 250 × 4 = 4k cells; under 2 min serial |
| open channel (6: Re_τ 181-6010) | as the channel, with `MARKER_SYM` on top | about 1k cells; about 1 min | extrusion, 4k cells; under 2 min |
| plane Couette (6: Re_τ 170-1975) | slab, top wall moving (`SURFACE_MOVEMENT= MOVING_WALL`, `MARKER_MOVING`, translation rate), no pressure gradient | about 1k cells; about 1 min | extrusion; under 2 min |
| Couette-Poiseuille, fixed wall (3) | moving wall plus `PRESSURE_DROP` | about 1k cells; about 1 min | extrusion; under 2 min |
| pipe (6: Re_τ 496-12055) | `AXISYMMETRIC= YES` with inflow/outflow (no periodicity possible), development length 150-200 D, fully developed state read at the end; Re_τ 12055 needs about 300 radial cells | 2000 × 300 ≈ 0.6M cells: about 1.5-4 h serial, 0.5-1 h on 4 cores. Cheaper alternative: 3D periodic (next column) | true 3D, streamwise periodic (`MASSFLOW`), O-grid cross-section (about 30 × 30 core block plus 4 × 30 × 150-300 wall blocks ≈ 20-37k cells) × 4 in x ≈ 0.1-0.15M cells; 30-60 min serial, 10-20 min on 4 cores |
| ZPG boundary layer (9) | 2D flat plate as TMR: inlet (velocity profile or uniform with a leading edge), outlet pressure, symmetry upstream, top far field or symmetry; rows read at stations matching Re_θ | about 270 × 190 ≈ 50k cells; about 10-20 min serial, 3-6 min on 4 cores | spanwise extrusion (4 cells, periodic) ≈ 0.2M; 1-2 h serial, 20-35 min on 4 cores |
| APG boundary layers (25: b1n, b2n, m13n at x = 600 and 1500-2300) | 2D from x = 347: inlet profile from the LES (`SPECIFIED_INLET_PROFILE= YES`, `INLET_FILENAME`); outlet pressure; **edge velocity U_e(x) imposed through the top boundary**, which is an INC velocity inlet with a per-vertex profile (u, v) = (U_e(x), V_top(x)). V_top starts from inviscid continuity (V_top ≈ -h dU_e/dx), and an outer driver loop corrects it until the computed edge velocity matches the target within 0.1% (the suction/blowing top boundary the LES itself used). Each driver pass is one SU2 chunk, as `tools/su2_tmr_run.py` already chunks | about 500 × 200 = 0.1M cells per case, × 3 driver passes; about 40 min serial per pass, 12 min on 4 cores | extrusion × 4 ≈ 0.4M; about 4 h serial per pass, about 1.2 h on 4 cores |
| plane jet, plane wake (marched and self-similar), mixing layers r = 0, 0.6, 0.9 | 2D inflow/outflow: inlet profile from the row's start (top-hat jet with co-flow floor; wake deficit; two-stream profile, optionally with a splitter plate); lateral boundaries are far field or entraining pressure boundaries, x/h about 100-200; spreading rates read from the self-similar region | 0.1-0.2M cells (stretched laterally); 30-60 min serial, 10-20 min on 4 cores. Free-stream turbulence floors (ν̃_∞, k_∞) must be set and recorded: they move spreading rates | extrusion × 4 (0.4-0.8M); 2.5-5 h serial, about 1-1.5 h on 4 cores |
| round jet | `AXISYMMETRIC= YES`, inflow/outflow, x/D about 100 | about 0.1M; about 30 min serial | **true 3D** round jet (owner): an O-type mesh of the jet column, about 64 azimuthal × 200 radial × 400 axial ≈ 5M cells (or 1/4 sector with symmetry planes ≈ 1.3M); 20-50 h serial, 6-15 h on 4 cores. This is the most expensive row; the sector variant is recommended |
| wall jet (S, y_m/y_1/2) | 2D: slot inlet on a no-slip wall, outlet pressure, top entrainment boundary | about 0.15M; about 45 min serial | extrusion × 4; about 3 h serial, about 1 h on 4 cores |
| square duct (held-out) | no 2D form: the mean flow is 3D (secondary flow) | n/a | true 3D, streamwise periodic (`MASSFLOW`), 4 × 100 × 100 cross-section with wall clustering on all four walls ≈ 40k cells; 15-30 min serial. Linear eddy-viscosity models (S-A, SST, k-ω, any algebraic rule) give no secondary flow; SA-QCR2000 does. 1D-equivalence check: none; it is a 3D check against DNS (Pinelli et al.) friction and the secondary-flow magnitude |
| backward-facing step | TMR 2DBFS (Driver-Seegmiller) grid and boundary conditions; compressible as TMR specifies, or INC | about 0.1-0.2M; 0.5-1.5 h serial | extrusion × 4 (RANS check of the 2D answer); about 4-6 h serial |
| periodic hill (Re 10595) | 2D streamwise periodic, INC `MASSFLOW`, no-slip hill walls | 0.05-0.1M; 20-40 min serial | extrusion × 4 for the RANS check (0.2-0.4M, 2-3 h serial). Spanwise 3D structure needs DDES, a different model class, not planned |
| NASA wall hump | TMR 2DWMH grid, suction/blowing off (baseline case) | about 0.2M; about 1.5 h serial | extrusion × 4; about 6-8 h serial, about 2 h on 4 cores |
| NACA 4412 near stall | TMR 2DN44 C-grid, compressible (M = 0.09), as TMR specifies | 0.1-0.4M; 1-3 h serial | extrusion × 4; 6-12 h serial, about 2-3 h on 4 cores |
| cylinder Re_D 3900, L_r | unsteady: 2D URANS, dual time (`TIME_MARCHING= DUAL_TIME_STEPPING-2ND_ORDER`), O-grid, about 100 shedding periods | about 0.1M × about 20k physical steps × 20 inner iterations: days serial. 2D URANS is known to miss L_r badly | spanwise πD extrusion with SA-DDES (about 2-3M cells); weeks on 4 cores. Not feasible in this container; it needs a cluster or stays unrun, as it is now |

Mesh sources:
- wall flows, ZPG and APG boundary layers, jets, wakes, mixing layers, wall jet, square duct and pipe O-grid: generated
  by our own script (a new `tools/su2_mesh_*.py`, numpy only, like `tools/su2_plot3d_mesh.py`), with the wall spacing
  taken from the in-house solver's grid so that y+ matches;
- BFS, hump and NACA 4412: the TMR PLOT3D grids (download to `data/sources/`, convert with `-I`);
- periodic hill: the ERCOFTAC/Breuer et al. geometry, our own structured grid;
- cylinder: our own O-grid.

### How a 3D run of a 1D-on-average flow is checked against the 1D answer
1. **Symmetry check:** with spanwise-periodic boundaries and a spanwise-uniform start, the steady RANS solution must stay
   spanwise uniform. Report max over z of |u(x,y,z) - u_z-avg(x,y)| / u_τ; it must be at roundoff (below 1e-8). Anything
   larger is a boundary-condition, mesh or solver error, never physics.
2. **2D = 3D:** the z-averaged 3D solution must equal the 2D slab result to 1e-6 relative in C_f and U_b. This is the
   same discretisation in the 2D planes, so only roundoff and convergence differ.
3. **SU2 = 1D in-house:** C_f (or U_b/u_τ) of the 2D/3D slab must agree with the in-house 1D solver within 0.5% (the
   referee level already used for SU2, `solver_audit/su2_tmr_flatplate.md`). Velocity profiles must agree at matched y+
   within 1% of U_b, with each solver's two-resolution convergence (2%) shown first.
4. **Pipe:** the 3D O-grid is not axisymmetric cell by cell. The azimuthal variation of τ_w must be below 0.1%
   (O-grid quality), then the pipe passes check 3 against the 1D radial solver. The axisymmetric inflow/outflow variant
   is checked at the outlet the same way, with the development length shown long enough (C_f changes by less than 0.1%
   over the last 20 D).
5. **Boundary layers and free shear:** the 3D extrusion is checked by 1 and 2 against the 2D SU2 run. The 2D run is
   checked against the in-house marchers at the scored stations; the marchers are parabolic and SU2 is elliptic, so the
   two can differ by the upstream influence near the inlet. That difference is reported, not tuned away.
6. **Order:** a new row is ported 2D first, then 3D; a failure in check 1 or 2 stops the 3D port. The scoreboard keeps
   the in-house 1D numbers until a family's SU2 port passes checks 1-3 on every row; the switch is then a versioned event
   that re-scores the family.

Total cost if every row ran in 2D and 3D on 4 cores, without the round-jet full 3D and the cylinder: about 1-2 days
of CPU for the 2D/3D steady ports, dominated by the APG driver passes and the separated 3D extrusions. The round jet in
full 3D adds about 0.5 day as a sector or 1-2 days as a full circle.

## Limits
- Serial builds only for `vanilla` and `patched`. MPI works in the `conda-replica` variant (openmpi from conda). The
  hook's point loop runs on each rank's partition with halos, but it has not been run in parallel.
- Only the compressible RANS path (`SOLVER= RANS`) was exercised. INC_RANS goes through the same iteration code but is
  untested. Multigrid (`MGLEVEL > 0`) is untested: the frozen variable is not restricted to coarse levels, and mu_t on
  coarse levels would need the same postprocessing call.
- Under `USER_ALGEBRAIC` the history column `rms[nu]` is meaningless, because no turbulence residual is computed.
- Wall functions, the LM transition model and the discrete adjoint are not supported with the hook.
- The bit-match covers one case, one grid and one model (S-A). SST was not rerun, because the same instruction-set
  argument applies.
- The conda binary's build host is inferred from its instruction set, not read from conda-forge's CI logs.

## Reproduce
```
tools/su2_env.sh /home/user/su2                                    # conda SU2 8.5.0 (A)
tools/su2_build_source.sh /home/user/su2src vanilla                # B, D
tools/su2_build_source.sh /home/user/su2src patched                # C, E
CPU_ARCH=haswell tools/su2_build_source.sh /home/user/su2src vanilla   # H
# F and G: inside conda-forge gcc 14.3 (command in the script header), with and without CPU_ARCH=haswell
python validation/turbmom_su2_source_check.py                      # about 6 min on 4 cores
```
