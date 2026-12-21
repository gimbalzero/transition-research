# SU2 feasibility notes: axially rotating pipe and curved channel (F3)

Notes only: no patch, no run on a row, no number used anywhere. Each of the two needs its own gate before any run
(design A2.3). SU2 is 8.5.0 with patches 0001-0005 (`tools/su2_patches/`); source reading of the build tree, not a run,
unless a line says "run".

## (a) Axially rotating pipe (rows `rotating_pipe.lambda.*`, Xiao et al. 2024, N = Omega R / u_b)

**Does SU2's axisymmetric option carry swirl? No.** `AXISYMMETRIC= YES` is a 2-D (x, r) formulation with two velocity
components. The axisymmetric source terms (`CSourceAxisymmetric_Flow`, the inc/compressible solver loops, and patch
0003's k-omega terms) have no azimuthal momentum equation, no W variable and no centrifugal term rho W^2 / r. A grep of
`SU2_CFD/` for "swirl" finds only the compressible Giles boundary-condition code. A swirl W(r) cannot be represented in
the 2-D axisymmetric mode, and adding it is not a trivial patch (one more transported momentum component, the
-rho u_r W / r convective term, the viscous term -mu W / r^2, and the matching turbulence-model terms).

**Route that needs no source patch (to be smoke-tested, not yet run): the 3-D wedge the F1 pipe already uses.**
- Geometry: the B1D 3-D pipe grid, a 5 degree wedge with 4 azimuthal cells, rotational-periodic side faces, streamwise
  periodic inlet/outlet (`KIND_STREAMWISE_PERIODIC` works in 3-D; it is the axisymmetric mode that forbids it).
- Rotation: the pipe wall itself rotates in an inertial frame with a fixed axis. SU2's moving-wall condition
  (`MARKER_MOVING`, `SURFACE_MOVEMENT= MOVING_WALL`, `SURFACE_ROTATION_RATE= (Omega, 0, 0)`, `MOTION_ORIGIN` on the axis)
  gives the wall node the velocity Omega x r. That is the correct physical condition here, so **neither the absolute-
  velocity rotating-frame formulation (smoke (a) failure) nor patch 0004 is involved**. Nothing is rotated except the wall.
- Exact laminar check available for the smoke: with the wall rotating at Omega, steady fully developed laminar flow is
  W = Omega r (rigid rotation, the viscous azimuthal balance W'' + W'/r - W/r^2 = 0 with W(R) = Omega R) and the axial
  Hagen-Poiseuille profile unchanged; the radial pressure gradient is rho W^2 / r.
- What is missing or unverified: (1) that SU2's rotational periodicity transforms the full velocity vector so that W
  survives the 5 degree periodic pair (the F1 pipe has W = 0 and does not test it); (2) that the 3-D incompressible solver
  holds the radial-equilibrium pressure at 4 azimuthal cells (centrifugal pressure gradient on a vertex-based dual mesh
  with prism cells at the axis); (3) the constant-flow-rate controller in the wedge (periodic MASSFLOW mode needs
  translation periodicity only, which the wedge has); (4) 3-D turbulent cost; (5) the extraction: lambda from the axial wall
  shear, which must exclude the azimuthal component, and the row's own definition (Xiao et al. file column 12).
- Physics note, not a blocker: an eddy-viscosity model with a strain- or vorticity-based production term sees W only through
  the strain rate in the (r, theta) plane, and the swirl produces no Coriolis-type term for it. The expected result is a weak
  dependence of lambda on N, against the DNS reduction. That is a modelling outcome, not a setup problem.
- Gate: its own (A2.3) before any model runs. Smoke first: laminar wedge with rotating wall against W = Omega r.

## (b) Curved channel (rows `curved_channel.Cf_*`, R_c / H = 10, Re_b 87000, constant flow rate)

**Setup in SU2.** A 2-D annular sector (r, theta) with inner and outer no-slip walls at radii R_c and R_c + H, and a
rotational-periodic pair at theta = 0 and theta = Delta (a few degrees up to the full 90 degrees; the flow is
homogeneous in theta). Incompressible, 2-D, `MARKER_PERIODIC` with a rotation about z. The rows' Dean cells and
spanwise structure are outside a 2-D model and the reference averages over them (rows.json note).

**What is missing.**
1. **The driver.** `KIND_STREAMWISE_PERIODIC` (pressure drop or mass flow) is built on a translation vector and needs
   a translational periodic pair; with a rotational pair it has no direction to push along, and `BODY_FORCE_VECTOR` is a
   fixed Cartesian vector, which is not azimuthal on a curved domain. The needed driver is an azimuthal force per volume
   f_theta = G / r e_theta (constant pressure gradient per unit angle; this is what balances the wall shear in a
   curved channel with the geometry's 1/r metric), plus an outer controller on G for the constant flow rate (a secant on
   the bulk velocity, as the compressible smoke (b) already needs). A small patch in the style of 0004 (one source loop,
   rows R_i = -Vol f_i) would do it; it is not written here and needs its own gate.
2. Verification: laminar exact solution for the check, u_theta = A r + B / r + C r ln r (A, B from the walls, C from the
   forcing G); order of accuracy on three grids, as for patches 0004 and 0005.
3. **Curvature in the model.** With no curvature correction (SA-R, SST-RC, the Hellsten-type corrections, none of
   which is the model as published) the eddy-viscosity references see no stabilising or destabilising curvature effect
   on the Reynolds stresses. An S-A rotation correction in the SU2 sense uses the vorticity of the solved velocity field;
   in an inertial frame with a curved geometry it carries no frame term. Expect the reference columns to miss the
   convex/concave asymmetry of C_f; that is a result about the models, not a setup defect.
4. Wall distance and meshing are ordinary (annular sector, no new marker type).

Gate: its own (A2.3). Order of work if approved: the azimuthal driver patch, the laminar exact check, the controller,
then the gate.
