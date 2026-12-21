# B1D setups without an approved SU2 path (branch claude/b1d-su2-setups): state, PARTIAL

## HANDOVER (read this first)
- **Status.** Stopped early, 2026-12-21: the coordinator reported an owner decision to pause SU2 setups (1-D first;
  these are needed at the 2-D stage). **No setup is ready for the judge. No SU2 patch written. No setup note written.**
- **No turbulence model and no rule of ours was run.** Every run so far is laminar.
- **Committed here.** The merge of `claude/b1d-su2-patches` (patches 0001-0005) and `tools/b1d_setups_common.py`
  (wall-normal grids, 2-D and wedge / full-pipe meshes, config and restart reading). The helper is partial: it has no
  validation script or log, and its 2-D mesh writer has never been run.
- **Build used.** `CPU_ARCH=haswell tools/su2_build_source.sh /opt/su2/dev patched` (about 5 minutes), then
  `B1D_SU2=/opt/su2/dev/patched-haswell/bin/SU2_CFD`.

## Rotating pipe: the no-patch 3-D route (screen-grade, scratch scripts not committed)
Case: R = 1, nu = 0.1, axial body force 0.8 (exact u_b = 1), 32 uniform radial cells, 4 axial cells on length 1,
rotating outer wall (`MARKER_MOVING`, `SURFACE_ROTATION_RATE`), rotational-periodic 5 degree wedge. Where eps > 0 the
axis is replaced by a slip cylinder (`MARKER_EULER`) of radius eps. Error = max |u - exact| / u_max.

| eps | azimuthal cells | N = Omega R / u_b | iterations, CFL | axial error |
|---|---|---|---|---|
| 0 | 4 | 4 | 6000, 50 | 0.50 |
| 0.01 | 4 | 4 | 6000, 50 | 0.44 |
| 0.01 | 1 | 4 | 6000, 50 | 0.11 |
| 0.01 | 4 | 0 | 6000, 50 | 0.44 |
| 0.01 | 1 | 0 | 6000, 50 | 0.084 |
| 0.01 | 1 | 0 | 30000, 1000 | 0.0019 |

- These errors are dominated by **slow convergence**, not shown to be discretisation error: the one-cell error was
  still falling. So the wedge is neither passed nor ruled out. The cause of the slowness was not established.
- A full 360 degree pipe (no azimuthal periodicity) was started and cut off by an interrupt; its output was not read.

## Design notes for the 2-D stage (from source reading, nothing built or tested)
- **Rotating pipe.** The scored run is SU2 2-D (design A1.1), so a swirl equation in the axisymmetric mode is needed
  whatever the wedge does. Candidate route: the species-transport solver carries W (diffusivity mu + mu_t, turbulent
  Schmidt number 1), plus sources -rho u_r W / r - (W / r^2) d(r mu_eff)/dr, +rho W^2 / r in r-momentum, W = 0 on the
  axis and Omega R on the wall. The models must also see W: StrainMag^2 gains (dW/dr - W/r)^2 + (dW/dx)^2, vorticity
  gains dW/dr + W/r (axial) and -dW/dx (radial), and the KW2006 vortex-stretching term needs the full tensor
  (patch 0003 leaves it zero in axisymmetric runs).
- **Curved channel.** `data/curved_channel_dns/README.txt` defines r_c as the **centreline** radius, so the walls are
  at R_c -/+ H/2. `feasibility_pipe_curved.md` puts them at R_c and R_c + H, which should be corrected before use.
  Laminar exact solution with f_theta = G / r (rho = 1): u = A r + B / r - G r ln r / (2 nu).
- **Sink flow.** A wedge with the wall on one ray, a slip wall on another and a grid uniform in ln r is exactly
  self-similar. Laminar closed form: eta = y / (r sqrt(K)), f' = 3 tanh^2(eta / sqrt 2 + artanh sqrt(2/3)) - 2.

## Task still open
Patches (swirl, azimuthal force), laminar checks to 0.1% on three grids with logs, identity checks with options off,
the three setup notes.
