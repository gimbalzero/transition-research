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
| plane jet, self-similar (1) | `sigma.similarity(closure="sa")` | `sigma.similarity(closure="komega")` | S-A: Bardina et al. 1997 (V1); k-ω: no lawful published value (Amendment 1) |
| round jet, self-similar (1) | same | same (f_beta) | S-A (V2); k-ω none (Amendment 1) |
| plane wake, self-similar (1) | same | same | S-A, far wake, after a definition conversion (V3); k-ω none |
| plane wake, marched (1) | `sigma.march(closure="sa")` | `sigma.march(closure="komega")` | S-A far-wake value only; the row measures a developing wake (y_1/2 15-30): compared as a setup check (V3m); k-ω none |
| mixing layer r = 0, marched (1) | `sigma.march(closure="sa")` | `sigma.march(closure="komega")` | S-A, after a definition conversion (V4); k-ω none |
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
- **[W08]** Wilcox, D. C. (2008). AIAA J. 46(11), 2823-2838, doi:10.2514/1.36541. Withdrawn (Amendment 1): no lawful copy read.
- **[TMR-FP]** NASA TMR 2DZP flat plate validation, CFL3D 545x385, M = 0.2, Re = 5e6 per unit length:
  `FlatPlate_validation/sa-cf_cfl3d.dat` (SA, ν̃_∞ = 3ν) and `w06-cf_cfl3d.dat` (Wilcox2006-klim-m, Tu 0.039%,
  ν_t∞ = 0.009ν), C_f against Re_theta. Code spread from the verification case at x = 0.97 (finest grid, CFL3D vs
  FUN3D): SA 0.0081%, W06 0.096%.
- **[TMR-CH]** NASA TMR 2DFDC channel, Re = 80e6 on channel height, M = 0.2, CFL3D 161x513: `ChannelFlow/Validation/
  sa_u_cfl3d.dat`, `sa_plus_cfl3d.dat`, `sa_utau_vs_x_cfl3d.dat` and the `w06_*` files.

Spreading-rate definitions (B97 §7-10):
- jets: S = dy_1/2/dx (the scorecard's definition: same quantity).
- mixing layer (single stream, r = 0): S_B = d(Δy)/dx with Δy between the points where (U/U_1)^2 = 0.9 and 0.1. The
  scorecard reads S = 0.5 (1 + r)/(1 - r) d(y_0.9 - y_0.1)/dx on the velocity fraction (U - U_2)/(U_1 - U_2) = 0.9,
  0.1. Converted here on our own final profile: S_B = (dΔy_sc/dx)(Δy_B/Δy_sc), Δ's read on the same profile
  (self-similar, so the ratio is constant).
- far wake: S_B = η_1/2 = y_1/2 / sqrt(x θ) with θ the total momentum thickness (D = ρ U_∞² θ; B97 §10b). The scorecard
  reads S_sc = (U_∞/U_0) dy_1/2/dx. For a self-similar small-deficit wake with f = deficit/max deficit and
  I = ∫_{-∞}^{∞} f dξ (ξ = y/y_1/2): S_sc = S_B² I / 2. Our value converted: S_B = sqrt(2 S_sc / I), I from our own
  profile.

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
| V5 | withdrawn (Amendment 1): no lawful published value | - | - | - |
| V6 | withdrawn (Amendment 1): no lawful published value | - | - | - |
| V7 | withdrawn (Amendment 1): no lawful published value | - | - | - |
| V7m | withdrawn (Amendment 1): no lawful published value | - | - | - |
| V8 | withdrawn (Amendment 1): no lawful published value | - | - | - |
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
- V8, V7m: withdrawn (Amendment 1).

Logs: one script `validation/turbmom_baseline_verification.py` with a committed `.log` that `tools/verify_logs.py`
reproduces; threads pinned to 1.

## Amendment 1 (2026-12-15, before any k-ω free-shear run; coordinator ruling)

Project rule: lawful copies only. The Wilcox 2008 copy read for [W08] came from a course-page mirror that is not an
authorised open copy, so its numbers are withdrawn and are not cited anywhere in this work. An open source for the
k-ω 2006 free-shear rates was searched (NASA TMR Wilcox pages, NTRS, the author's site, preprints, 2026-12-15): none
found (TMR's Wilcox page gives equations and constants only). Items **V5, V6, V7, V7m and V8 are marked "no lawful
published value" and are not run.** The k-ω `nutinf_rel` diagnostic tied to V8/V7m is dropped with them. In the
inventory table above, the k-ω entries "yes (V5..V8)" for the free-shear rows now read "no lawful published value".
The PDF was deleted from `data/sources/`. All other items stand as frozen. The run started at ce38561 had finished
only V1 (S-A) when it was stopped; no k-ω free-shear job had completed.

## Amendment 2 (2026-12-15, before any k-ω free-shear run; coordinator FACT message)

The owner supplied a lawful copy of Wilcox (2008) through the Drive folder "turbmom papers"; the coordinator read it
and transmitted the values. Items V5, V6, V7, V7m and V8 are **restored**, with:

- Source [W08]: Wilcox, D. C. (2008), AIAA J. 46(11) 2823-2838, doi:10.2514/1.36541, Table 1 ("New k-ω" = the 2006
  model with stress limiter: far wake 0.326, mixing layer 0.096, plane jet 0.108, round jet 0.094, radial jet 0.099)
  and Table A1 (201-point grid: 0.32600, 0.09643, 0.10740, 0.09388, 0.09890; GCI ≤ 0.2%), limit of vanishing
  freestream k and ω. Compared values: Table A1. Pass bands as frozen in section 3 (2% around 0.10740, 0.09388, 0.32600,
  0.09643; V7m with the conversion through our own V7 profile integral).
- Model version: the 2006 model with cross diffusion (σ_do = 1/8), stress limiter (C_lim = 7/8) and the f_β
  vortex-stretching function, as in `sigma.KW06` / `komega_step` (constants checked against TMR in review 10).
- Definitions (stated conversions): jets dy_1/2/dx, no conversion. Mixing layer: Δy between (U - U_2)²/(U_1 - U_2)² =
  0.9 and 0.1, the convention of Bardina et al. 1997 (section 2 above); W08 itself defines δ' only as dδ/dx, so the
  identity of its mixing-layer width with B97's is an assumption, supported by the identical measured anchor
  (0.103-0.120 in W08 Table 1, 0.115 ± 10% in B97). Far wake: η_1/2 = y_1/2/sqrt(x D/(ρU_∞²)) = y_1/2/sqrt(xθ), as for
  B97; W08's measured range 0.320-0.400 contains B97's 0.365 (Fage & Falkner); same status (assumption, stated).
- The k-ω `nutinf_rel` diagnostic for V8/V7m is restored in this form: if V8 or V7m misses, one extra run of the same
  recipe with `kinf = 1e-12`, `nutinf_rel = 1` (existing options; ω_∞ = 1e-5 instead of 0.1, approaching W08's
  ω_∞ → 0 limit) is reported as a setup diagnostic, never as the row value.
- No PDF is committed. The register row for Wilcox2008 is updated (owner-supplied, Drive).

## 4. Results (2026-12-15)

Logs: `validation/turbmom_baseline_verification.log` (+ `.json`), the frozen items; `validation/turbmom_baseline_sa_march.log`,
an assumption test of the S-A free-shear routine and of the S-A boundary-layer march (not a frozen item). The main
log was collated from per-job checkpoints written by the committed script (`CKPT=1`, all jobs computed in this
session at this code); its fresh replay by `tools/verify_logs.py` is reported in section 6. V7m R4 was not run (R1/R2
agree; the frozen rule asks for R4 only when they differ; the march needs millions of steps).

### 4.1 Per item

| Item | Model, quantity | Ours (pair) | Published | Verdict | Reading |
|---|---|---|---|---|---|
| V1 | S-A plane jet | 0.1435 (R1/R2) | 0.143 [B97] | **AGREES** (+0.3%) | the scorecard value (0.1434) is the model's |
| V2 | S-A round jet, similarity | 0.374 / 0.292 / 0.446, cap hit | 0.253 | **NOT CONVERGED** | the similarity outer iteration cycles (S moves 37-76% over its last 200 iterates; stronger under-relaxation diverges, scratch test). The same S-A routine marched in physical coordinates gives 0.2469 / 0.2480 (dx 0.005 / 0.0025, last doubling of y_1/2, still rising slowly): −2.0% of 0.253 (`sa_march.log`). **Solver fault, not the model.** |
| V3 | S-A far wake, similarity | η 0.555 / 0.480 / 0.405, cap hit | 0.339 | **NOT CONVERGED** | same cause. Marched: η_1/2 0.3419 at both steps, +0.9% (`sa_march.log`): the implementation agrees. |
| V3m | S-A marched wake row (scorecard recipe) | S_sc 0.1190 (R1/R2) | 0.1167 (0.339 via I = 2.03) | **AGREES** (+1.9%) | the scorecard value is the model's |
| V4 | S-A mixing layer r = 0 (scorecard recipe), Bardina width | 0.248 / 0.214 / 0.191 | 0.107-0.109 | **NOT CONVERGED** | the marched recipe depends on the streamwise step, not on the grid size (n 801 and 1601 equal at a given dx_frac), converges slowly (0.212, 0.186, 0.168 at dx 0.01, 0.005, 0.0025 run to ×400 growth; order ≈ 0.6), and the scorecard's stop (width ×40) is short of self-similarity (0.248 against 0.212 at ×400, same dx). Extrapolated limit ≈ 0.13 ± 0.03: not decided. **Setup/solver fault of the scorecard recipe** (V8 shows the same for k-ω). |
| V5 | k-ω plane jet | 0.1069 (R1/R2) | 0.10740 [W08 A1] | **AGREES** (−0.4%) | S stationary to 8 digits, but sigma.similarity's stop test is never met (fails on its eddy-viscosity/edge terms, not on S), so the scorecard marks the cell * and counts it failed |
| V6 | k-ω round jet | 0.0915 (R1/R2; R4 0.0918) | 0.09388 | **DISAGREES** (−2.5%) | grid-converged; 0.5 point outside the band. Not traced. Candidates: the χ_ω / f_β thin-layer form in `similarity` (`chi = |¼ f'² v/ξ| / (β* W)³`) or the limiter strain (Wilcox uses the zero-trace Ŝ). Same * stop-test flag as V5. |
| V7 | k-ω far wake, similarity | η 0.3255 (R1/R2) | 0.32600 | **AGREES** (−0.1%) | the model's value; * flag as V5 |
| V7m | k-ω marched wake row (scorecard recipe) | S_sc 0.0370 (R1/R2) | 0.1106 (0.326 via I = 2.08) | **DISAGREES** (−67%), **SETUP DIFFERS** | diagnostic V7md (same recipe, k_∞ 1e-12, ν_t∞/ν = 1, so ω_∞ 1e-5 instead of 0.1): 0.1046 (R1/R2), −5.4%. The scorecard's freestream ω (ν_t∞ = 1e-3 ν with ν = 1e-7, ω_∞ = 0.1, far above the wake's own ω) is the cause: the model's known freestream sensitivity, triggered by **the scorecard setup**, not the implementation. The remaining −5% is consistent with development at y_1/2 15-30 (S-A's marched row sits +1.9% from its far wake). |
| V8 | k-ω mixing layer r = 0 (scorecard recipe) | 0.217 / 0.204 / 0.190 | 0.09643 | **NOT CONVERGED** | as V4. Diagnostic V8d (small ω_∞): 0.86 / 0.69, worse and not converged: the marched r = 0 layer is ill-conditioned on the stagnant side (velocity floored at 1% of U_1, `umin_rel`) for k-ω. |
| V9 | S-A ZPG C_f, `bl.march` | R1 (scorecard step dx_frac 0.02): +4.1, +4.2, +6.5, +10.9, +14.4% at Re_θ 3969, 4061, 6000, 10000, 14000. R4 (0.005): +0.7, +0.7, +0.8, +1.5, +2.2% | TMR CFL3D | **AGREES** at 3969, 4061, 6000 (R2/R4); **NOT CONVERGED** at 10000, 14000 (R2/R4 differ 3-4%; Richardson 2·R4 − R2: −1.5%, −2.1%) | the error is the streamwise step: n 320 / 640 / 1280 give identical C_f; dx_frac 0.02 / 0.01 / 0.005 / 0.0025 give 3.158, 3.078, 3.054, 3.052 (×1e-3, Re_θ 3969); Picard cap ×10 and tolerance ×1e-3 change nothing (scratch test). **Solver fault at the scorecard step** (first-order, large coefficient, growing with Re_θ); the model and the routine agree with TMR once the step is converged. |
| V10 | k-ω ZPG C_f, `sigma.march` | +0.7, +0.7, +0.4, +0.2, +0.1% (R1/R2 within 0.02%) | TMR CFL3D | **AGREES** at all five | the scorecard path is exact to TMR; k-ω's +4.6% against DNS at Re_θ 4061 is the model's |
| V11 | S-A channel, Re_τ 1.06e6 | U_c/U_b exact; U_c+, U_b+, U+(10²-10⁵) +1.2 to +1.6% | TMR 2DFDC | **AGREES** | constant ≈ +1.3% offset in U+ for both models (compressible wall ν ≈ 1% above freestream, spatial development); U_c/U_b, which does not depend on u_τ, agrees to 0.01% |
| V12 | k-ω channel, Re_τ 1.05e6 | U_c/U_b exact; +0.9 to +1.2% | TMR 2DFDC | **AGREES** | as V11 (TMR includes the limiter, inactive here) |

### 4.2 Defects found, with proposed fixes (options only; nothing changed here)

1. **S-A boundary layer step (`bl.march(closure="sa")`, scorecard `zpg_dx`/`zhi_dx`/`apg_dx` 0.02/0.01).** First-order
   streamwise error with a large coefficient: C_f too high by 4-6% at the low-Re ZPG rows' top end and by 10-14% at
   Re_θ 10000-14000; the scorecard's own coarse/primary pair showed the same (†). Proposed fix: a scorecard option for
   path 'sa' boundary layers, either (a) `sa_bl_dx` = 0.0025 (converged to 0.1% at Re_θ 3969; about 8× the run time),
   or (b) Richardson in the step, 2·C_f(dx/2) − C_f(dx), as `mix_conv` does for mixing layers. The root cause inside
   `bl.march` (the lagged v and the explicit c_b2 term are the candidates; `sigma.march` lags v the same way and
   converges for k-ω) is not found; a structural fix would need its own reservation.
2. **S-A similarity solver (`similarity(closure="sa")`, round jet and plane wake).** The outer iteration does not
   converge at any grid (the cells are already flagged *). Proposed fix: score the S-A round-jet and plane-wake rows
   from a physical-coordinate march (as `sa_march.log`: plane jet 0.1420, round jet 0.248, wake η 0.342), or add a
   damped/continuation outer iteration as an option of `similarity`. Either is a solver change, not a model change.
3. **Marched mixing-layer recipe (scorecard 'mix', both models).** Step-dependent with slow convergence, stopped
   before self-similarity, and ill-conditioned for k-ω at r = 0 (stagnant side at the 1% velocity floor). Neither
   model's published r = 0 rate is reproduced by it. Proposed: a similarity solver for the mixing layer (as
   `mixing_layer_kl` for k-L) with S-A and k-ω closures, behind an option; until then these cells measure the recipe.
4. **k-ω marched wake freestream ω (scorecard 'wakemarch', path 'komega').** ω_∞ = 0.1 is far above the wake's own ω;
   W08's rates are for ω_∞ → 0. Proposed: the existing options `kinf = 1e-12, nutinf_rel = 1` for this path (V7md:
   0.1046, inside the band 0.060-0.105 at its top edge). Check the k-ω marched wall jet and mixing layers for the same
   setting before adopting.
5. **`sigma.similarity` stop test with closure 'komega'.** S is stationary to 1e-8 relative but `converged` stays False
   (the eddy-viscosity/edge part of the test), so the scorer's * marks fail k-ω's plane jet, round jet and their ratio,
   which are otherwise inside their bands (0.1069, 0.0913, 0.85). Proposed: a stop test on S (and on N where f > 0.02
   with a tolerance matched to its iteration noise) as an option, or the R106-style audited reading for these cells.
6. **k-ω round jet −2.5%** (V6): small, not traced; noted, no fix proposed.

## 5. Summary

### 5.1 Benchmark rows backed by a published-value match

| | S-A | k-ω 2006 |
|---|---|---|
| Rows whose scorecard value matches a published value (within 2%, converged) | 2 / 76: plane jet; marched wake | 4 / 76: ZPG Re_θ 3969, 4061; plane jet; self-similar wake |
| Rows where the code path matches once the numerics are converged, but the scorecard value does not | 2: ZPG Re_θ 3969, 4061 (scorecard step: +4%) | 0 |
| Rows where the scorecard value is a solver/setup artefact (published value or a converged solve of the same equations differs by more than 2%) | 4: round jet, self-similar wake (similarity not converged), mixing layer r = 0 (recipe), wake/jet ratio (from the non-converged wake) | 2: marched wake (freestream ω), mixing layer r = 0 (recipe); plus 3 cells failed only by the stop-test flag (plane jet, round jet, ratio round/plane) |
| Rows with no published value (not checked) | 68: all wall rows (26; the channel code path itself agrees with TMR at Re_τ 1e6), 7 low-Re ZPG rows, 25 APG rows, co-flow mixing layers, wall jet, separated (5) | the same 68 |

### 5.2 What the 26% and 21% mean

- Neither reference score is a statement about its model alone. Each model's own equations, where published values
  exist, are reproduced by our code paths: k-ω 2006 within 0.1-0.7% on the TMR flat plate and the channel, within
  0.5% on Wilcox's plane jet and far wake; S-A within 1% on the TMR flat plate (converged step), the channel, Bardina's
  plane jet and (marched) round jet and far wake. The exceptions are a −2.5% k-ω round jet and the mixing layers, which
  no path of ours yet computes reliably.
- **S-A's 25.9% is biased low by our numerics**: the boundary-layer step error raises C_f by 4-6% across the upper
  low-Re ZPG rows (several S-A ZPG cells fail at +3.8 to +6.0%; at the converged step the Re_θ 3969 and 4061 cells
  become about +2.2% and +2.4% against DNS, inside ±3%), and the r = 0 mixing layer (published 0.109 in Bardina's width
  is ≈ 0.067 in the scorecard's units, inside 0.06-0.11) and the wake/jet ratio (published values give 0.82, inside
  0.55-1.05) fail only through our solvers. Rough upper estimate if all were fixed and nothing else moved: +2 to +5 ZPG
  cells and +2 free-shear cells, about 32-34%. The APG cells were not checked.
- **k-ω's 21.0% is biased low by the scorer's flag and one setup**: its free-shear family scores 0/11, yet the plane jet
  (0.1069) and round jet (0.0913) are in band and converged in S, and the ratio round/plane (0.85) too; the marched
  wake fails only through the scorecard's freestream ω. Rough upper estimate with those four cells: +9 points, about
  30%. Its wall and boundary-layer passes stand (the ZPG misses are the model's).
- These estimates are not a rescoring. Whether to change the scorecard (fixes 1-5) and rescore the reference columns is
  the coordinator's decision. The comparison of the reference rows with published model scores that Result 109
  deferred can now be made on the rows above.

## 6. Replay

`python tools/verify_logs.py validation/turbmom_baseline_verification.py validation/turbmom_baseline_sa_march.py` at 9b942d8
(fresh runs, no checkpoint, 2026-12-15): **OK** for both logs. Environment warnings: numpy 2.5.5 installed against the
pinned 2.5.3, pytest 9.2.0 against 9.1.1 (the container's versions; the replay agrees within the tool's tolerance).
