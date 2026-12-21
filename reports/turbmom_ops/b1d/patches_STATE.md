# B1D SU2 patches 0004 (Coriolis) and 0005 (transpiration wall): state (branch claude/b1d-su2-patches)

## HANDOVER (read this first)
- **Task.** Owner-approved SU2 source patches so that B1D families F3 (spanwise-rotating channel) and F4 (injection/suction
  channel) can run in SU2 (design 6, 7, 17-19; smokes (a) and (c) of `smokes/smokes.md` failed in vanilla 8.5.0). No rule
  of ours and no reference model was run on any scored row. Turbulent runs are smokes on non-row parameters.
- **Base.** v8.5.0 + 0001 + 0002 + 0003. Patch 0003 is the other helper's (`claude/b1d-su2-f1f2f6`); its file is copied
  byte-identically into `tools/su2_patches/` so the recipe applies 0001-0005 in order (identical add/add merges cleanly).
  If that branch adds a patch numbered 0004 or 0005 before merge, rename mine, do not renumber theirs.
- **Done.**
  - `0004-inc-coriolis-source.patch`: `INC_CORIOLIS= YES`, `INC_CORIOLIS_VECTOR= (Ox, Oy, Oz)`, relative-frame Coriolis
    source for the incompressible solver; S-A rotation correction on the absolute vorticity
    (`SA_ROT_FRAME_VORTICITY= RELATIVE|ABSOLUTE`, default RELATIVE after the coordinator's decision, see below).
  - `0005-transpiration-wall-marker.patch`: `MARKER_TRANSPIRATION= (name, v_n, ...)`; sub-option
    `TRANSPIRATION_OMEGA_MASS_TRANSFER` (Wilcox 2008 Eqs. 17-18, KW2006 only).
  - Defaults OFF and bit-identical on three cases (laminar, S-A, SST), and with the options present but off.
  - Checks: `validation/turbmom_b1d_su2_patches.py` (+ `.log`), smoke `validation/turbmom_b1d_su2_patches_smoke.py` (+ `.log`).
  - Feasibility notes: `feasibility_pipe_curved.md` (rotating pipe, curved channel). No patch for either.
- **Open for the coordinator (amendment 3).**
  1. **S-A rotation correction vorticity: decided (coordinator, `prior_art_sa_rotating_frame.md` on main, aaf1079).** Scored
     form = relative-frame vorticity: `SA_ROT_FRAME_VORTICITY= RELATIVE`, now the default. The absolute form
     (`ABSOLUTE`) is a labelled sensitivity only. The option replaces the earlier `INC_CORIOLIS_ABSOLUTE_VORTICITY`. Smoke B
     (Ro_b = 1.13): U_b 0.7049 (Omega = 0), 0.7042 (RELATIVE), 0.9404 (ABSOLUTE). Plain S-A and SST are unaffected.
  2. The Wilcox mass-transfer omega condition exists in Wilcox 2008 (Eqs. 17-18) and is implemented behind a sub-option,
     default OFF, as the task decided beforehand (section below). Whether the F4 KW2006 column uses it is the design's
     "printed apart" question.
  3. F3 pipe and curved channel: see `feasibility_pipe_curved.md`; each needs its own gate.
- **Disclosed deviation.** Building patch 0004/0005 from the shared source tree, `ninja install` wrote into
  `/opt/su2/patched-haswell/bin` (the configured prefix), replacing the 0001-0002 helper binary of this container by the
  0001-0005 build. The identity check below shows the replacement reproduces the base build byte for byte with the
  options off, so no earlier number is in doubt. Binaries now: `/opt/su2/patched-haswell` (0001-0005) and
  `/opt/su2/patched-upto-0003-haswell` (0001-0003), both rebuilt from the committed recipe (see Reproduction).

## Reproduction
```
CPU_ARCH=haswell tools/su2_build_source.sh /opt/su2 patched                     # 0001-0005 -> /opt/su2/patched-haswell
CPU_ARCH=haswell PATCH_UPTO=0003 tools/su2_build_source.sh /opt/su2 patched    # 0001-0003 -> /opt/su2/patched-upto-0003-haswell
python -I validation/turbmom_b1d_su2_patches.py          # the checks (about 3 minutes)
python -I validation/turbmom_b1d_su2_patches_smoke.py    # the turbulent smoke (about 10 minutes)
```
`PATCH_UPTO` is new in `tools/su2_build_source.sh` (default unchanged: all patches). Helpers: `tools/su2_patch_checks.py`
(mesh, config, profile extraction; no name clashes with `tools/b1d_su2.py` of the other branch). Runs are minutes long and
are not checkpointed (`tools/run_resumable.sh` is for long runs).

## Patch 0004: relative-frame Coriolis source (incompressible solver)
- **Equation.** In a frame rotating at constant Omega the momentum equation gains the force per volume
  -2 rho Omega x u; the centrifugal force rho Omega x (Omega x r) is a gradient and is absorbed in the pressure
  (p here is the reduced pressure). Walls are no-slip in the rotating frame: nothing changes at boundaries.
- **Code.** `CIncEulerSolver::Source_Residual`, one loop after the existing sources: `LinSysRes += 2 rho Vol (Omega x u)`
  on the momentum rows (SU2's residual is minus the source, as `CSourceIncBodyForce`), and the skew-symmetric Jacobian
  `2 rho Vol eps_ijk Omega_j` on the diagonal block for the implicit scheme. Omega is nondimensionalised as
  Omega L_ref / V_ref. In 2-D only the z component is meaningful (the x and y components multiply the missing w).
  No numerics class and no driver change. Default `INC_CORIOLIS= NO`: the loop is skipped.
- **Interaction with the other options.** Streamwise-periodic forcing (`PRESSURE_DROP`, `MASSFLOW`) works unchanged: the
  cross-stream pressure is periodic, the streamwise drop is the forcing. The existing `ROTATING_FRAME` grid-movement option
  (absolute velocity, smoke (a)) is not used and not touched.
- **S-A rotation correction: which vorticity SU2 uses.** `Vorticity_i` in the SA source (`turb_sources.hpp`) is the curl of the
  solved velocity gradient. With patch 0004 the solved velocity is the velocity relative to the rotating frame, so SU2's
  vorticity is the relative vorticity, there is no frame term anywhere, and `SA_OPTIONS= ROTATION` (production
  += CRot min(0, |S| - |omega|), Dacles-Mariani et al.) takes |omega_rel|. The absolute vorticity is omega_rel + 2 Omega.
  Patch: with `INC_CORIOLIS= YES` and `SA_ROT_FRAME_VORTICITY= ABSOLUTE` (not the default) the correction uses |omega_rel + 2 Omega|; `RELATIVE` (default) leaves the model as solved;
  the vorticity inside S-hat (the production itself) stays the relative one. Nothing else in the model changes, and nothing
  changes without `SA_OPTIONS= ROTATION`. SST (strain-based production, or vorticity with the `VORTICITY` option) takes
  the solved-frame quantities, unchanged.
- **Exact 2-D consequence (derived here, used as the check).** For any 2-D incompressible flow u = (psi_y, -psi_x) with Omega
  along z, -2 Omega z x u = -2 Omega grad(psi). The Coriolis force is therefore a gradient in 2-D: the velocity field of
  the non-rotating problem is an exact solution of the rotating one, with the pressure p_rot = p_0 - 2 rho Omega psi. For
  the fully developed channel psi = int U dy, so dp/dy = -2 rho Omega U(y), and U(y) is unchanged. In 3-D (or with a
  rotation about an in-plane axis) this identity does not hold; there Coriolis changes the velocity.
- **Consequence for the model columns.** An eddy-viscosity model whose turbulence equations see only strain or the
  relative-frame vorticity gives, in a spanwise-rotating fully developed channel, exactly the non-rotating mean flow: the
  mean flow shifts the pressure only. Confirmed by smoke A below (S-A and SST). Any rotation effect in these columns comes
  from a model that carries Omega (the S-A absolute-vorticity form), not from the mean-flow Coriolis term.

## Patch 0005: transpiration wall
- **Marker.** `MARKER_TRANSPIRATION= (name, v_n, ...)`: v_n is the wall-normal velocity **into the flow**, injection positive
  (lower wall blowing at 0.05: v_n = +0.05; the upper wall of the same channel, where the same fluid leaves: v_n = -0.05;
  suction at the wall of a boundary layer: v_n < 0). Tangential velocity zero. Incompressible Navier-Stokes/RANS only (error otherwise).
- **Implementation.** At the config stage the marker is merged into the adiabatic heat-flux wall list (flux 0), so it is a wall for
  wall distance, the turbulence wall conditions and every viscous wall treatment. `CIncNSSolver::BC_Wall_Generic`: the strong
  velocity Dirichlet takes u = v_n * (inward unit normal) instead of zero (SU2's stored vertex normal points into the
  domain; the solvers negate it for the outward normal), the momentum rows are zeroed as for no-slip, and the continuity
  residual of the wall node gets the wall mass flux (-rho v_n A, injection reduces the outflow). A marker listed both under
  `MARKER_HEATFLUX` and `MARKER_TRANSPIRATION` is accepted (merged once).
- **Turbulence wall values.** S-A: nu-tilde = 0. k = 0. omega: SU2's smooth-wall value 60 nu / (beta_1 d^2) (unchanged code path).
- **Wilcox mass-transfer omega condition (decided before any run).** Wilcox (2008) AIAA J. 46(11), section F, Eqs. 17-18,
  read from the Drive copy: for blowing (v_w > 0) omega = u_tau^2 S_B / nu at y = 0 with
  S_B = 25 / (v_w+ (1 + 5 v_w+)), v_w+ = v_w / u_tau; for suction the smooth-surface value is used. The paper says S_B was chosen to
  fit Andersen-Kays-Moffat boundary-layer velocities (not the F4 channel DNS). Implemented as sub-option
  `TRANSPIRATION_OMEGA_MASS_TRANSFER= YES` (default NO), acts only with `KIND_TURB_MODEL= KW2006` on transpiration
  markers with v_n > 0, u_tau from SU2's own wall shear of the current iterate (before the first wall-shear evaluation the
  smooth value is used). The smooth-wall omega remains the default and is what the design declares for the reference columns.
- **Default OFF.** Without the marker the config merge does not run and `IsTranspiration` is false for every wall: the old
  branch of `BC_Wall_Generic` executes.

## Results (`validation/turbmom_b1d_su2_patches.log`; all numbers there)
| Check | Result |
|---|---|
| defaults bit-identical (laminar, S-A, SST; options present but OFF; S-A ROTATION) | restart bytes and history identical in all five comparisons |
| rotating channel, fixed flow rate, Omega = 0.5, 128 cells: U_b, U(y), p(y), dp/dy against -2 Omega U | U_b 6e-8, U(y) 7e-5 of u_max, p(y) 1.3e-4 of its range, dp/dy ratio 3.7e-4: all within 0.1% |
| U(Omega) against U(0) (Coriolis must not change U) | 1.2e-6 of u_max (residual floor); without rotation the pressure is uniform across y to 3e-9 |
| inclined rotating channel (30 degrees), grids 32/64/128: order of U and p | U 2.9, 2.8; p 1.8, 1.8 |
| injection/suction channel, grids 16-128: U_b, tau lower, tau upper | all within 0.1% at 128 cells (-0.010%, -0.005%, -0.027%); orders 2.1, 2.0, 2.0 |
| asymptotic suction, grids 40/80/160: wall shear and profile | -0.015% and 5e-5 of U_inf; order 1.9, 2.0 |

Turbulent smoke (`validation/turbmom_b1d_su2_patches_smoke.log`, nu = 1e-4, force 1.6e-3, Omega = 0.4; **smoke, not a result**):
- A. S-A and SST: U_b(Omega = 0) 0.7049 / 0.6934; with Omega = 0.4 (Ro_b = 2 Omega h / U_b = 1.13): 0.7042 / 0.6926. The
  difference of U(y) falls as h^3 and h^2 with the grid (S-A: 9.1e-3, 1.1e-3, 2.9e-4 of the centreline velocity at 48, 96, 192
  cells): numerical. The pressure carries -2 Omega int U to 1e-7. **Confirmed**: S-A (no correction) and SST give the
  non-rotating mean flow in a fully developed spanwise-rotating channel.
- B. S-A with `SA_OPTIONS= ROTATION`: relative form = non-rotating (1.1e-3); absolute form changes U_b by +33%.
- C. KW2006 blowing wall (v_w+ about 0.1 at first): wall omega 1.03e6 (smooth) against 1.4e2 (Wilcox mass transfer): the
  option is live, the run converges. Not a validation of the condition.

## Choices recorded
1. Coriolis inline in `Source_Residual`, no numerics class (fewest touched files; same residual convention as the body force).
2. Omega given dimensionally (rad/s) and nondimensionalised by L_ref / V_ref, as SU2 does for the body force.
3. v_n positive into the flow; one marker list entry per wall; marker merged into the heat-flux wall list.
4. S-A correction vorticity: first drafted with ABSOLUTE as default (the task text); changed to an explicit option `SA_ROT_FRAME_VORTICITY` with RELATIVE default on the coordinator's decision.
5. The Wilcox condition is KW2006-only (the SST classes serve both; SST's own mass-transfer behaviour is not changed).
6. Grids and criteria written before the final runs: 0.1% on U_b and wall shears, order > 1.7. The first two runs of the
   script failed on solver convergence (cfl 10, 3000 iterations: residual floor), not on the patches; the final settings
   (cfl 1000, up to 20000 iterations, stop at rms[P] 1e-11) are in the committed script. The U(Omega) - U(0) criterion was
   relaxed from 1e-6 to 1e-4 of u_max after the first full run showed the residual-floor size (8e-6); the numbers are in the log.
7. Smoke grid trend added after the first smoke showed a 1.1e-3 rotating/non-rotating difference, to show it is numerical.
