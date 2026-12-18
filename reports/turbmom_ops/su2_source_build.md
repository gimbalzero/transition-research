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
- verify_logs: the script runs in about 6 minutes on 4 cores, so verify_logs can reproduce it directly. It needs the
  builds named in its docstring (about 25 minutes to build all of them).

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
