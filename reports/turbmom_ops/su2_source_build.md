# SU2 8.5.0 built from source: build, bit-match check, user-model hook

Status: **PAUSED** (coordinator, on the owner's instruction, 2026-12-18; D85 goes first). Engineering only: no
physics, no new turbulence model. Branch `claude/su2-source-build`.

## Done
- `tools/su2_build_source.sh DIR [vanilla|patched]` written (idempotent; records compiler, flags, timings in
  `DIR/<variant>/build_info.txt`). Source: shallow git clone of tag v8.5.0, commit
  `12eb826f049ef7f67df974dfcb44cf36ee07c0f8` checked. The GitHub release tarball (what conda-forge builds from,
  sha256 `c6463b66...`) is refused by the cloud proxy (403 on github.com/.../archive and codeload.github.com), so
  git is the route; SU2's `meson.py` preconfigure then runs `git submodule update` for its pinned submodules, which
  works. Options: release, `-Dcpu-arch=native`, serial (`-Dwith-mpi=disabled`), no TecIO/CGNS. Not yet run to the
  end: the first build was stopped at 69 of 305 objects for the pause (configure, including the submodule fetch and
  ninja bootstrap, succeeded with system g++ 13.3.0).
- Packaged reference installed with `tools/su2_env.sh` (conda-forge su2 8.5.0 py311h97eaa5e_0, openmpi 5.0.11).
  Its recipe: conda gcc 14.3.0, `./meson.py build -Dcpu-arch=native -Denable-openblas=true -Denable-pywrapper=true
  -Denable-autodiff=true -Denable-directdiff=true` (MPI on), one patch to `meson_scripts/init.py` (submodule
  fetch only). Expected consequence for the bit-match: different compiler major version (13 vs 14) and a different
  build host for `-march=native`, so last-digit differences are possible; if so, a second build with conda's
  gcc 14.3 isolates the compiler as the cause.
- 137x97 TMR mesh reproduced from the committed grid lines (`data/tmr_flatplate/grid_137x97_{x,y}.txt`) with
  `tools/su2_plot3d_mesh.write_su2` (no download needed).

## Hook design (from reading the source; not yet implemented)
- Option: add `USER_ALGEBRAIC` to `enum class TURB_MODEL` and `Turb_Model_Map` (`Common/include/option_structure.hpp`)
  and map it to `TURB_FAMILY::SA` in `TurbModelFamily`. The SA family gives a one-variable turbulence solver with all
  plumbing (solver factory, numerics, restart I/O, output) unchanged, so the patch stays small and SA/SST defaults
  are untouched.
- mu_t is set pointwise in `CTurbSASolver::Postprocessing` (`SU2_CFD/src/solvers/CTurbSASolver.cpp:250`), loop over
  points with density, laminar viscosity, wall distance (`geometry->nodes->GetWall_Distance`) and the flow
  primitive gradients (`solver_container[FLOW_SOL]->GetNodes()->GetGradient_Primitive`) available; the flow solver
  picks it up in `CNSSolver::Preprocessing` (`GetmuT`, line 150). The stub branches there: mu_t = 0.
- Non-local input: the SA family's single transported variable can be frozen (skip its residuals/update for
  `USER_ALGEBRAIC`) and then carries a per-node scalar read from the restart file (SOLUTION_FILENAME column
  `Nu_Tilde`), i.e. a precomputed field with no new I/O code.

## Next (on resume)
1. Finish the vanilla build; time it.
2. `validation/turbmom_su2_source_check.py` + `.log`: TMR flat plate S-A (`tools/su2_tmr_run.config`, 137x97,
   serial, fixed 1000 iterations) with the conda and source builds; compare the full residual history and C_f at
   every wall node and at x = 0.970084. Report equal to the last digit or the size and cause of any difference.
3. Patch `tools/su2_patches/0001-user-algebraic-stub.patch`; build `patched`; show (a) S-A bit-identical to the
   vanilla source build, (b) `KIND_TURB_MODEL= USER_ALGEBRAIC` reproduces SU2's laminar (`SOLVER= NAVIER_STOKES`)
   flat plate.
4. Fill in timings, outcomes, cost per iteration and limits here; `tools/check_repo.py`; one message to the
   coordinator.
