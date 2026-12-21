# B1D SU2 feasibility smokes (a)-(c): results

Design section 7. Each smoke only decides whether a path works; **no number from any smoke is a result, enters a score
or is used anywhere else.** Tool: SU2 8.5.0 (conda-forge build via `tools/su2_env.sh`, vanilla, serial), tiny 2-D slabs
(4 x 80-96 cells, L = 1, half height 1), written by `su2_smokes.py` (committed with its three logs `smoke_{a,b,c}.log`).
Laminar flow except the two one-equation/two-equation runs in (c); the question in each case is the boundary or forcing
mechanism, not turbulence. Nothing here ran a turbulence model on a B1D row.

| Smoke | Verdict | One-line reason |
|---|---|---|
| (a) spanwise rotation with streamwise periodicity | **does not work** (as designed, in vanilla SU2 8.5.0) | `ROTATING_FRAME` is an absolute-velocity formulation: the walls get the rigid-rotation velocity, which is not periodic and depends on the axis |
| (b) compressible body-force driving with periodic markers | **works**, with an outer loop for constant mass flow | force per unit volume balances the wall shear to 0.2%; bulk velocity responds linearly to the force |
| (c) transpiration wall markers | **does not work as designed** | velocity-inlet markers set the wall-normal velocity exactly but do not enforce no-slip or the wall shear |

## (a) Spanwise rotation, streamwise periodic: does not work
- Setup: `INC_NAVIER_STOKES`, `KIND_STREAMWISE_PERIODIC= PRESSURE_DROP` (the v8 channel setup), laminar Poiseuille channel
  (nu = 0.1, -dp/dx = 1, exact U_b = 3.3333), then `GRID_MOVEMENT= ROTATING_FRAME`, `ROTATION_RATE= (0, 0, 1)`,
  `MOTION_ORIGIN` at x0 = 0 and at x0 = L/2 (the design's treatment).
- Control: without rotation the run reproduces the exact solution (U_b 3.33343, max error 4.5e-4 of u_max, max |v| 3e-6).
- With rotation both runs complete but solve a different problem: the wall cells carry u = +1 and -1 and v = Omega x0-dependent
  (v = 1.0 at x0 = 0, 0.5 at x0 = L/2). SU2 solves for the *absolute* velocity and gives the no-slip walls the rigid-rotation
  velocity Omega x (r - r0). A channel at rest in the rotating frame has all four wall values zero. The mean flow is
  wrong by a factor of 2 in U_b (6.626 against 3.333), the wall v follows the axis position x0, and the cross-stream
  pressure gradient is 0.035 of the Coriolis value -2 Omega u that a rotating channel needs (1 expected).
- Why: the rotating-frame source is the absolute-velocity form; the relative-frame Coriolis force -2 rho Omega x u
  with the centrifugal part absorbed in a reduced pressure (periodic) is not what SU2 solves, and the wall velocity
  Omega x r is not periodic. The design's x0-independence test fails in the sense that matters: the answer is not a
  rotating channel for any x0.
- What would make it work: a source-code patch adding the relative-frame Coriolis source to the incompressible
  solver (centrifugal term dropped into a reduced pressure). Not attempted here (outside a smoke). Until then F3
  spanwise-rotating channel is a **blocked R11 item** for SU2 (report to the owner, do not replace silently).
- Untested: the axially rotating pipe and the curved channel need their own mechanism (swirl, curvature) and are not
  covered by this smoke.

## (b) Compressible body force with periodic markers: works
- Setup: `NAVIER_STOKES`, laminar, isothermal walls at 300 K, `MARKER_PERIODIC` (translation L), `BODY_FORCE= YES`,
  `BODY_FORCE_VECTOR= (f, 0, 0)`, dimensional air. Started from the laminar profile of each force (a uniform start does not
  evolve in 12 000 iterations: the force is small against the acoustic time step, not a failure of the path).
- Without `BODY_FORCE= YES` the vector is silently ignored (two different forces gave identical residual histories).
- With it: sum of the two wall shears / (f x 2H) = 0.9975, 0.9978, 0.9985 for f = 0.0054, 0.0108, 0.028 (the first two
  at M_b 0.29 and 0.58, the third at M_b 1.49): the force is a force per unit volume and the momentum balance closes to 0.2%.
  Doubling f doubles the bulk velocity (99.98 to 199.96 m/s). Residuals fall (density -8 to -6.4 at M_b 1.5; the
  supersonic case is less converged: momentum residual -3.7) and the runs exit normally.
- Consequence: SU2 has no mass-flow controller for the compressible periodic slab, so a constant-mass-flow row needs
  an outer loop on f (a secant on u_b, a few runs). That is a driver feature, not a blocker.
- Not tested: turbulence at M_b 1.5, the pipe geometry (wedge), 3-D, and grid convergence.

## (c) Transpiration markers: does not work as designed
- Setup: both walls replaced by `MARKER_INLET` velocity-inlet markers (`INC_INLET_TYPE= VELOCITY_INLET`), blowing at the
  lower (v = +v0) and suction at the upper (v = +v0, the fluid leaves), `KIND_STREAMWISE_PERIODIC`. The laminar exact solution
  with uniform v0 (u = (G/v0) y + B (exp(v0 y/nu) - 1)) is the check.
- What works: the wall-normal velocity is imposed exactly (v = 0.09999 at mid-height, 0.09999 and 0.10001 at the two
  markers, v0 = 0.1); the run converges; `MARKER_INLET_TURBULENT` is accepted for S-A (nu_tilde) and SST (k, omega).
- What fails: the tangential velocity in the cell at each marker is 0.0735 (blowing) and 0.461 (suction), exact 0; U_b is
  3.369 against the exact 3.129 (+7.7%) and the profile differs from the exact solution by 9.7% of u_max. The inlet
  boundary condition does not apply no-slip or the viscous wall shear, so the markers are not walls for momentum.
  Wall shear from the profile is therefore not the wall friction C_f of the row.
- Turbulence values at the markers (declared choice: nu_tilde = 0, k = 0, omega as for a smooth wall): S-A and SST run with
  `MARKER_INLET_TURBULENT= (marker, 0.0)` and `(marker, 0.0, 1.0)`; SU2 has no option that gives omega the smooth-wall
  value at an inlet marker, so the omega part of the declared choice is not available even if the momentum problem
  were fixed. The numbers from those two runs are not used.
- What would make it work: a source patch that treats a transpiring wall as a no-slip wall with a prescribed
  normal mass flux (F4 needs it for both mean flow and turbulence), or a different formulation (e.g. flux terms through
  a porous-wall condition). Not attempted. Until then F4 is a **blocked R11 item** for SU2.

## What this means for the benchmark (for the owner, through the parent)
- F6 (compressible) has a working driving path (b), subject to the constant-mass-flow outer loop and the pipe/3-D checks.
- F3 spanwise rotation (a) and F4 transpiration (c) have **no working SU2 path in vanilla 8.5.0**: each needs a source
  patch, a gated choice of how to handle it, or an R11 exception recorded openly. The design already says a failed smoke
  is reported to the owner as a blocked R11 item and is not replaced silently.
- The other F3 flows (axially rotating pipe, curved channel) and F5, F8 are not covered by these three smokes.

## Deviations recorded (design section 18, A2.7)
- **Order.** The smokes ran before the row-list gate, against section 9's order. Smoke (c) also ran S-A and SST on a
  transpiration slab (nu = 0.001, v0 = 0.05). Those numbers are unused and are not scored.
- **Smoke (a) criterion.** The criterion written beforehand was "drag independent of x0", and it **passed**: U_b 6.62625
  (x0 = 0) against 6.62671 (x0 = L/2). The FAIL verdict rests on a check added afterwards: U_b 6.626 against the exact
  3.333 of the rotation-free channel, with the wall velocity +-1 in the solved frame (a channel at rest in the rotating frame
  has 0). The verdict stands on that physics; the change of criterion is declared here.
