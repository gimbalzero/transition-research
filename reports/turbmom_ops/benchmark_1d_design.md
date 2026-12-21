# B1D: a complete benchmark of one-dimensional turbulent flows (design, revision 5)

Status: **FROZEN WITH LIMITS** (judge GATE on rev5 at c47d98e, `judge/b1d_design_gate_rev5.md`; referee CONCUR WITH
ADDITIONS, `referee/b1d_design.md`; amendment 1 in section 17, gated with the row list). The
rules text is unchanged from c47d98e except the readings fixed in section 16.
- Draft 1 (766745d) and rev1-rev4 (b83e48b, bd8197d, 2e6a64e, e31cbc6) were ruled NOT FROZEN
  (`judge/b1d_design_gate.md`, `_rev1.md` ... `_rev4.md`). The findings are answered in sections 11-15.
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

**Flow and row.** A flow is one physical configuration. Its rows are its parameter values (Re, Ro, k_s⁺, M).
- Each row has exactly one T1 quantity.
- Where a reference gives a quantity on each of two walls, each wall is a separate quantity of the same flow, capped
  separately.

**Row sources and band-only sources.**
- For each flow and quantity, the table names the *row source*: the data directory whose committed numeric files
  generate the rows.
- Every other directory listed for the flow is *band-only*. It feeds w_ii (4.1) and never creates a row.
- A value counts only if it is in a committed numeric data file. A value a reference states only in its text is
  first committed as a numeric file, with its page citation, during the row-list stage (`turbmom-find-target`).
  Otherwise the row is not made.

**Thinning (deterministic).** Each quantity keeps at most 6 rows. The steps run in this order, and each acts on what
the previous one leaves:
1. **Exclusions.**
   - A rotation or curvature flow's zero value (Ro = 0, N = 0, r_c → ∞) is the plain flow already in F1. It is
     removed and is never an F3 row.
   - Fully rough data (Nikuradse): λ does not depend on Re in the fully rough range, so each k_s/R keeps only its
     point with the largest Re.
   - The exclusions named per flow in the table (zero-stress walls, labels, k_s⁺ limits) are applied here.
2. **Duplicates.** These are reduced to one, the one that comes first in file order:
   - candidates that share every parameter value (repeat runs, the same survey listed twice, domain or grid
     variants);
   - files the source describes as a repeat or a second averaging of another run (e.g. `_cpqs` C3000b of C3000a).
3. **Six or fewer.** If 6 or fewer candidates remain, all are kept.
4. **Two parameters: Re and a physics parameter q.** The possible q are Ro, r_c/H, radius ratio, M, a pressure
   parameter P, k_s/R, k_s⁺, N, or a surface index. Re means the Reynolds number the source uses as the run's
   input parameter (e.g. Re_b for the rotating channel, not the resulting Re_τ).
   - Sort by that Re. Starting from the smallest, a group holds every value within 10% of its smallest member; the
     next group starts at the first value outside.
   - Keep the group with the most distinct q. On a tie, the larger Re wins.
   - Inside the group, candidates with equal q keep only the one with the larger Re.
   - Continue to step 5 with the parameter q.
5. **One parameter p (or q from step 4).**
   - Targets: 6 values evenly spaced in log p between the smallest and largest candidate, when every p > 0;
     evenly spaced in p when any p = 0.
   - Targets are processed in ascending order. Each takes the nearest unused candidate, measured in the same scale.
   - Tie: the smaller p wins.

| Family | Flow | Data | T1 quantity per row | Notes |
|---|---|---|---|---|
| F1 pressure-driven | channel | rows: `channel_dns`; band-only: `wall_budget_dns/channel_lee_moser` | U_b⁺ | |
| F1 | pipe | rows: `pipe_dns` (U_b⁺), `superpipe_mckeon2004` (λ; surveys flagged roughness-affected excluded); band-only: `wall_budget_dns/pipe_el_khoury`; excluded: `wall_budget_dns/pipe_pirozzoli2021` (same group and runs as `pipe_dns`) | U_b⁺; λ | two quantities of one flow |
| F1 | open channel | `open_channel_dns` | U_b⁺ | |
| F1 | annulus, axial | rows: `annulus_dns` (axial cases; q = radius ratio, Re grouped by the 10% rule); band-only: `annulus_wang2026` | C_f inner, C_f outer | integrals only |
| F2 shear-driven | plane Couette | rows: `couette_dns`; band-only: `couette_dns_lee_moser2018` | C_f | |
| F2 | Couette-Poiseuille | rows, each data set its own quantity group: `couette_poiseuille_kkh` (both walls), `_corenflos` (both walls), `_cpqs` (Coleman 2017 code C files: the FPG wall), `_cheng2023` (only rows the source labels DNS: laminar, incipient, WRLES and WMLES rows excluded); band-only: `couette_poiseuille` (Coleman 2017 Table 1, the same reference as `_cpqs`); **zero-stress rule:** a wall quantity the source designs or reports as zero (Coleman's APG wall; Corenflos' intermediate moving wall with dU/dy ≈ 0) is not a row, because a fractional band is undefined there | Re_τ (or u_τ) on each wall | KKH moving wall included |
| F3 rotation and curvature | spanwise-rotating channel | `rotating_channel_dns` (Ro > 0; step 1) | Re_τ on unstable wall, on stable wall | |
| F3 | axially rotating pipe | `rotating_pipe_dns` (`summary_all_cases.dat`) | λ from the authors' file values (column 12), rows with N > 0 only; grouped by nominal Re_τ0 (column 2); q = N | N = 0 is the plain pipe and is not a row here |
| F3 | curved channel (incl. azimuthal annulus) | rows: `curved_channel_dns` (Porpora 2026 stats files: C_f from the wall rows, not the README's rounded table); band-only: Soldati 2025 table in the same directory, `annulus_dns` (azimuthal) | C_f convex, C_f concave | Dean cells averaged by the reference |
| F4 transpiration | blowing/suction channel | `channel_injection_suction` | C_f blowing wall, C_f suction wall | one case |
| F5 roughness | fully rough pipe/channel | `rough_wall`: Nikuradse rows (λ) and Yang 2022 points (ΔU⁺), only those with k_s⁺ ≥ 70 | λ (pipe); ΔU⁺ (channel) | each model's own roughness option, section 6 |
| F5 | transitional roughness | `rough_wall_transitional`; **outside the stage-two gate**, given its own gated plan like F7 (its files differ in which parameters they carry) | ΔU⁺ | |
| F6 compressible | channel | `compressible_dns` (channel) | C_f | flows: channel and pipe are two flows |
| F6 | pipe | `compressible_dns` (pipe) | C_f | |
| F7 free shear | plane jet | `free_shear_agard`, `plane_jet_spatial_stanley2002`; excluded for now: `plane_jet_temporal*` (temporal; enters only through the F7 SU2 plan) | S = dy_1/2/dx | |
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
  - **w_i:** the primary reference's stated uncertainty, taken at 95%.
    - A stated standard deviation σ is used as 2σ.
    - A stated 95% interval is used as is.
    - An uncertainty stated with no level ("±x") is treated as σ, so 2x: the wider reading.
    - If none is stated, w_i = 0.
  - **w_ii:** half the full range of the values of all independent references, the primary included, whose parameter
    matches the row within 2%. No interpolation; if there is no match, w_ii = 0.
    - *Independent:* a different research group (no shared author) and a different code or facility. Runs by one
      group, and several codes in one paper, count as one reference.
    - *Match:* on the parameter value each reference reports for its own run: the actual Re_τ where given, else the
      nominal value.
  - **w_iii:** the floor in this table.

| Quantity | Floor w_iii |
|---|---|
| U_b⁺ (DNS) | 0.5% |
| C_f, Re_τ, u_τ on a wall, λ (DNS) | 1% |
| C_f, u_τ on a wall (experiment) | 2% |
| any other drag-type quantity not listed | 1% (DNS), 2% (experiment) |
| λ (experiment) | 2% |
| ΔU⁺ | 0.3 absolute |
| Re_θ | 3% |
| H | 1% |
| spreading rate S, growth rate, y_m/y_1/2 | half the min-max range of the values in the flow's listed data directories (committed numeric files only), per row parameter (each mixing-layer r, each co-flow velocity ratio); centre at the mid-range (this overrides the centre rule) |

- **Floors are labelled chosen.** The U_b⁺ floor is half the C_f floor because C_f = 2/U_b⁺².
- **Units.** ΔU⁺ bands are absolute: w_i, w_ii and the floor are all in units of U⁺. Every other quantity is
  fractional.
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
  - **Free shear:** η/η_1/2 in [0, 2]. The error is normalised by a scale that does not vanish:
    - jets: (U_model − U_ref)/U_c;
    - mixing layer: (U_model − U_ref)/ΔU;
    - wakes: the defect, (ΔU_model − ΔU_ref)/ΔU_max.
- **Band:** max(the same metric between two independent references at a matched parameter, 1%).
- **T3 (uv⁺, k⁺):** printed only.

### 4.3 Weights and headline

- **Flow score:** the share of its rows passed.
- **Family score:** the mean of its flows.
- **Headline:** the mean over one family set, the same for every column. A family enters it only if every one of its
  rows has an SU2 number for all three columns (R11). Any other family is printed apart for every column, with its
  in-house score, as "SU2 pending" or "SU2 blocked". Today this keeps F7 out (no SU2 plan yet) and F5 out (no SU2 k-ω
  roughness), for all columns alike.
- **Also printed:**
  - rows passed;
  - flows fully passed;
  - a bootstrap 90% interval: `numpy.random.default_rng(0)`, 10000 draws, flows resampled with replacement within
    each family, and the headline recomputed;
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
  path or by directory name.
- **Searched:** `validation/`, `src/`, `tests/`, `reports/turbmom_results/`, `reports/turbmom_derivations.md`,
  `reports/turbmom_ops/lines/` (sketches included), `reports/turbmom_ops/ideas/` and `reports/turbmom_ops/judge/`.
- **Excluded,** because they name every directory by construction: this design, `inventory_*`, `survey_*`,
  `rubric_1d.md`, `reports/turbmom_ops/b1d/`, and the B1D tools themselves.
- It covers every line and every rule of ours, not only the Principle.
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
| S-A | `KIND_TURB_MODEL= SA`, `SA_OPTIONS= WITHFT2` (TMR standard "SA", with f_t2) | as verified on the TMR flat plate (`solver_audit/su2_tmr_flatplate.md`); SU2's default (no f_t2) is TMR's SA-noft2 and is not used |
| k-ω 2006 | `KIND_TURB_MODEL= KW2006`, `KW2006_KLIM= YES` (patch `tools/su2_patches/0002`) | the verified form (`su2_tmr_run.py`, `solver_audit/su2_kw06.md`): TMR's Wilcox2006-klim, with the k-production limiter that TMR notes is not part of the official model; the official form (`KLIM= NO`) is not verified and is not a column |
| SST | `KIND_TURB_MODEL= SST`, `SST_OPTIONS= V1994m, VORTICITY` (TMR SST-Vm) | the setting verified in `solver_audit/su2_tmr_flatplate.md`; "SST" in this project means this |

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
- **The mixing-length baseline is not a B1D column.** The hard rules' textbook baseline stays on the test ladder
  (`validation/turbmom_ladder.py`), where candidates must beat it. It has no defined form for rotation,
  transpiration, roughness or compressibility, and it has no SU2 path.
- **Free-stream and ambient turbulence values,** frozen per column. These are the NASA TMR non-dimensional values
  used in the verified setups (`tools/su2_tmr_run.py`):
  - S-A: ν̃_∞ = 3ν (`FREESTREAM_NU_FACTOR= 3.0`).
  - k-ω 2006 and SST: μ_t,∞/μ = 0.009 and k_∞/U_ref² = 2.25·10⁻⁷. This is TMR's 9·10⁻⁹ a_∞² at its M = 0.2.
  - U_ref is:
    - the bulk velocity for wall flows;
    - the inflow centreline velocity for jets and wall jets;
    - the free-stream velocity for wakes, mixing layers and co-flow;
    - the outer velocity at the inflow for the sink flow.
  - The in-house solvers use the same ratios, expressed in their own scales; each solver's log records the
    conversion (they are cross-checks only).
  - Every F7 row also prints S with the free-stream ν_t and k at ×10 and ×0.1, as a reported sensitivity that is not
    scored.

## 7. Solvers (R11: every scored row in 1-D, 2-D and 3-D on SU2)

| Family | 1-D (in-house, cross-check) | SU2 2-D | SU2 3-D |
|---|---|---|---|
| F1, F2 | `rans1d`, `cpflow`, `sa`, `komega`; SST-1D new | streamwise-periodic slab (v8); pipe as a 1° wedge | the slab extruded with spanwise symmetry planes, as v8 does |
| F3 | `rotcurv` drivers for the standard models (new options) | rotating frame; feasibility smoke first (below) | extrusion |
| F4 | new option V dU/dy in `rans1d` | wall markers as inlet/outlet with prescribed wall-normal velocity; turbulence values at those markers: ν̃ = 0, k = 0, and ω from the model's smooth-wall condition as SU2 applies it (the declared choice; the in-house k-ω also reports Wilcox's mass-transfer ω condition, printed apart) | extrusion |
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

**F7 in SU2** needs its own plan: inflow, similarity range, and the temporal-to-spatial mapping for references that
are temporal DNS. That plan is gated before any F7 SU2 run. Until F7 has SU2 numbers, it is printed apart as "SU2
pending", outside the headline (4.3).

The k-ω 2006 roughness rows (F5) are in-house only, because SU2 has no option for them. Those rows are printed apart
and kept out of the headline until an SU2 path exists. This is a recorded R11 item, not a silent exception.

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

1. This design is gated, then refereed, because it restates the bar.
   - F7 rows are outside the stage-two gate. F7 gets its own plan, gated, which covers the spreading-rate definitions
     (thickness measure per data set), turning README-only values into committed files, the SU2 setup and the
     similarity-solver free-stream conversion.
   - F5 transitional roughness is outside the stage-two gate too, with its own gated plan: which parameters each file
     carries, how its groups are formed, and how digitised fragments are de-duplicated.
2. `b1d_rows.py`, `b1d_seen.py`, `rows.json` and its log are written; the row list is gated.
3. SU2 feasibility smokes (a)-(c).
4. SU2 setups and verification: F1 and F2, then F6, F4, F5, F3, F8, F7 (after its own plan).
5. In-house cross-checks; SST-1D added.
6. S-A, k-ω 2006 and SST columns scored: T1, T2 and T3.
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
| 12 | missing | AGARD strain/rotation and isotropic decay added to F9; no k-ε/EARSM/RSM stated as a limit; calibration lists read from papers; mixing-length baseline: see section 12, N1 |

## 12. Answers to the GATE findings on rev1

| # | Finding | Answer |
|---|---|---|
| F1 | band forks | unlabelled ± is read as σ (2x); "independent" means a different group and a different code or facility; matching uses each reference's own reported parameter; matching references are band-only and never make rows; free-shear ranges come from committed numeric files, per row parameter; prose values must be committed as a data file first |
| F2 | thinning and inclusion | deterministic thinning for one and two parameters, including p = 0; nearest-unused with tie-break; walls capped as separate quantities; Cheng turbulent DNS rows only; Coleman 2017 table, Pirozzoli 2021 budget pipe and temporal jets excluded, with reasons; Yang points split at k_s⁺ = 70; row sources and band-only sources named per flow |
| F5 | R11 | the mixing-length column is withdrawn from B1D; families without SU2 numbers (F7 now; k-ω rough rows) are printed apart, outside the headline |
| F7 | T2 free shear | normalised by U_c, ΔU or the maximum defect |
| F9 | transpiration ω | SU2 smooth-wall ω, declared; Wilcox's mass-transfer form printed apart in-house |
| N1 | mixing length undefined | the column is withdrawn; the baseline stays on the ladder |
| N2 | free-stream values | TMR non-dimensional values frozen per column, U_ref per flow class, and a ×10 / ×0.1 sensitivity printed for F7 |
| N3 | seen search includes the design | design, inventory, survey, rubric and B1D tools excluded from the search |
| N4 | bootstrap | `default_rng(0)`, flows resampled within families |
| N5 | ΔU⁺ units | absolute throughout |

## 13. Answers to the GATE findings on rev2

| # | Finding | Answer |
|---|---|---|
| F1 | free-shear S definitions; README values | F7 is moved out of the stage-two gate into its own gated plan (section 9). It is outside the headline. |
| F2 | Re grouping | (superseded by section 14: always 10% groups on the input Re); radius ratio added to q; at most 6 candidates means all are kept (compressible keeps every M); Nikuradse takes the largest-Re point per k_s/R |
| F2 | rotating pipe | q = N > 0; grouped by nominal Re_τ0; tie → larger Re; T1 = λ from column 12; duplicates → first in file order |
| F2 | duplicates (Superpipe, others) | step 1: first in file order |
| F2 | Cheng | DNS-labelled rows only; WRLES excluded |
| B1 | k-ω 2006 option | `KW2006_KLIM= YES`, the verified TMR klim form, declared |
| B2 | headline family set | one set for every column; F5 and F7 out until all three columns have SU2 numbers |
| B3 | Coleman code C; Corenflos zero-stress wall | `_cpqs` and Table 1 are one reference (rows from `_cpqs`, the table is band-only); the zero-stress rule excludes Coleman's APG wall and Corenflos' intermediate wall alike |
| N2, N3 | | the in-house free-stream conversion moves to the F7 plan; the conservative seen search is declared |

## 14. Answers to the GATE findings on rev3

| # | Finding | Answer |
|---|---|---|
| 1 | transitional roughness | moved out of the stage-two gate, into its own plan (like F7) |
| 2 | rotating channel: Ro = 0; nominal grouping | step 6: zero rotation or curvature is never an F3 row. Grouping always uses the 10% rule on the tabulated Re, so 30000 and 31600 merge, and equal q keeps the larger Re |
| 3 | floors for λ (DNS) and experimental u_τ | λ (DNS) 1%; C_f or u_τ (experiment) 2%; a default for any other drag-type quantity |
| 4 | `_cpqs` C3000b | step 1: a file the source calls a repeat or second averaging is a duplicate; the first in file order is kept |
| 5 | zero-friction case input | each case is driven by the parameters the source lists as its inputs (wall velocity, pressure gradient or bulk Re); outcomes such as zero stress or θ_c are targets, never inputs. `rows.json` records the inputs per row. Where a source tabulates an input and a file also allows it to be fitted, the tabulated input is used (e.g. `_cpqs` P from Coleman 2017 Table 1) |
| 6 | target order | ascending |
| 7 | curved-channel source | the stats files |
| N2 | in-house free-stream conversion | in-house runs are cross-checks; each solver's log records its conversion (F7's goes in its plan) |

## 15. Answers to the GATE findings on rev4

| # | Finding | Answer |
|---|---|---|
| P1 | step order | the steps are renumbered and run in order: exclusions (zero rotation, Nikuradse largest-Re, per-flow exclusions) come first, then duplicates, the six-or-fewer rule, two-parameter grouping and one-parameter thinning. The rotating channel therefore drops Ro = 0 before thinning (the judge's reading A) |
| P2 | section 13 wording | marked superseded |
| P3 | transitional-roughness plan | added to section 9 |
| P4 | `_cpqs` input P | the tabulated input (Table 1) |
| P5 | which Re | the source's input Re (Re_b for the rotating channel) |

## 16. Freeze record (judge GATE rev5: FROZEN WITH LIMITS)

Readings fixed at the freeze, each the judge's reading. No row the judge derived changes.

- **N1, annulus.** q = α = r_i/r_o. The stage-two gate confirms that `rows.json` uses α.
- **N2.** "(Ro > 0; step 6)" in the F3 table means step 1.
- **N3.** If fewer candidates than targets remain, all candidates are kept.
- **N4.** The rotating pipe is grouped by nominal Re_τ0, as the table says. It gives the same groups and the same
  winner as grouping by Re_b.

**Limits (from the judge, carried into every B1D report):**
- not blind;
- floors were written knowing the S-A and k-ω 2006 v7 outcomes;
- F7 and F5-transitional have no rows until their own plans are gated;
- the row list needs its own GATE;
- no SU2 path is claimed before feasibility smokes (a)-(c).

**Row lists the judge derived by hand,** for checking `b1d_rows.py`:
- rotating channel: Re_b 30000/31600, Ro 0.45, 0.9, 1.2, 1.5, 2.1, 2.7;
- curved channel: Re_b 87000, R 3, 6, 10, 20, 40.5;
- rotating pipe: Re_τ0 3020, N 0.25-4;
- Superpipe: surveys 4, 8, 11, 14, 18, 21;
- Cheng: Re 4000 and 6000.

**Referee additions (CONCUR WITH ADDITIONS, `referee/b1d_design.md`):**
- **R1.** No B1D score may be recorded until the scored run is fixed in a committed, gated file: its dimension, its
  grid, and the rule when a tolerance fails. This is amendment 1, section 17.
- **R2.** The Re_τ and u_τ floor (1%) is inconsistent with the U_b⁺/C_f argument: Re_τ ∝ C_f^½, so it equals 2% on
  C_f. It is corrected in amendment 1, before any model has run on a B1D row. Until amendment 1 is gated, this note
  stands beside every F2 and F3 score.
- **R3.** B1D may not be called complete. Its headline (integrals, wall-bounded families, F7 and F5 out) may not stand
  for 1-D momentum transport as a whole. B1D does not replace the v7 bar for our rules until they are scored on it.

## 17. Amendment 1 (drafted 2026-12-21 after the referee; to be gated together with `rows.json`, before any model run)

**A1.1 The scored number.**
- **Which run is scored.** A row's scored value is SU2 2-D on grid G2.
- **Grid convergence.** G1 and G2 must agree within min(2%, w/2), with w the row's band half-width, in the row's own
  units. If they do not, a G3 is run, refined by the same factor. G2 and G3 must then agree within min(2%, w/2), and
  G3 is scored. If they still do not, the row is "unconverged" and counts as fail.
- **3-D consistency.** The 3-D extrusion on G1 must reproduce the 2-D G1 value within 0.5%. If it does not, the row is
  flagged "3-D mismatch", counts as fail, and is reported as a finding.
- **In-house cross-check.** An in-house 1-D value more than 0.5% from SU2 is a finding to diagnose. It never replaces
  the SU2 value.

**A1.2 Floor correction.**
- Re_τ and u_τ on a wall (DNS): **0.5%**, which is consistent with C_f 1% because Re_τ ∝ C_f^½.
- Experiment: **1%**.
- The C_f and λ floors are unchanged. Set before any model has run on any B1D row.

**A1.3 Naming.** Reports call B1D "the B1D 1-D benchmark, v1", never "complete". The headline is labelled "wall-bounded
integrals (F1-F4, F6, F8)" while F5 and F7 are out.

## 18. Amendment 2 (2026-12-21, answers the GATE on rows.json + amendment 1; to be gated with the revised rows.json, before any model run)

The judge's report is `reports/turbmom_ops/judge/b1d_rows_gate.md` (NOT FROZEN). No model has run on any B1D row.

**A2.1 Grids (replaces the undefined G1/G2/G3 in A1.1; values chosen).**
- A 1-D-mean flow is run in SU2 2-D as a streamwise-periodic slab, 4 cells long in the streamwise direction, the
  same on every grid. A pipe or annulus uses `AXISYMMETRIC= YES`.
- G1 is wall-normal geometric stretching from each wall, ratio at most 1.15. The first cell has y⁺ ≤ 1, where y⁺ is
  computed from the row's reference centre (u_τ from its C_f, λ or Re_τ).
- G2 halves every wall-normal cell of G1: twice the cells, the first spacing halved.
- G3 halves G2 in the same way.
- The 3-D extrusion is G1 with 4 periodic spanwise cells.
- Each row's grid files and their y⁺ check are committed before its first model run.

**A2.2 Tolerance units.**
- For a relative band, the tolerance is min(2%, w/2), relative.
- For an absolute band (ΔU⁺), the tolerance is min(0.02·|centre|, w/2) in absolute units.

**A2.3 Extraction.**
- **F6.** The outer mass-flow loop stops when the bulk mass flux is within 0.1% of its target and the scored
  quantity changes by less than 0.1% between the last two loop passes.
- **F8, the F3 rotating pipe and the F3 curved channel.** These have no SU2 setup yet. None of them is run until a
  setup note, with its station and extraction rule, passes its own GATE.
- **In-house k-ω roughness rows.** These are reported only, never scored. The value is the in-house 1-D result on
  its own two-grid check, using the A1.1 tolerance.

**A2.4 Headline label (replaces A1.3's fixed list).**
- The headline label is generated from the families that enter under §4.3, for example "wall-bounded integrals
  (entered: F1, F2, F6; out: F3, F4 blocked in SU2; F5, F7, F8 no SU2 setup)". It is never written by hand.
- The smokes showed that vanilla SU2 8.5.0 cannot run the F3 rotating channel or F4. Both families stay out of the
  headline unless an SU2 patch, behind an option, passes a laminar exact-solution check. That patch needs the
  owner's decision. F3 enters only when every one of its rows has SU2 numbers.

**A2.5 Forks closed (decided with no B1D model output; the v7 Couette outcomes were known).**
- **Several primary runs inside the 2% window (Couette Re_τ 509).** The centre is the run the paper names as its
  main case. If the paper names none, the centre is the largest domain. Here that is LM2018's main box run; the
  helper records the citation.
- **Corenflos pure-Poiseuille case (U_w = 0).** Excluded at step 1, because it is a plain channel and F1 covers it.
- **Duplicates.** Step 2 is applied literally: keep the first in file order, which is typcou4, not typcou5.
- **Our own digitisation error.** This is not w_i. It is reported as a flag beside the row, and the band uses
  the floor.
- **w_i.**
  - Every row records `wi_source` as one of: "stated (cite)", "none stated (paper read)" or "not read".
  - The experimental rows' primary papers must be read where a lawful copy exists.
  - A "not read" row keeps the floor. The count of such rows is a declared limit of v1.

**A2.6 Calibration labels (replaces "no" where the paper was not read).**
- Each row and model is labelled one of:
  - "cal (named in source read)";
  - "not named in source read (source cited)";
  - "source not read".
- The §4.3 split counts as "unseen" only rows labelled "not named in source read".
- The SST roughness option `WILCOX1998` uses Wilcox's S_R condition, which was chosen to match Nikuradse. The
  Nikuradse rows are therefore "cal" for SST rough.

**A2.7 Deviations recorded.**
- **Order.** The smokes ran before the row-list gate, against §9. Smoke (c) ran S-A and SST on a transpiration
  slab. Those numbers are unused and are not scored.
- **Smoke (a) criterion.** The criterion written beforehand was "drag independent of x0", and it passed. The FAIL
  rests on a check added afterwards: U_b 6.626 against the exact 3.333, with the wall velocity ±1 in the solved
  frame. The verdict stands on the physics, and the change of criterion is declared.

## 19. Row-list freeze record (judge re-GATE at ca4a844: FROZEN WITH LIMITS)

The report is stored verbatim at `reports/turbmom_ops/judge/b1d_rows_regate.md`.
- The frozen row list is `reports/turbmom_ops/b1d/rows.json` at ca4a844: 108 rows. `tools/b1d_rows.py --check`
  reproduces it.
- No model had been run on any B1D row at the freeze.

The judge's new findings are settled here, before any F1 or F5 run.

**N1: grid and dimension forks.** A2.1 governs and replaces §7 where they differ.
- Pipe and annulus 2-D: `AXISYMMETRIC= YES`.
- Pipe and annulus 3-D: a 5° wedge, 4 azimuthal cells, periodic (rotational) sides, built from the G1 axial-radial
  grid.
- Planar flows 3-D: 4 periodic spanwise cells.
- G1 is fixed as follows:
  - the first cell height gives y⁺ ≤ 1 at the cell's top face;
  - the stretching ratio is exactly 1.15 until the spacing reaches 2% of the half-height (or radius), then uniform;
  - the cell count follows from that rule.
- G2 and G3 are as in A2.1.

**N2: Yang 2022 ΔU⁺ rows.** These are relabelled "cal" for k-ω and SST rough. Their k_s was fitted to the Nikuradse
asymptote, the same reasoning as A2.6. The helper applies this in rows.json before the first F5 run. F5 is out of
the headline in any case.

**N4: the Superpipe w_i note.** The note is corrected to say that λ's error is twice U_b⁺'s error. The band does not
change: no uncertainty is stated for λ, so w_i stays 0.

**Limits (judge).**
- The benchmark is not blind.
- Every w is a chosen floor. 92 of 108 primaries were not read.
- The k-ω "unseen" rows mean "not named in Wilcox 2008". S-A and SST have no unseen split.
- The headline family set changes as SU2 paths arrive. Headlines with different family sets are never compared.
- The grids are not unique across implementers. They are contained by committing the grid files per row.
- F3 rotating pipe, F3 curved channel and F8 cannot be scored before their own setup gates.

## 20. Amendment 3 (2026-12-21, owner decision: 1-D is separated from 2-D and 3-D; to be gated before any 1-D score)

**Superseded before it was frozen.** The judge ruled it NOT FROZEN (`judge/b1d_amendment3_gate.md`). The separation now
lives in [`b1d/SPEC.md`](b1d/SPEC.md), which answers the nine findings and is the only text to be frozen. This section
stays as the record.

**Owner's decision.** 1-D must be checked off, complete or incomplete, on 1-D answers alone. If it is incomplete, the
work goes back to the 1-D derivation. Only then does it scale up to 2-D, and after that to 3-D.

**Known when this was written.** SU2 slab values for the plain channel (all three models) and the supersonic flows,
and partial results for other F1 and F2 flows; the v7 outcomes of S-A, k-ω 2006 and the Principle. No row, centre or
band changes here.

**A3.1 Four sets.**

| Set | Contents | Solver | Blocks 1-D? |
|---|---|---|---|
| **1-D** | the 108 rows of `b1d/rows.json`; each is an ordinary differential equation across the layer | 1-D solver | it is the 1-D verdict |
| **2-D** | the same flows as 2-D slabs (SU2, CFL3D), then the boundary layers and separated flows of v7 | SU2 | no |
| **3-D** | the extrusions and wedges, then the 3-D mean flows | SU2 | no |
| **Sealed** | `vault/heldout1` | as its row needs | no; opened only on the owner's decision |

**A3.2 The scored number (replaces A1.1 for the 1-D set).** A row's value is the 1-D solution of the model's own
equations for that flow. The 3-D consistency test, the G1-G3 slab grids of A2.1 and section 19 (N1), and the rule that
a 3-D mismatch counts as fail do not apply to the 1-D set. They move unchanged to the 2-D and 3-D sets.

**A3.3 Convergence.** Each solve is run on grid n and on 2n. The two agree within min(0.1%, w/5) for relative bands
and min(0.1% of |centre|, w/5) for absolute bands; otherwise n doubles again until two successive grids do, up to
n = 25600. A row that never does is "unconverged" and counts as fail. The iteration residual is small enough that
tightening it tenfold changes the value by less than a tenth of that tolerance. The finest value is scored. For the
ω-equation models the wall condition is applied so that its error vanishes under refinement, and this is shown.

**A3.4 Is the 1-D solver right?** Before any row is scored, each flow and model passes:
1. a laminar exact solution, within 0.01%;
2. a manufactured solution of the model equations, with the observed order of accuracy;
3. a second code on at least one case per flow, within 0.5%: SU2 or CFL3D where their mesh has settled, otherwise the
   independent spectral solver (`validation/turbmom_dedalus_wall1d.py` route). Where no second code settles, the flow is
   marked "single-code" beside its score.

**A3.5 Headline (replaces the SU2 condition of section 4.3 for the 1-D set).** A family enters when every one of its
rows has a 1-D number for all three reference models. F7 (free shear) and F5-transitional have no rows; until they do,
the set is called "wall-bounded 1-D", never "1-D complete".

**A3.6 What "checked off" means.**
- **Benchmark complete:** every 1-D row has a status of pass or fail, from a converged and verified number, for S-A,
  k-ω 2006 and SST; and F7 and F5-transitional have gated rows.
- **Our rule complete in 1-D:** the frozen rule passes every 1-D row. It is scored once, after the reference columns.
  Each failing row is listed with the assumption it points to, and that list is the input to the next 1-D derivation.
- 2-D work starts when the owner says 1-D is checked off.

**A3.7 Models.** Equations and constants as in section 6. The SST column uses the same form (vorticity production, 1994
constants). Published rotation, curvature and roughness corrections stay side columns as in section 6. The k-ω
roughness rows become scoreable in 1-D, because the SU2 gap no longer applies.

**A3.8 Open limits.** All 108 bands are floors we chose, and 92 primary papers were not read for a stated uncertainty.
The bands stay frozen here. Any change needs its own amendment, based on the sources' stated uncertainties, before our
rule is scored.
