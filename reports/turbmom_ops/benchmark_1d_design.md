# B1D: a complete benchmark of one-dimensional turbulent flows (design, revision 1)

Status: **DRAFT rev1 for judge GATE.**
- Draft 1 (766745d) was ruled NOT FROZEN, with 7 blocking findings (`judge/b1d_design_gate.md`). Each finding is
  answered in section 11.
- Owner orders:
  - 2026-12-21 05:13: build a world-class 1-D benchmark, run the standard models on it, do not run our rules yet.
  - 2026-12-21 05:21: SST is a standard reference model.
- Inputs:
  - [rubric_1d.md](rubric_1d.md);
  - [inventory_1d_data_2026-12-21.md](inventory_1d_data_2026-12-21.md);
  - [survey_1d_benchmark_2026-12-21.md](survey_1d_benchmark_2026-12-21.md) (from memory, unverified: none of it is
    used without checking).

**Two-stage freeze.** This document freezes the rules: what counts as a flow and a row, how bands, windows and
weights are computed, the reference models and their settings, and the solver plan. The row list is then generated
from committed data by `tools/b1d_rows.py`, following these rules, into `reports/turbmom_ops/b1d/rows.json`. That list
gets its own judge GATE before any model is run on any B1D row. Nothing in either stage runs a model.

## 1. Scope and purpose

**What counts as 1-D.** A flow is in B1D when its published reference reports a mean field that depends on one
coordinate. This covers:
- (a) fully developed flows: periodic in the other directions, with secondary cells averaged out by the reference
  itself;
- (b) free-shear flows reported in similarity variables;
- (c) equilibrium boundary layers reported as self-similar or exactly parallel.

Developing boundary layers (ZPG and APG) move to the 2-D benchmark. Homogeneous shear and isotropic decay are
0-D. They are reported in a side table (F9) and are not scored rows (section 7).

**The purpose:**
- to show, row by row and flow by flow, where each standard model is right and wrong across 1-D turbulent momentum
  transport, with every number converged, banded by the data and reproducible;
- to publish the case definitions, the data with their provenance, the scorer and the standard-model results
  together.

**What it does not claim.** B1D is not blind. Every data set in it is public and in this repository, and most have
been read by earlier scripts (section 5). Blindness comes only from sealed sets (section 5.3).

## 2. What is wrong with the current 1-D rows

1. **Ten distinct flows carry 37 rows.** Classes with data already in `data/` are missing: frame rotation,
   curvature, annulus, transpiration, roughness, compressibility, most of Couette-Poiseuille, and sink flow.
2. **No flow-level weight.** Couette counts six times, as does pipe.
3. **Integrals only.** No profile is scored.
4. **±3% for every DNS drag value,** whatever the source.
5. **Only 3 of 37 rows are unseen by our constants.**
6. **SU2 setups exist only for the five wall flows.**
7. **The standard models' calibration flows are not marked.**

## 3. Flows (families F1-F8 scored; F9 reported)

**Flow and row.** A flow is one physical configuration. Its rows are its parameter values (Re, Ro, k_s⁺, M, wall).
Where a reference gives a quantity on each of two walls, each wall is its own row of the same flow. Each row has
exactly one T1 quantity. A flow keeps at most 6 rows per quantity. If its data hold more, `b1d_rows.py` keeps 6,
evenly spaced in log(parameter) and including both ends (deterministic, no choice).

| Family | Flow | Data | T1 quantity per row | Notes |
|---|---|---|---|---|
| F1 pressure-driven | channel | `channel_dns`, `wall_budget_dns/channel_lee_moser` | U_b⁺ | |
| F1 | pipe | `pipe_dns`, `wall_budget_dns/pipe_el_khoury`, `superpipe_mckeon2004` | U_b⁺ (DNS); λ (Superpipe) | the Superpipe gives rows of the pipe flow, not a separate flow |
| F1 | open channel | `open_channel_dns` | U_b⁺ | |
| F1 | annulus, axial | `annulus_dns` (axial cases), `annulus_wang2026` | C_f inner, C_f outer | integrals only |
| F2 shear-driven | plane Couette | `couette_dns`, `couette_dns_lee_moser2018` | C_f | |
| F2 | Couette-Poiseuille | `couette_poiseuille_kkh`, `_cpqs`, `_corenflos`; `_cheng2023` DNS rows only (Re ≤ 6000); WMLES rows excluded as model output | Re_τ (or u_τ) on each wall | KKH moving-wall rows included |
| F3 rotation and curvature | spanwise-rotating channel | `rotating_channel_dns` | Re_τ on unstable wall, on stable wall | |
| F3 | axially rotating pipe | `rotating_pipe_dns` | drag ratio to N = 0 at the same Re_τ0 | |
| F3 | curved channel (incl. azimuthal annulus) | `curved_channel_dns`, `annulus_dns` (azimuthal) | C_f convex, C_f concave | Dean cells averaged by the reference |
| F4 transpiration | blowing/suction channel | `channel_injection_suction` | C_f blowing wall, C_f suction wall | one case |
| F5 roughness | fully rough pipe/channel | `rough_wall` (Nikuradse rows with k_s⁺ ≥ 70; Yang 2022) | λ (pipe); ΔU⁺ (channel) | each model's own roughness option, section 6 |
| F5 | transitional roughness | `rough_wall_transitional` | ΔU⁺ | |
| F6 compressible | channel | `compressible_dns` (channel) | C_f | flows: channel and pipe are two flows |
| F6 | pipe | `compressible_dns` (pipe) | C_f | |
| F7 free shear | plane jet | `free_shear_agard`, `plane_jet_spatial_stanley2002` | S = dy_1/2/dx | |
| F7 | round jet | `round_jet_hcg1994`, `free_shear_agard` | S | |
| F7 | plane wake | `plane_wake_*` | S | |
| F7 | round wake | `round_wake_johansson2003` | S | |
| F7 | mixing layer | `mixing_layer_mehta1991`, `_rogers_moser1994` | S at r = 0, 0.6, 0.9 | |
| F7 | plane wall jet | `wall_jet_ercoftac`, `wall_jet_gupta2020` | S; y_m/y_1/2 | marched to approximate similarity |
| F7 | plane jet in co-flow | `plane_jet_coflow` | growth rate | marched |
| F8 equilibrium BL | sink flow | `sink_flow_spalart1986` | Re_θ; H | C_f dropped: derived from Re_θ and H in the source |
| F9 (reported) | homogeneous shear; AGARD strain and rotation cases; isotropic decay | `homogeneous_shear_*`, `agard_ar345_homogeneous` | k growth rate, P/ε, b_ij, decay exponent | not scored (section 7) |

**Moved to sealed sets, not in the headline:** the vault rows (`heldout1`): channel Re_τ 8016 and 10000, radial free
jet, radial wall jet, asymptotic suction BL, sink flow at two K. They are scored apart, only on the owner's decision
(section 5.3).

**Phase 2** (data not in `data/`; to be obtained, and sealed on arrival where possible): heated channel (passive
scalar), stably stratified channel, Ekman layer, Taylor-Couette torque, oscillating Stokes layer, pulsating channel.

**Out of scope:** MHD, polymer drag reduction, the skewed Couette-Poiseuille of Zhang 2024 (3-D mean).

## 4. Grading

### 4.1 T1 bands (one quantity per row)

- **Centre:** the primary reference's value. The primary reference is chosen by a fixed order: DNS before LES
  before experiment; among those, the one that states an uncertainty; then the most recent. `rows.json` records it.
- **Half-width** w = max(w_i, w_ii, w_iii), each as a fraction of the centre unless marked absolute:
  - **w_i:** the primary reference's stated uncertainty, taken at 95%. A stated standard deviation σ is used as 2σ.
    A stated 95% interval is used as is. If none is stated, w_i = 0.
  - **w_ii:** half the full range of all independent references, the primary included, whose parameter matches the
    row within 2%. No interpolation; if there is no match, w_ii = 0.
  - **w_iii:** the floor in this table.

| Quantity | Floor w_iii |
|---|---|
| U_b⁺ (DNS) | 0.5% |
| C_f, Re_τ, u_τ on a wall (DNS) | 1% |
| λ (experiment) | 2% |
| drag ratio (rotating pipe) | 2% |
| ΔU⁺ | 0.3 absolute |
| Re_θ | 3% |
| H | 1% |
| spreading rate S, growth rate, y_m/y_1/2 | half the min-max range of the cited references for that flow, centre at the mid-range (this overrides the centre rule) |

- **Floors are labelled chosen.** The U_b⁺ floor is half the C_f floor because C_f = 2/U_b⁺².
- **Outcome:** pass inside w; fail otherwise. Rows inside 2w are listed as marginal but count as fail.
- **Non-discriminating rows.** A row whose w exceeds 25% of its centre is flagged. Today this is expected for the
  round wake (0.27-0.68). It stays in the score, and the flag is printed.
- **Sensitivity table:** the rows that flip at w/2 and 2w, per model.
- **Order of knowledge, declared.** S-A and k-ω 2006 have already been scored on the v7 rows (`rubric_1d.md`), so
  these floors are written knowing those outcomes. The rule is generic (per quantity, not per row) to limit that
  freedom. SST has not been run on any row.

### 4.2 T2 profiles (reported beside the headline, never in it)

- **Metric:** the RMS over the reference's own points in the window of (U_model − U_ref)/U_ref.
- **Windows:**
  - **Wall flows, per wall (to the zero-stress point):**
    - log window: y⁺ ≥ 30 and y/δ ≤ 0.15. It is skipped if it holds fewer than 5 points.
    - outer window: 0.15 < y/δ ≤ 1.
    - δ is the half-height, the pipe radius, or the distance to the zero-stress point.
  - **Free shear:** η/η_1/2 in [0, 2].
- **Band:** max(the same metric between two independent references at a matched parameter, 1%).
- **T3 (uv⁺, k⁺):** printed only.

### 4.3 Weights and headline

- **Flow score:** the share of its rows passed.
- **Family score:** the mean of its flows.
- **Headline:** the mean of F1-F8.
- **Also printed:**
  - rows passed;
  - flows fully passed;
  - a bootstrap 90% interval over flows (seed 0, 10000 draws);
  - the T2 share;
  - the calibration and unseen split per column.

## 5. Calibration, seen marking, sealed sets

### 5.1 Standard models' calibration flows
- These are read from the defining papers during the row-list stage, never from memory:
  - S-A: Spalart & Allmaras 1992/1994;
  - k-ω 2006: Wilcox 2008, AIAA J. 46;
  - SST: Menter 1994, AIAA J. 32.
- Each paper is registered in `papers.md`.
- Rows of a flow a model was calibrated on are marked "cal" for that column.

### 5.2 Seen marking for our rules
- `tools/b1d_seen.py` marks a B1D flow "seen" when any committed file references any of its data directories, by
  path or by directory name. The search covers `validation/`, `src/`, `tools/`, `reports/` (including
  `turbmom_ops/lines/` and sketches) and `tests/`. It covers every line and every rule of ours, not only the
  Principle.
- The tool prints the referencing files per flow.
- This is conservative: a mention counts as seen. The inventory and the judge already list the Couette-Poiseuille
  (R89, R92, R93, `turbmom_cp_cheng.py`), Superpipe (R77, R118, D88), round wake (R72), temporal jets (R79),
  homogeneous shear (d82, entry exam, `a35_constants.py`), rotation, curvature, annulus, roughness, sink flow and
  compressible. Expect most flows to be marked seen.

### 5.3 Sealed sets
- B1D has no sealed draw from public data. Draft 1's draw is withdrawn: public data cannot be blind.
- Blind tests are the vault `heldout1`, which stays sealed, and a phase-2 vault built from data obtained after
  today, sealed on arrival before any session reads it.
- The standard models may be scored on sealed rows only when a vault is opened, by the owner's decision.

## 6. Reference models and their settings

| Column | SU2 setting (solver of record) | Notes |
|---|---|---|
| S-A | `KIND_TURB_MODEL= SA`, `SA_OPTIONS= NONE` | as verified on TMR flat plate |
| k-ω 2006 | patched KW2006 (`tools/su2_patches/0002`) | |
| SST | `KIND_TURB_MODEL= SST`, `SST_OPTIONS= V1994m, VORTICITY` (TMR SST-Vm) | the setting verified in `solver_audit/su2_tmr_flatplate.md`; "SST" in this project means this |
| Mixing length (baseline) | in-house only: Prandtl mixing length with van Driest damping (κ 0.41, A⁺ 26) on wall flows; Prandtl free-shear mixing length (l = 0.09 δ) on F7 | required by the hard rules as the baseline every candidate must beat |

- **Corrections stay off.** Rotation and curvature corrections (S-A `ROTATION`), compressibility options and
  free-stream "sustaining" terms are off in every scored column.
- **F3 side columns.** Each model is also run with its published correction where SU2 has one (S-A `ROTATION`).
  These print as side columns on F3 only and never enter a headline.
- **Roughness (F5):**
  - S-A uses the Boeing extension (`WALL_ROUGHNESS`).
  - SST uses `KIND_ROUGHSST_MODEL= WILCOX1998`.
  - SU2 has no k-ω 2006 roughness option. That column is scored in-house with Wilcox's 2006 ω-wall roughness
    condition, and the R11 exception is recorded for those rows.
- **No k-ε, EARSM or Reynolds-stress reference.** SU2 does not provide these. This is a stated limit.

## 7. Solvers (R11: every scored row in 1-D, 2-D and 3-D on SU2)

| Family | 1-D (in-house, cross-check) | SU2 2-D | SU2 3-D |
|---|---|---|---|
| F1, F2 | `rans1d`, `cpflow`, `sa`, `komega`; SST-1D new | streamwise-periodic slab (v8); pipe as a 1° wedge | the slab extruded with spanwise symmetry planes, as v8 does |
| F3 | `rotcurv` drivers for the standard models (new options) | rotating frame; feasibility smoke first (below) | extrusion |
| F4 | new option V dU/dy in `rans1d` | wall markers as inlet/outlet with prescribed wall-normal velocity; turbulence values at those markers set to each model's wall values (ν̃ = 0; k = 0; ω from the model's wall condition) | extrusion |
| F5 | `rans1d` roughness options | `WALL_ROUGHNESS` | extrusion |
| F6 | `compressible.py` | compressible solver, isothermal walls, body force; feasibility smoke first | extrusion |
| F7 | `freeshear`, `unify`, `walljet` (similarity) | spatially developing plane cases; round cases axisymmetric | round cases in 3-D; plane cases extruded |
| F8 | `bl`, `sigma` | 2-D converging channel at constant K | extrusion |

**F9 is not representable in SU2,** which has no homogeneous-shear frame. It is reported only (an ODE of each
model's own equations; S-A has no k and is not run on F9), so R11 does not bind it.

**Feasibility smokes come first.** Each is a short SU2 run whose result decides only whether the path works. No
number from a smoke is used.
- **(a) Spanwise rotation with streamwise periodicity.** The centrifugal term Ω²(x − x0) is not periodic. The
  treatment to test: place the rotation axis at x0 = the slab centre with L = 1, and check whether the mean momentum
  balance and drag are independent of x0.
- **(b) Compressible body-force driving with periodic markers.**
- **(c) Transpiration markers.**

If a smoke fails, that family's SU2 path is reported to the owner as a blocked R11 item. It is not replaced
silently.

**F7 in SU2** needs its own plan: inflow, free-stream floors, similarity range, and the temporal-to-spatial mapping
for references that are temporal DNS. That plan is gated before any F7 SU2 run. The F7 similarity solutions
in-house are scored meanwhile and marked "in-house, SU2 pending".

**Tolerances:**
- an in-house result against its SU2 twin: within 0.5% (the referee level used elsewhere);
- two grids within 2%;
- a committed log reproduced by `verify_logs.py`;
- long runs through `run_resumable.sh`.

## 8. Data work (row-list stage)

`tools/b1d_rows.py` writes `rows.json` from the data directories. Per row it records:
- flow, parameter and quantity;
- the primary reference and the other references;
- w_i, w_ii, w_iii and the resulting w;
- the T2 window points;
- "cal" per column and "seen" per our tool.

Every source entering a band is read through `turbmom-find-target`. Survey citations are not used unchecked. New
papers go in `papers.md`, and their PDFs go to Drive when lawful.

## 9. Order of work

1. This rev1 is gated, then refereed, because it restates the bar.
2. `b1d_rows.py`, `b1d_seen.py`, `rows.json` and its log are written; the row list is gated.
3. SU2 feasibility smokes (a)-(c).
4. SU2 setups and verification: F1 and F2, then F6, F4, F5, F3, F8, F7 (after its own plan).
5. In-house cross-checks; SST-1D added.
6. S-A, k-ω 2006, SST and mixing-length columns scored: T1, T2 and T3.
7. Published: B1D tables; README split into 1-D, 2-D and 3-D.
8. Our rules are not run until the owner says so.

## 10. Known limits

- **Integral data only, so no T2:** rotating channel, annulus, rotating-pipe drag table, sink flow.
- **Free-shear bands are ranges** that depend on initial conditions.
- **Expected structural failures,** stated now:
  - linear eddy-viscosity models without a correction cannot respond to spanwise rotation (F3);
  - they cannot give the normal-stress anisotropy (F9).
- **Roughness rows test each model's roughness extension.**
- **The B1D bands differ from v7's,** so v7 scores do not carry over.
- **B1D is not blind** (5.3).

## 11. Answers to the GATE findings on draft 1

| # | Finding | Answer |
|---|---|---|
| 1 | band rule not computable | 4.1: centre rule, w_i at 95% (σ → 2σ), w_ii half-range at matched parameter within 2% with no interpolation, floors per quantity, U_b⁺ against C_f, marginal counts as fail |
| 2 | rows not enumerated | two-stage freeze; deterministic thinning to ≤ 6 rows per quantity; Superpipe in pipe; compressible = 2 flows; ASBL in vault only; Cheng WMLES excluded; k_s⁺ ≥ 70; one quantity per row, walls as rows; sink C_f dropped; El Khoury path fixed |
| 3 | sealed draw | withdrawn (5.3) |
| 4 | seen marking | `b1d_seen.py`, any file of any line (5.2) |
| 5 | R11 | section 7 table; F9 reported, not scored |
| 6 | SST option fork | `V1994m, VORTICITY`; corrections off, side columns on F3 |
| 7 | T2 not computable | 4.2 windows per wall, skip rule, free-shear window, band rule |
| 8 | order of knowledge | declared in 4.1 |
| 9 | SU2 feasibility | smokes (a)-(c) first; transpiration turbulence values stated; k-ω roughness in-house with an exception; F7 own plan; 0.5% tolerance |
| 10 | classification | 1-D defined by the reference's reported mean; Taylor-Couette moved to phase 2; wall jet and co-flow marked marched; S-A not run on F9 |
| 11 | non-discriminating rows | 25% flag |
| 12 | missing | mixing-length baseline added; AGARD strain/rotation and isotropic decay added to F9; no k-ε/EARSM/RSM stated as a limit; calibration lists read from papers |
