# Porting principle-c1 into SU2 through the USER hook (paper only; no runs)

Engineering note, branch `claude/v8-su2-wall-rows`, 2026-12-20. Task: say how the Principle with the frozen constant
set principle-c1 would be compiled into SU2 8.5.0 through the `KIND_TURB_MODEL= USER_ALGEBRAIC` hook of patch 0001
(su2_source_build.md section 3): what the closure needs from the flow state, which of its pieces are non-local, how
the edge would be obtained, and which rows the port can reach. Nothing here was run. Nothing here is a derivation:
the rule's 2-D/3-D form is not judged (requirements R11, D39), and section 5 says what that blocks.

Sources read: `src/turbmom/sigma.py` (`length`, `edges`, `parallel`, `march.geometry`, `CONST`),
`src/turbmom/principle.py`, `reports/turbmom_ops/constants/principle.json` and
`constants/calibration/principle-c1.md`, su2_source_build.md sections 3-5, solver_audit/su2_kw06.md, and the wall-row
runs of this session (plan.md).

## 1. The closure as scored today (principle-c1)

ν_t = l² |S|, with

  l = D · κ · min( d_w τ̂^p r_w^q ,  H(b₋, b₊) r_b^q ),   D = 1 − exp(−d_w⁺ τ̂^{1/2} / A),   H(a, b) = ab/(a + b)

and the frozen set κ = 0.401, A = 25.2, p = 0.639, q = 0.352, c = 1.118 (`sigma.CONST`; registry
`constants/principle.json`, calibration rows in `calibration/principle-c1.md`). The pieces:

| symbol | meaning (as coded) | parallel rows | marched boundary layer |
|---|---|---|---|
| d_w | distance to the wall that **owns** the point; two walls split at the zero of the forcing-set stress (`sigma.parallel`, "ownership"), not at mid-gap | y or 2h − y | y |
| d_w⁺ | d_w √τ_w / ν with τ_w the **owning wall's** shear | from the solution | from the station's wall shear |
| τ̂ | forcing-set total stress over τ_w: the exact balance (1 − η, r/R, 1, τ_f − a y) in parallel flows; τ_b = τ_w + ∫₀^y (u ∂u/∂x + v ∂u/∂y − U_e dU_e/dx) dy in the march | exact, from the forcing | a wall-normal line integral of the convection |
| r_w, r_b | radius at the eddy over the radius of the owning wall / of the edge (pipe 1 − y/R; planar 1) | pipe only | 1 |
| b₋, b₊ | distances to the turbulent edges below and above; parallel rows have none (H = d_w) | — | b₋ = y, b₊ = Y − y |
| Y (edge) | y_r + c (y₁ − y_r), y₁ = the 1 % point of \|u − U_e\| going out from its maximum, y_r = the wall | — | a profile reading |
| \|S\| | \|du/dy\| | the only shear | the only shear |

The parallel solver also relaxes S by ½ per iteration (`S = 0.5 S + 0.5 Sn`), a numerical choice of the in-house
solver, not part of the rule.

## 2. What the closure needs from SU2's flow state

**Pointwise, already available in the hook's point loop** (su2_source_build.md section 3): density and laminar
viscosity, wall distance `GetWall_Distance`, the velocity gradient `GetGradient_Primitive(iPoint)[1+i][j]` (so the
strain and vorticity magnitudes), the pressure gradient (`GetGradient_Primitive(iPoint)[0]`), coordinates.

**Not pointwise:**
1. **The owning wall's shear τ_w** (for d_w⁺ and τ̂). SU2 computes the wall distance with an ADT search over the wall
   elements. SU2 8.5.0 keeps, per point, the rank, zone, marker and element of the closest wall
   (`CPoint::ClosestWall_Rank/_Zone/_Marker/_Elem`, `Common/include/geometry/dual_grid/CPoint.hpp`, checked in the
   source tree of this build). So τ_w at the nearest wall element is a lookup after the flow solver's wall-shear
   evaluation (lagged one iteration, as μ_t already is). Under MPI the element can sit on another rank, so an
   exchange is needed; route (a) of section 3 avoids it.
2. **Ownership in two-wall flows.** The coded rule splits at the zero of the forcing-set stress. SU2's wall distance
   splits at the equidistant line. They coincide in the symmetric channel and plane Couette, and differ in KKH,
   where the zero-stress line sits at y₀/δ = 1.56, 1.81, 1.97 (scorecard KKH table) instead of 1. Reproducing the
   rule there needs the stress-zero surface, which is non-local (a sign change of a field along a line).
3. **τ̂, the forcing-set stress.** The rule forbids taking it from the solution's own (ν + ν_t)|S| (principle.py
   docstring: ill-posed, ν_t ∼ ν_t^{2p}). In a parallel flow it is τ̂ = 1 + d_w (∂p/∂s)/τ_w for planar walls
   (s along the flow, d_w measured from the owning wall), and with the factor of the transverse curvature for the
   pipe (τ̂ = r/R). Both use only pointwise data plus τ_w and the wall's curvature. In a developing flow it is the
   line integral of the momentum balance from the wall (the march's τ_b), which is non-local.
4. **r_w** needs the transverse radius of curvature of the owning wall (pipe: R). That is wall geometry, computable
   once per mesh and stored per point.
5. **The edge Y** (external flows): a reading of the wall-normal velocity profile (maximum of |u − U_e|, its 1 %
   point, then the factor c about the wall), and U_e itself. This is the most non-local piece.

## 3. How the non-local pieces would be supplied

su2_source_build.md section 4 lists three routes; for this closure:

- **(a) Precompute between SU2 chunks (recommended first).** A driver like `tools/su2_wall_run.py` already runs SU2
  in chunks from its restart. After each chunk, a Python step reads the restart, walks the wall-normal grid lines
  (the meshes of `tools/su2_mesh_wall.py` are structured, so a line is an index range), and computes for every
  point: owning wall and its τ_w, τ̂ (exact forcing in parallel rows; the line integral of the convection in the
  boundary layer), r_w, the edge Y and b₋, b₊. It then writes **one** scalar back: the length l itself, into the
  `Nu_Tilde` column of the restart, the per-point slot the USER hook leaves untransported. The hook's point loop
  then sets μ_t = ρ l² |S| from the current |S|. The edge and τ̂ are lagged by one chunk, as the march lags its edges by
  one station; l is frozen during a chunk while |S| is live. The chunk must be short enough, or l under-relaxed
  between chunks, for the lag not to drive an oscillation. The march needed such a lag for its edges and the parallel
  solver needs relaxation ½ on S. Convergence is reached when l stops changing between chunks; the
  stop test of section 4 of plan.md applies to l as well as to the read-out. No C++ for I/O is needed. The cost is one
  SU2 restart per chunk (seconds on the wall rows).
- **(b) In-solver line walks.** Same quantities computed inside `UserAlgebraic_EddyViscosity` along precomputed
  wall-normal index lines. Works on structured grids. Under MPI a line crosses partitions, so it needs either
  line-aligned partitioning or an all-gather per line. A larger patch, justified only once (a) works.
- **(c) A transported auxiliary field** (e.g. an edge-indicator equation). It changes the rule (a new equation is a
  new closure assumption) and needs a derivation and the judge. Not a port.

**What goes into the patch (C++, a new numbered patch 0003, outside the S-A/SST/KW2006 functions per the lesson of
su2_kw06.md "hiccup 1"):** a constants option `USER_ALGEBRAIC_CONSTANTS= (κ, A, p, q, c)` read in `CConfig` so that
every cfg carries principle-c1 with its version name; a point loop computing μ_t = ρ l² |S| with l read from the
slot; optionally the pointwise parallel-flow l (section 4) so that the wall rows need no precompute at all.
Identity check: S-A, SST and KW2006 byte-identical to the 0001+0002 build (the K1 check of su2_kw06.md).

## 4. Which rows are reachable

| row family | non-local pieces needed | reachable with | note |
|---|---|---|---|
| channel, open channel, plane Couette | owning-wall τ_w (nearest wall = owner: the stress zero is at mid-gap or absent); τ̂ = 1 + d_w ∂p/∂s / τ_w is exact | pointwise + nearest-wall τ_w (or route a) | the cheapest first port: 17 rows, the same periodic slabs and grids as this session's runs |
| pipe | the above + r_w = 1 − d_w/R and the curvature factor in τ̂ | pointwise + wall curvature stored per point (or route a) | 1° wedge of plan.md |
| KKH (Couette-Poiseuille) | ownership at the stress zero, not at mid-gap | route (a) only | the fixed-wall rows are principle-c1's never-seen rows (calibration doc), so they matter |
| ZPG boundary layer | τ̂ as a line integral of the convection; the edge Y (1 % point, c); b₋, b₊ | route (a), or (b) | the march takes the edge from the previous station; in SU2 the lag is in iterations, not in x |
| APG boundary layers | as ZPG, plus the imposed U_e(x) top boundary (su2_source_build.md section 5) | route (a) after the APG set-up exists | |
| jets, wakes, mixing layers | no wall: dw = ∞; both edges; y_r = the half-velocity point of the two streams | route (a) on lines normal to the stream | the edge reading assumes a single cross-stream direction |
| separated rows | a wall-normal line no longer crosses one boundary layer; the edge and τ̂ as defined are not defined in recirculation | **not reachable** without a 2-D/3-D form of the rule | this is exactly D39 |

## 5. What blocks a port, stated in advance

1. **The rule has no judged 2-D/3-D form (R11, D39).** In every parallel row, and in a thin boundary layer, there is
   only one shear component, so |S| = |du/dy| is unambiguous and route (a) reproduces the coded rule. Elsewhere,
   several choices are open: |S| as √(2S:S) or |Ω|; d_w as the nearest-wall distance or "the owner"; τ̂ as a
   wall-normal line integral or a field equation; the edge read along lines of which direction. Each is a closure
   assumption to be written in a derivation and judged before any number is scored. Until then, a port is a
   reproduction of the 1-D answer on rows where all choices coincide, which is what the R11 requirement "a 2-D or
   3-D run of a flow that is 1-D on average must reproduce the 1-D answer" asks for, and no more.
2. **The cross-check needs SU2 itself to be trusted on the rows first.** This session's runs show S-A and k-ω 2006
   in SU2 against their in-house twins (validation/turbmom_v8_su2_wall.log). The Principle port should be checked
   the same way: SU2 slab against `sigma.parallel` at the 0.5 % level, two grids within 2 %.
3. **The in-house parallel solver's grid and relaxation are not the SU2 discretisation.** l depends on d_w⁺ through
   D near the wall, so the first-cell y⁺ matters; the same G1/G2 pair as plan.md should be used.
4. **Iteration lag.** μ_t lags one iteration in SU2 as for S-A; under route (a) l also lags one chunk. A
   mixing-length rule in pseudo-time can oscillate (the parallel solver relaxes S by ½); under-relaxing μ_t in the
   point loop is the first remedy (su2_source_build.md section 4 item 5). If that is used, it is recorded as a
   numerical setting.

## 6. Smallest first step (when the coordinator schedules it)

1. Patch 0003: constants option + μ_t = ρ l²|S| from the slot, plus the pointwise parallel-flow l, with the
   identity check.
2. Run the channel Re_τ 550 slab (G1, G2; 2-D and 3-D) with the pointwise l, against `sigma.parallel` (principle)
   at the 0.5 % level.
3. Then route (a) on KKH (ownership) and the ZPG plate (edge, τ̂ integral), each against its in-house twin.

No step changes a scored number; each is a solver cross-check.
