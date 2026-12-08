# Nose-region receptivity: design and interface (2026-12-07)

## Why

The HLNS results show that the absolute receptivity is decided within the first few millimetres of the cone. Two results depend on that region:

- **The planar check against the Rn = 0.5 mm DNS.** We are 3.6–3.9× high with a sharp tip, and a partial bluntness model does not fix it reliably.
- **The oblique-noise coefficient.** It is set entirely by the start-up of the forcing at the tip. Distributed receptivity downstream is below about 1e-3 of planar.

So the mean flow, the shock shape and the receptivity have to be computed together from the nose. See `reports/Oblique noise receptivity plan.md`, "Bluntness and tip follow-up".

## Plan

Two modules, built in parallel against the interface below, then integrated.

**A. Steady Navier–Stokes mean flow of a spherically blunted cone** (`src/hyptran/nose_flow.py`). It is axisymmetric, shock capturing, and runs from upstream of the bow shock to at least 60 mm of surface length.
- **Gas:** calorically perfect nitrogen, `hyptran.gas.PerfectGas()` (R = 296.7, γ = 1.4, Pr = 0.71, Keyes viscosity).
- **Wall:** isothermal at 298 K.
- **Free stream (HWT-8):** M = 8.08, p = 448.8 Pa, T = 43.9 K.
- **Cases:** Rn = 0.5 mm (the DNS) and Rn = 0.05 mm (the experiment).

**B. Curvilinear HLNS** (`src/hyptran/hlns_curv.py`). It runs in body-fitted orthogonal coordinates around the sphere-cone, from the nose, with:
- a variable mean pressure;
- a top boundary that follows the bow shock;
- shock fitting: linearised Rankine–Hugoniot conditions with an unknown shock displacement Z(s), driven by the incident free-stream wave.

## Coordinates

- **s:** arc length along the wall, measured from the stagnation point.
- **n:** distance normal to the wall.
- **Wall shape:** a sphere of radius Rn from s = 0 to the tangency point s_t = Rn (π/2 − θc), then a cone of half angle θc = 7°.
- **Wall quantities:**
  - θ_w(s): the inclination of the wall tangent to the axis. It is π/2 at s = 0, falls linearly to θc at s_t, then stays at θc.
  - κ(s) = −dθ_w/ds: the wall curvature, 1/Rn on the sphere and 0 on the cone. Sign convention: a convex wall has κ > 0.
  - r_w(s): the wall radius from the axis.
  - x_w(s): the axial position, measured from the nose tip.
- **A point (s, n):**
  - axial a = x_w(s) − n sin θ_w(s);
  - radius R = r_w(s) + n cos θ_w(s).
  - Metric factors: h_s = 1 + κ(s) n and h_n = 1. The azimuthal scale factor is R.
- **Velocity components:** u along e_s, v along e_n, w azimuthal.

Lengths are in units of l0 = 1 mm unless stated. Velocities are scaled by U_ref, temperature by T_ref, density by ρ_ref, viscosity by μ(T_ref), and pressure by ρ_ref U_ref². The reference state is `hyptran.taylor_maccoll.cone_edge(...)` of the sharp cone, the same as `pse.ConeMeanFlow`, so Re = U_ref l0 / ν_ref.

## Mean-flow interface (A provides, B consumes)

A mean-flow object `mf` with:

- `mf.l0`, `mf.edge` (the ConeEdge reference state), `mf.profile.gas` (a PerfectGas), `mf.profile.Me` (= edge Mach number), `mf.Re`.
- `mf.geometry`: an object with vectorised methods `kappa(s)`, `theta_w(s)`, `r_w(s)` and `x_w(s)` (s in l0 units), plus attributes `Rn`, `s_t` and `half_angle_deg`.
- `mf.fields(s, n)`: s is a scalar and n an array, both in l0 units. Returns a dict of arrays (nondimensional):
  - U, V, T, P;
  - their derivatives with suffixes `_x` (∂/∂s), `_y` (∂/∂n), `_xx`, `_xy`, `_yy` for U, V and T, and `_x`, `_y` for P;
  - M0, MT, MTT: μ, dμ/dT and d²μ/dT², nondimensional as in `pse.ConeMeanFlow.fields`.

  Derivatives are partials in the (s, n) coordinates at fixed n or s, not physical-gradient components.
- `mf.shock(s)`: returns `(n_s, dn_s_ds)`, the normal distance of the bow shock's upstream edge from the wall and its slope, in l0 units.
- `mf.freestream`: a dict with M1, p1, T1 and U1.

For testing B before A exists, B writes an adapter `ConeSimilarityCurv(pse.ConeMeanFlow, Rn=0)` with κ = 0, θ_w = θc, s = x, P constant = 1/(γM²), P derivatives 0, and the conical shock n_s = s tan(β − θc).

## Validation targets

**A (mean flow)**
- **Bow shock:** standoff and shape match Billig's (1967) correlation within about 10%.
- **Stagnation point:** stagnation pressure matches the Rayleigh pitot value within 1%; stagnation heat flux matches Fay–Riddell within about 10–15%.
- **Downstream:** the surface pressure tends to the Taylor–Maccoll value. For Rn = 0.05 mm at s ≈ 50 mm, the boundary-layer U and T profiles match `boundary_layer.similarity_profile` within a few per cent.
- **Convergence:** results converge with grid refinement.

**B (curvilinear HLNS)**
- **Sharp-cone limit:** with the `ConeSimilarityCurv` adapter and Rn = 0, the operator reduces exactly to `hlns.operator_coefficients` and the existing results (`tests/test_hlns.py`). The unforced N-factor matches the PSE to 0.05.
- **Shock fitting:** in uniform flow behind a plane oblique shock, with no wall influence, the solution reproduces `shock_transmission.transmit` and `transmit3d`.
- **Curvature terms:** the sphere-region terms pass a manufactured-solution check (insert a known q(s, n), compute the residual symbolically and numerically, and compare).

## Status after integration (2026-12-07)

**Module A** (`nose_flow.py`, tests `tests/test_nose_flow.py`, report `validation/nose_flow_check.py`).
- **Rn = 0.5 mm:** passes every target. Standoff is 1.01× Billig, stagnation pressure 0.999× pitot, heat flux 1.08× Fay–Riddell. Grid changes are below 0.25%.
- **Rn = 0.05 mm:** passes the pitot and boundary-layer targets. At s = 50 mm, U is within 1.4% and T within 1.9% of similarity.
  - The stagnation standoff is 1.45× Billig. Re_Rn = 608 is below Billig's data, and the shock is physically thick there, a viscous shock layer.
  - The heat flux is 1.16× Fay–Riddell.
- **Long domains:** both cases have been solved to s = 250 mm (files `nose_flow_Rn*_long.npz`, 462 × 160 cells, about 25 min each). At 200–240 mm the boundary layer matches sharp-cone similarity to 0.3%.

**Integration A + B.** Three defects appeared only when module B ran on the NS mean flow. Each is fixed and covered by a test.
1. **s-discretisation.** The original second-order backward differences for every s-derivative march upstream-running acoustic content. The solution grows like e^{7 s/mm} once ds is below about 0.15 mm, on the sharp cone as well. This is the PSE minimum-step instability.
   - `scheme="split"` applies characteristic splitting to the s-convective term. The part on downstream-running characteristics (eigenvalues of Mt⁻¹Mx above 0) takes backward differences; the upstream-running part takes forward differences. The elimination becomes block-pentadiagonal.
   - The split scheme is stable at any ds and agrees with the old scheme where that one is stable.
2. **Top characteristic row.** The outgoing characteristic relation at the shock was built from the full row, including the viscous ∂²/∂n² terms, which scale like N⁴/(g² Re). For the thin nose shock layer these dominate at N ≥ 100 and create a spurious layer at the top. The result changed by orders of magnitude with N.
   - `top_inviscid=True` builds the relation from the Euler operator.
   - At 30 kHz the stagnation-point response is then 45.2 per unit incident pressure for N = 60, 100 and 140. The quasi-steady value is (1 − 2/(γM) − (γ−1)/γ)·p02/p1 = 45.4. Along the sphere the response follows 0.54·p_w/p∞. On the cone at 20–60 mm the 30 kHz response is 1.85–1.93, against the Taylor–Maccoll quasi-steady value of 1.95 (`nose_hlns.py quasisteady`).
3. **Shock position.** The captured shock spans about 10 cells at the stagnation point and 4–7 cells on the cone.
   - `NoseMeanFlow.shock(s, "down")` detects the downstream edge on each column (median-filtered, clipped to 3–12 cells, smoothed).
   - The HLNS domain top sits at that edge through a callable `top_offset`.
   - The jump conditions use the angle and position of the shock centre, `shock(s, "mid")`.
   - **Rn = 0.05 mm.** The viscous shock is about as thick as the stagnation layer: the smeared shock takes up to 40% of the standoff. A 12-cell clip put the domain top inside the shock, where all characteristic speeds are negative and the top relation cannot be formed. The clip is now 60 cells for s < 3 Rn and 12 cells downstream. This treats the shock as a sharp Rankine–Hugoniot jump at its centre and the smeared region as part of the inviscid field outside the domain. The approximation is weakest within a few nose radii of the stagnation point.

The driver is `validation/nose_hlns.py` (modes `check`, `dns`, `oblique <Rn>`).
