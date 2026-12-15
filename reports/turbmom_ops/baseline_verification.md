# Baseline verification: our S-A and k-ω 2006 against published values

Helper session of the coordinator, branch `claude/baseline-verification`, started from main at d828d76 (2026-12-15).
Task: decide whether the reference columns of the benchmark (S-A 25.9%, k-ω 2006 21.0% under Result 109's reading S;
`validation/turbmom_scorecard_k.log`, `reports/turbmom_results/R109.md`) reflect the models or our implementations,
by running our scorecard code paths on setups for which the models' authors or NASA's Turbulence Modeling Resource
(TMR) published values. No constant, default, benchmark row or scorer is changed here. Options only.

Already verified elsewhere and not redone: S-A in `rans2d.py` on the TMR flat plate (`validation/turbmom_rans2d_flatplate.log`)
and the TMR backward step (R107); k-ω 2006 constants against the TMR page (`prior_art_reports/review10.md`). Neither is
a scorecard code path: the scorecard's boundary layers use `bl.march` (S-A) and `sigma.march` (k-ω).

## 1. Inventory: code paths and published values per benchmark family

Benchmark v4 (`progress_benchmark.json`): 76 rows, four families weighted equally (wall 26, boundary layers 34, free
shear 11, separated 5). Scorecard code paths (`src/turbmom/scorecard.py`, `_job` and `_job_ext`):

| Family / rows | S-A path | k-ω 2006 path | Published value for this model found? |
|---|---|---|---|
| channel Re_tau 186-4179 (5) | `sa.solve` (1-D, half channel) | `komega.solve(model="2006")` (1-D; no stress limiter in this solver) | Only at Re_tau ≈ 1.06e6: TMR 2DFDC (SA and Wilcox2006-klim, CFL3D). Code path check, not a row match (item V11, V12). |
| pipe Re_tau 496-12055 (6) | `sa.solve` (pipe metric) | `komega.solve` | none found |
| open channel (6) | `sa.solve` | `komega.solve` | none found |
| plane Couette (6) | `sa.solve` (tau = 1) | `komega.solve` | none found |
| Couette-Poiseuille fixed wall (3) | no solver (row fails) | `sigma.parallel_komega` (two walls, limiter) | none found |
| ZPG BL, marched from Re_theta 677, Re_theta 1007-4061 (9) | `bl.march(closure="sa")` from the DNS inflow | `sigma.march(closure="komega")` from the DNS inflow | TMR 2DZP validation, CFL3D C_f(Re_theta) for SA and Wilcox2006-klim-m over Re_theta 3955-14050 / 4000-14360: covers rows Re_theta 3969 and 4061 (V9, V10). Rows below 3955: none. |
| APG BL (Bobke et al. LES cases), x 600-2300 (25) | `bl.march(closure="sa")` | `sigma.march(closure="komega")` | none for these cases. TMR Driver (axisymmetric, separating) and Wilcox 2008 Samuel-Joubert/Stratford are different flows: SETUP DIFFERS, not run. |
| plane jet, self-similar (1) | `sigma.similarity(closure="sa")` | `sigma.similarity(closure="komega")` | yes: S-A Bardina et al. 1997; k-ω Wilcox 2008 (V1, V5) |
| round jet, self-similar (1) | same | same (f_beta) | yes (V2, V6) |
| plane wake, self-similar (1) | same | same | yes, far wake, after a definition conversion (V3, V7) |
| plane wake, marched (1) | `sigma.march(closure="sa")` | `sigma.march(closure="komega")` | far-wake value only; the row measures a developing wake (y_1/2 15-30): compared as a setup check (V3m, V7m) |
| mixing layer r = 0, marched (1) | `sigma.march(closure="sa")` | `sigma.march(closure="komega")` | yes, after a definition conversion (V4, V8) |
| mixing layers r = 0.6, 0.9 (2) | same | same | none found (published values are for r = 0 only) |
| wall jet S and y_m/y_1/2 (2) | no solver (rows fail) | `sigma.march(closure="komega", lower="wall")` | none found |
| ratios S_wake/S_plane, S_round/S_plane (2) | from the similarity rows | same | derived: backed when both members are backed |
| separated (5) | no solver | no solver | not applicable (all rows fail for every column) |

Searched and not found (2026-12-15): published S-A or k-ω 2006 values for pipe, open channel, Couette, Couette-Poiseuille,
wall jet, co-flowing mixing layers, and the Bobke APG cases. TMR's 2D mixing layer (Delville) and axisymmetric jet cases
are full-geometry nozzle flows: SETUP DIFFERS from the self-similar rows, not run.

## 2. Sources (read; numbers transcribed below; PDFs kept only under gitignored `data/sources/`)

- **[B97]** Bardina, J. E., Huang, P. G. & Coakley, T. J. (1997). NASA TM-110446 (NTRS 19970017828), open. Part C,
  self-similar equations (their appendix), freestream N = ν_t/(U_1 x) < 1e-5 (S-A insensitive below it). Tables in
  §7c2 (p. 24), §8c2 (p. 29), §9c2 (p. 33), §10c2 (p. 37). S-A: mixing layer 0.109, plane jet 0.143, round jet
  0.253, far wake 0.339. Code study, fig. 7.4 (p. 25): mixing layer S-A 0.109 (SSE Bardina), 0.109 (INS), 0.107 (SSE
  Coakley); initial-condition table p. 25: 0.108637 (S-A, six figures). Their k-ω is Wilcox 1988, not 2006: not used.
- **[W08]** Wilcox, D. C. (2008). Formulation of the k-ω turbulence model revisited. AIAA J. 46(11), 2823-2838,
  doi:10.2514/1.36541. Table 1 (p. 2826) "New k-ω": far wake 0.326, mixing layer 0.096, plane jet 0.108, round jet
  0.094, radial jet 0.099; Table A1 (p. 2836), 201-point grid: far wake 0.32600, mixing layer 0.09643, plane jet
  0.10740, round jet 0.09388 (GCI 0.05-0.19%). Values are the limit of vanishing freestream ω (δ'_o, nomenclature
  p. 2823; section D). Copy read: a course-page copy (cfd.spb.ru); not a lawful open copy as far as we can tell, so not
  uploaded: register says `wanted`.
- **[TMR-FP]** NASA TMR 2DZP flat plate validation, CFL3D 545x385, M = 0.2, Re = 5e6 per unit length:
  `FlatPlate_validation/sa-cf_cfl3d.dat` (SA, ν̃_∞ = 3ν) and `w06-cf_cfl3d.dat` (Wilcox2006-klim-m, Tu 0.039%,
  ν_t∞ = 0.009ν), C_f against Re_theta. Code spread from the verification case at x = 0.97 (finest grid, CFL3D vs
  FUN3D): SA 0.0081%, W06 0.096%.
- **[TMR-CH]** NASA TMR 2DFDC channel, Re = 80e6 on channel height, M = 0.2, CFL3D 161x513: `ChannelFlow/Validation/
  sa_u_cfl3d.dat`, `sa_plus_cfl3d.dat`, `sa_utau_vs_x_cfl3d.dat` and the `w06_*` files.

Spreading-rate definitions (B97 §7-10, W08 same experimental anchors):
- jets: S = dy_1/2/dx (the scorecard's definition: same quantity).
- mixing layer (single stream, r = 0): S_B = d(Δy)/dx with Δy between the points where (U/U_1)^2 = 0.9 and 0.1. The
  scorecard reads S = 0.5 (1 + r)/(1 - r) d(y_0.9 - y_0.1)/dx on the velocity fraction (U - U_2)/(U_1 - U_2) = 0.9,
  0.1. Converted here on our own final profile: S_B = (dΔy_sc/dx)(Δy_B/Δy_sc), Δ's read on the same profile
  (self-similar, so the ratio is constant).
- far wake: S_B = η_1/2 = y_1/2 / sqrt(x θ) with θ the total momentum thickness (D = ρ U_∞² θ; B97 §10b). The scorecard
  reads S_sc = (U_∞/U_0) dy_1/2/dx. For a self-similar small-deficit wake with f = deficit/max deficit and
  I = ∫_{-∞}^{∞} f dξ (ξ = y/y_1/2): S_sc = S_B² I / 2. Our value converted: S_B = sqrt(2 S_sc / I), I from our own
  profile. Interpretation of W08's wake rate as the same η_1/2 (its measured range 0.320-0.400 contains B97's 0.365):
  stated as an assumption.

## 3. Frozen verification items (committed before any run)

Pass criterion, every item: our value within 2% of the published value (|ours/published - 1| ≤ 2%), since each source
gives one value per model (the TMR code-to-code spreads, ≤ 0.1%, and B97's three-code spread on the mixing layer,
0.107-0.109, are smaller than 2%, so 2% is the operative band; for V4 the band is 2% around the range 0.107-0.109,
i.e. 0.1049-0.1112). AND our own two-resolution check agrees within 2%. Resolution R1 = the scorecard's primary
configuration; R2 = every grid count doubled and step halved. If R1 and R2 differ by more than 2%, the item is
NOT CONVERGED; R4 (×4) is then run as a diagnostic and reported, and the verdict uses the finest pair that agrees.
Verdicts: AGREES / DISAGREES (by how much) / SETUP DIFFERS (what, and whether the scorecard setup is at fault).

| Item | Model, path | Setup (ours) | Published | Pass band |
|---|---|---|---|---|
| V1 | S-A, `sigma.similarity("plane_jet", closure="sa")`, scorecard kw (`_SIM_CARRIED`) | n 1001 / 2001 | 0.143 [B97 §8] | 0.1401-0.1459 |
| V2 | S-A, round jet, same | n 1001 / 2001 | 0.253 [B97 §9] | 0.2479-0.2581 |
| V3 | S-A, plane wake, same, converted to η_1/2 | n 1001 / 2001 | 0.339 [B97 §10] | 0.3322-0.3458 |
| V3m | S-A, marched wake row recipe (`_job` 'wakemarch'), S_sc compared with 0.339 converted by our V3 profile integral | wm_dx 0.01 / 0.005 | 0.339 (far wake) | 2%; a miss with V3 passing = development (SETUP DIFFERS) |
| V4 | S-A, mixing layer r = 0, scorecard 'mix' recipe, converted to S_B | mix_n 801, dx 0.01 / 1601, 0.005 | 0.107-0.109 [B97 §7, fig. 7.4] | 0.1049-0.1112 |
| V5 | k-ω 2006, `sigma.similarity("plane_jet", closure="komega")` | n 1001 / 2001 | 0.10740 [W08 A1] | 0.1053-0.1095 |
| V6 | k-ω 2006, round jet (f_beta) | n 1001 / 2001 | 0.09388 [W08 A1] | 0.0920-0.0958 |
| V7 | k-ω 2006, plane wake, converted to η_1/2 | n 1001 / 2001 | 0.32600 [W08 A1] | 0.3195-0.3325 |
| V7m | k-ω 2006, marched wake row recipe, as V3m | wm_dx 0.01 / 0.005 | 0.326 (far wake) | as V3m |
| V8 | k-ω 2006, mixing layer r = 0, scorecard 'mix' recipe, converted to S_B | as V4 | 0.09643 [W08 A1] | 0.0945-0.0984 |
| V9 | S-A, `bl.march(closure="sa")` from the scorecard ZPG inflow (`_sa_bl_inflow`), zpg_end raised to 14100 | zpg_dx 0.02 / 0.01, bl_n default / doubled | TMR-FP SA C_f at Re_theta 3969, 4061 (benchmark rows) and 6000, 10000, 14000 (path) | 2% each |
| V10 | k-ω 2006, `sigma.march(closure="komega")` from the scorecard ZPG inflow, stop at theta > 14400 | as V9 | TMR-FP W06 C_f at the same Re_theta | 2% each |
| V11 | S-A, `sa.solve("channel", Re_tau)` with Re_tau = 0.5 median(y+/y) of TMR's profile (≈ 1.0604e6) | rans1d.grid n 400 / 800 | TMR-CH SA: U_c/U_b; U_c+, U_b+ with u_tau at x = 500 (the profile's station: u_tau(500) reproduces y+/y / Re to 0.1%); U+ at y+ = 1e2, 1e3, 1e4, 1e5 | 2% each |
| V12 | k-ω 2006, `komega.solve("channel", Re_tau, model="2006")`, Re_tau ≈ 1.0532e6 | as V11 | TMR-CH W06, same quantities | 2% each |

Setup differences known before the runs (stated now, judged after):
- V9/V10: TMR plates start at a sharp leading edge (laminar run, then transition); ours start from the DNS profile at
  Re_theta 677. At Re_theta ≥ 3969 the history difference is expected to be small but is not zero; a miss that shrinks
  with Re_theta is read as history, not as a solver error.
- V11/V12: TMR's channel is spatially developing (C_f still drifts about 0.3% per 50 heights at x = 500) and
  compressible at M = 0.2 (wall ν about 1% above freestream); ours is the fully developed incompressible limit.
  TMR's k-ω includes the stress limiter; `komega.solve` has none (the limiter is inactive in an equilibrium log layer).
- V4/V8: published values are similarity solutions; the scorecard row is marched and fitted over the last half of the
  march (layer width doubling): a self-similar state is assumed reached.
- V8, V7m (k-ω, marched): `sigma.march` sets the freestream ω from ν_t∞ = 1e-3 ν (`nutinf_rel`) with ν = 1e-7, i.e.
  ω_∞ = k_∞/(1e-10): large compared with the layer's own ω. W08's values are for ω_∞ → 0 and W08 §D shows the 2006
  model's free-shear rates fall as ω_∞ grows. If V8/V7m miss, one diagnostic run with `nutinf_rel` raised (existing
  option, ω_∞ smaller) is allowed to attribute the miss; it is reported as a setup diagnostic, never as the row value.

Logs: one script `validation/turbmom_baseline_verification.py` with a committed `.log` that `tools/verify_logs.py`
reproduces; threads pinned to 1.

## 4. Results

(to be filled after the runs)

## 5. Summary

(to be filled)
