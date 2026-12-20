# Benchmark v8, step 1: the wall rows in SU2 for the two reference columns (plan, frozen before any run)

Engineering session, branch `claude/v8-su2-wall-rows`, 2026-12-19. Owner-approved goal (2026-12-19): begin benchmark v8
by re-setting the wall rows (the parallel, 1-D-on-average rows) in SU2, the solver of record (R11), for the two
reference columns: Spalart-Allmaras and Wilcox k-ω 2006 (patch `tools/su2_patches/0002`). This is a **cross-check, not
a re-scoring**: every SU2 number is compared with today's in-house number for the same model on the same row. No band,
no target, no scorer row and no vault is touched. The scoreboard keeps the in-house v7 reading until a later versioned
event switches a family (su2_source_build.md section 5, "Order", item 6).

This file was committed before the first SU2 run of this plan. Changes after that are listed at the end under
"Deviations", with the reason, and never silently.

## 1. Rows

| family | rows (scorer keys `par:*`, `kkh:*`, `zpg:*`) | in-house path today (scorecard.py) |
|---|---|---|
| channel | Re_τ 186, 550, 934, 2000, 4179 | S-A `sa.solve`; k-ω `komega.solve(model="2006")` |
| pipe | Re_τ 496, 1132, 1972, 3027, 6008, 12055 | same |
| open channel | Re_τ 181, 541, 994, 1996, 3009, 6010 | same (geometry `open_channel`, symmetry at y = δ) |
| plane Couette | Re_τ 170, 258, 509, 989, 1033, 1975 | same (τ = 1, half domain, symmetric ν_t) |
| Couette-Poiseuille (KKH) | CP1, CP2, CP3 (fixed and moving wall) | k-ω `sigma.parallel_komega` (two walls); **S-A has no in-house path** |
| ZPG boundary layer | Re_θ 1007 ... 4061 (9 stations) | S-A `bl.march(closure="sa")`; k-ω `sigma.march(closure="komega")`, both from the Schlatter-Örlü inflow at Re_θ 677 |

That is 26 parallel rows (23 + 3 KKH) and 9 boundary-layer stations per model.

## 2. Models in SU2

- **S-A:** `KIND_TURB_MODEL= SA`, `SA_OPTIONS= NONE` (SA-noft2). The in-house `sa.py` has no trip terms and no f_t2, so
  noft2 is the matching form. Known difference in form (declared now): `sa.py` clips S̃ at 0.3 |S|; SU2's S-A uses
  its own S̃ safeguard (TMR note 1(c) style). Both are near-wall-only modifications.
- **k-ω 2006:** `KIND_TURB_MODEL= KW2006`, `KW2006_KLIM= NO` (the official model; klim was only for the TMR plate).
  Known differences (declared now):
  1. SU2 applies the stress limiter ω̂ = max(ω, (7/8)√(2S̄:S̄/β*)) in ν_t; `komega.solve` (single-wall rows) has none
     (solver audit 2026-12-17), while `sigma.parallel_komega` (KKH) and `sigma.march` (ZPG) have it. In an
     equilibrium log layer the limiter is inactive (there S = √β* ω, so (7/8) S/√β* = 0.875 ω < ω), so the expected effect on
     the wall rows is small; any gap on the single-wall rows that the KKH/ZPG rows do not show points to it.
  2. Wall ω: SU2 sets ω = 60 ν/(β₀ d₁²) at the wall node; the in-house solvers set ω = 6ν/(β₀ y₁²) at the first node
     off the wall (and at the wall). Both are Wilcox's smooth-wall asymptote; they differ in where it is imposed.
- Numerics as the TMR runs: FDS + MUSCL (no limiter) for the mean flow, first-order upwind for the turbulence,
  weighted least squares gradients, implicit Euler with fixed CFL, serial build `/opt/su2/patched-haswell`
  (0001 + 0002, `CPU_ARCH=haswell`, rebuilt this session with `tools/su2_build_source.sh`).
- Solver: `INC_RANS`, `INC_NONDIM= DIMENSIONAL`, ρ = 1, constant μ, no energy equation.

## 3. Set-up per row (units: ρ = 1, length h, friction velocity u_τ = 1 where the forcing fixes it)

h is the channel half-height, the open-channel depth, the pipe radius, the Couette half-gap.

| row | domain and boundaries | forcing | read-out |
|---|---|---|---|
| channel | 0 ≤ y ≤ 2h, no-slip walls at y = 0 and 2h; x periodic (`MARKER_PERIODIC`, translation L) | `KIND_STREAMWISE_PERIODIC= PRESSURE_DROP`, Δp = L (dp/dx = -τ_w/h with τ_w = 1); ν = 1/Re_τ | U_b = Q/(2h·width); Re_τ is exact by the momentum balance (checked: area-averaged wall shear printed) |
| open channel | 0 ≤ y ≤ h, wall at 0, `MARKER_SYM` at h | Δp = L | U_b = Q/h |
| pipe | 3-D wedge sector of angle 5°, one cell in azimuth, axis edge of prisms, `MARKER_SYM` on both cut planes; x periodic | Δp = 2L (dp/dx = -2τ_w/R) | U_b = Q/(sector area) |
| plane Couette | 0 ≤ y ≤ 2h, lower wall fixed, upper wall moving at U_w = 2 U_c,in-house (u_τ units) (`MARKER_MOVING`, `SURFACE_MOVEMENT= MOVING_WALL`); x periodic, no pressure drop | U_w; ν = 1/Re_τ | τ_w (both walls), U_c+ = (U_w/2)/√τ_w and Re_τ,SU2 = √τ_w/ν; the in-house solver is re-run at Re_τ,SU2 so the comparison is at matched Re_τ |
| KKH CPn | 0 ≤ y ≤ 2 (half-height 1, the in-house `y = 1 - cos(πs)` domain), lower wall fixed, upper wall at U_w = 1 | ν = 1/Re, Δp = a·L (dτ/dy = -a, as `scorecard._job` kkh) | R_f = √τ_fixed·Re, R_m = √|τ_moving|·Re |
| ZPG BL | 2-D plate: inlet plane at the Re_θ 677 station, x to past Re_θ 4100 (length about 2.2·10⁶ ν/U_e), height 2·10⁵ ν/U_e (the in-house `bl.make_grid` height); inlet = the in-house march's own inflow state (u from the DNS, ν̃ from the in-house S-A inflow; k, ω from the in-house k-ω march's first station) via `SPECIFIED_INLET_PROFILE`; no-slip wall; pressure outlet p = 0; `MARKER_FAR` on top | U_e = 1, ν = 1 (lengths in ν/U_e) | C_f(x) = 2τ_w/U_e², Re_θ(x) = ∫(u/U_e)(1-u/U_e)dy/ν to the height where vorticity falls below 10⁻³ of its wall value, with U_e the local velocity there; C_f interpolated at the 9 scored Re_θ |

Periodic slab length L = 0.1h (2-D: 4 cells in x). Turbulence free-stream values only initialise the periodic flows
(no inflow); they are recorded in each cfg.

### 1-D, 2-D and 3-D (R11)
- **1-D:** the in-house solver of the same model (the row's reference today). SU2 has no 1-D mode.
- **2-D:** the periodic slab above (planar rows); the plate (ZPG). Pipe: **no 2-D SU2 run is possible** for this
  plan's models: SU2 refuses streamwise periodicity with `AXISYMMETRIC= YES`, and patch 0002 refuses `AXISYMMETRIC`
  for KW2006. The pipe's SU2 number is the 3-D wedge.
- **3-D:** planar slabs and the plate extruded spanwise, 4 cells, width = 0.1h (slabs) or 4 inlet-δ99 cells
  (plate), with a spanwise periodic pair (`MARKER_PERIODIC`, translation in z); if SU2 refuses two periodic pairs
  together with streamwise periodicity, symmetry planes on both sides instead (recorded as a deviation). The pipe
  wedge is 3-D by construction.

### Grids
Wall-normal nodes geometric from the wall, first cell y₁⁺ = 0.5 (coarse, "G1") and 0.25 (fine, "G2"); G2 halves
every G1 cell, so the pair is nested. Cells per wall-to-centre half: G1 96, G2 192 (Re_τ ≤ 2000: G1 64, G2 128).
The plate: G1 = 192 × 96 cells (x × y, x stretched near the inlet), G2 = 384 × 192.
3-D runs use G1 only (their check is against the 2-D run on the same plane grid, at roundoff).

## 4. Convergence and stop
- Each SU2 run is chunked (1000 iterations per chunk, restart kept) and stops when rms[P] has fallen 10 orders
  below its peak, or the read-out (U_b, τ_w, or C_f at the last scored station) changes by less than 1e-7 relative
  over a chunk; a run that reaches its iteration cap without either is marked `*` and its number is not used.
- **Two resolutions:** G1 and G2 must agree within 2% (project rule); the reported SU2 number is G2's.

## 5. Comparison (cross-check, not scoring) and its verdicts, frozen here
Quantity per row: the drag the scorer uses, i.e. C_f from U_b (channel, open channel: C_f = 2/U_b⁺²; pipe 8/U_b⁺²),
U_c (Couette: 2/U_c⁺²), R_f and R_m (KKH), and C_f at each Re_θ (ZPG). For each row and model:

  d = X_SU2,G2 / X_in-house − 1   (for C_f-type quantities; for KKH, Re_τ ratios)

- in-house X is recomputed by `tools/v8_inhouse_wall.py` with the scorecard's own call (primary grid, n = 400,
  y₁⁺ = 0.05) and its refined grid (R106: n = 799, y₁⁺ = 0.025); the committed `validation/turbmom_scorecard_k.log`
  cell (drag error % against DNS) must be reproduced to its printed digit, which ties the reference to today's
  scoreboard.
- Verdict per row and model: **AGREE** |d| ≤ 0.5% (the referee level of su2_tmr_flatplate.md); **CLOSE** 0.5% < |d| ≤
  2%; **DIFFER** |d| > 2%. A DIFFER is reported with the profile difference (U⁺(y⁺) at matched y⁺) and a named cause
  from section 2, or "unexplained"; nothing is tuned to remove it.
- **2-D = 3-D:** z-averaged 3-D read-out equals the 2-D one to 1e-6 relative, and the spanwise non-uniformity
  max|u − ū_z|/u_τ < 1e-8 (su2_source_build.md section 5). A failure stops that family's 3-D column.
- The SU2 number's drag error against DNS is printed beside the in-house one, labelled "SU2 cross-check, not scored".

## 6. Pipeline (the su2_tmr_flatplate pattern)
- `tools/su2_mesh_wall.py`: slab, extrusion, wedge and plate meshes (numpy only, written in SU2 native format).
- `tools/su2_wall_run.py --row ROW --model sa|kw06 --dim 2|3 --grid G1|G2`: writes the cfg, runs SU2 in chunks from its
  last restart (safe under `tools/run_resumable.sh`), and on finishing writes
  `reports/turbmom_ops/v8/su2_wall/<model>_<row>_<dim>d_<grid>.csv` (summary), `..._track.csv` (per chunk) and
  `..._prof.csv` (wall-normal profile, every 4th node).
- `tools/v8_inhouse_wall.py`: the in-house reference values, written to `reports/turbmom_ops/v8/su2_wall/inhouse.csv`.
- `validation/turbmom_v8_su2_wall.py` reads only those committed files (CI has no SU2) and prints the table of
  section 5; `validation/turbmom_v8_su2_wall.log` is what `tools/verify_logs.py` reproduces.
- Every launch goes through `tools/run_resumable.sh`; the batch driver `tools/su2_wall_all.sh` calls it per run.

## 7. Order and budget
The container has 1 core. Order: parallel rows 2-D G1 then G2 (S-A, then k-ω), 3-D G1, then KKH, then ZPG (2-D G1,
G2, 3-D G1). Estimated: parallel rows about 1-3 min each (about 150 runs), the plate about 20 min (G1) and 2 h (G2)
per model, its 3-D G1 about 1.5 h per model. If the budget runs out, the 3-D column is cut to one row per family per
model first, and the cut is stated.

## Deviations
Found in smoke runs on channel Re_τ 550 (G1, in the scratch directory, before the batch; none of these numbers is
used), and fixed before the batch was launched:
1. **Slab length L = 1 (not 0.1h), width W = 1 in 3-D.** With L = 0.1 the 4 streamwise cells cap the local time
   step and the bulk-velocity mode converged at about 0.08 decades per 1000 iterations; with L = 1 it is about 0.5.
   A 1-D-on-average flow does not depend on L.
2. **CFL 1000** (fixed), chosen from 50/200/1000/10000 trials on that smoke case by convergence rate only.
3. **3-D spanwise sides are symmetry planes**, the fallback declared in section 3: SU2 8.5.0 diverges at its first
   iteration with a second periodic pair (z) next to the streamwise-periodic pair (x).
4. **Pipe wedge angle 1° (not 5°).** The wedge's wall is a flat chord; at 5° the area/perimeter ratio is off by
   cos(2.5°) - 1 = -0.1 %, at 1° by -4e-5, which is below every level used here. Δp = 2L is kept.
5. **Wall shear read-out.** SU2's surface `Skin_Friction_Coefficient_x` is τ_w/(½ρU_init²) (the initial velocity is
   its reference even with `INC_NONDIM= DIMENSIONAL`); the driver multiplies back. On the channel the surface value
   converges to 0.99955 (G1) where the momentum balance fixes the integrated shear at exactly 1: the surface value is
   a wall-gradient estimate with a 0.05 % bias on G1. U_b rows are unaffected; Couette and KKH read τ_w this way, so
   their G1/G2 pair shows this bias shrinking.
6. **3-D runs cost about 15 times a 2-D run** (50 s against 3-4 s per 1000 iterations on G1). On this 1-core
   container the 3-D column is cut, as section 7 allows, to one row per family per model (channel 550, open
   channel 541, Couette 509, KKH CP1; the pipe is 3-D in every row), decided before any 3-D result was seen.
7. **Stop test S2** reads U_b (channel, open channel, pipe) or the lower-wall τ_w (Couette, KKH); the iteration cap is
   60000.
8. **Plate length 3·10⁶ (not 2.2·10⁶).** A G1 S-A smoke run (scratch, not used) ended at Re_θ 3728 when stopped
   too early; the longer plate keeps Re_θ 4061 inside the domain with margin whatever the model's growth rate.
9. **Plate stop test: S2 only, on the whole C_f(x) curve** (max relative change over a chunk < 1e-7, and the domain
   reaching past Re_θ 4061). The plate starts from a non-equilibrium field (inflow profile stretched with the in-house
   θ(x)), whose first residual is not a peak to count 10 orders from: S1 fired after one chunk in the smoke run.
10. **Plate G2 starts from the converged G1 solution**, interpolated onto the nested grid (as the TMR 545 runs did);
   its convergence is tested in the same way.
11. **k-ω ZPG in-house reference is run twice:** from the scorecard's own start ("scorecard", today's scored cell) and
   from the same inflow state given to SU2 ("matched": k = −uv/0.3 + k_∞, ω = k/ν_t,DNS). The cross-check uses
   "matched"; their difference (0.17 % at Re_θ 1007, 0.01 % at 4061) is the inflow-start sensitivity. S-A's inflow
   is the same in both by construction (bl.march's own ν̃ inversion).
