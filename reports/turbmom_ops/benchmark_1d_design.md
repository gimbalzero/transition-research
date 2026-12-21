# B1D: a complete benchmark of one-dimensional turbulent flows (design, draft 1)

Status: **DRAFT for judge GATE.** Owner order of 2026-12-21 05:13: build a world-class 1-D benchmark, run the
standard models on it, do not run our rules yet. Inputs: [rubric_1d.md](rubric_1d.md) (today's 1-D rows),
[inventory_1d_data_2026-12-21.md](inventory_1d_data_2026-12-21.md) (what `data/` holds, with solver and SU2 status),
[survey_1d_benchmark_2026-12-21.md](survey_1d_benchmark_2026-12-21.md) (literature, from memory, unverified).

Nothing in this document scores any rule. The only models run under it before a later owner decision are the
standard references: Spalart-Allmaras (S-A), Wilcox k-ω (2006), and Menter SST (new).

## 1. What "1-D" means here, and what the benchmark is for

A flow is in B1D when its mean field obeys ordinary differential equations in one coordinate, either exactly or by
a similarity reduction:
- (a) fully developed flows, a function of the wall-normal or radial coordinate only;
- (b) self-similar free-shear flows, a function of the similarity coordinate only;
- (c) equilibrium boundary layers that are exactly parallel (asymptotic suction) or self-similar (sink flow);
- (d) homogeneous shear, which is 0-D in space and evolves in time.

Developing boundary layers (the ZPG and APG rows of today's bar) move to the 2-D benchmark. They grow in x, and
SU2 runs them in 2-D.

What B1D is for:
- to show, row by row, where each model is right and wrong across the whole range of 1-D turbulent momentum
  transport, with every number converged, banded by the data and reproducible;
- to be usable by anyone: the case definitions, the data with their provenance, the scorer and the standard-model
  results are published together.

## 2. What is wrong with the current 1-D rows (why a new benchmark)

1. **Narrow.** 10 distinct flows (5 wall, 5 free-shear) carry 37 rows.
   - Missing classes with data already in `data/`: frame rotation, streamline curvature, wall curvature (annulus),
     transpiration, roughness, compressibility, the full Couette-Poiseuille range, sink flow and homogeneous shear.
   - Missing classes with no data: heat transfer, stratification, the Ekman layer, unsteady flows.
2. **One flow counts many times.** Couette counts 6 times, pipe 6 and channel 5. There is no flow-level weight.
3. **Integrals only.** No profile is scored, so a model can pass with the wrong velocity profile.
4. **Bands chosen by us.** ±3% for all DNS drag, whatever the source's own uncertainty or the spread between
   independent DNS.
5. **Not blind for our rule.** Only 3 of the 37 rows were never seen by the Principle's constants.
6. **Not on the solver of record for most rows.** SU2 setups exist only for the five wall flows (v8, part run).
7. **Standard models' calibration flows not marked.** A pass by S-A on the mixing layer, which it was fitted on,
   reads the same as a prediction.

## 3. Families and flows

Each family has equal weight in the headline; inside a family each flow has equal weight; inside a flow each row has
equal weight (section 6). A flow is one physical configuration; its rows are parameter values (Re, Ro, k_s+, M ...).

### F1. Pressure-driven parallel wall flows
| Flow | Data (`data/`) | Rows (parameter) | T1 quantity | T2 profiles |
|---|---|---|---|---|
| Channel | `channel_dns` (Hoyas-Jiménez; Lozano-Durán-Jiménez); `wall_budget_dns/channel_lee_moser` | Re_τ 180, 550, 950, 2000, 4200, 5200 | U_b⁺ (drag) | U⁺, uv⁺, k⁺ |
| Pipe | `pipe_dns` (Pirozzoli 2021); `pipe_el_khoury`; `superpipe_mckeon2004` | Re_τ 180-12000 DNS; Superpipe to Re_τ 5·10⁵ as a separate high-Re flow | U_b⁺ / λ | U⁺, uv⁺ |
| Open channel | `open_channel_dns` (Pirozzoli 2023) | Re_τ 180-6000 | U_b⁺ | U⁺, uv⁺ |
| Annulus, axial | `annulus_dns` (Orlandi-Soldati-Pirozzoli 2025), `annulus_wang2026` | radius ratios as rows | C_f inner and outer | none (integrals only) |

### F2. Shear-driven and mixed wall flows
| Flow | Data | Rows | T1 | T2 |
|---|---|---|---|---|
| Plane Couette | `couette_dns` (Pirozzoli 2014; Hoyas-Oberlack 2024), `couette_dns_lee_moser2018` | Re_τ 170-2000 | C_f | U⁺ |
| Couette-Poiseuille | `couette_poiseuille_kkh` (both walls), `_cpqs`, `_corenflos` | each wall-stress split | Re_τ on each wall | U⁺ where given |

The KKH moving-wall rows return. They were removed in v3 and are the hardest wall rows.

### F3. Frame rotation and streamline curvature
| Flow | Data | Rows | T1 | T2 |
|---|---|---|---|---|
| Spanwise-rotating channel | `rotating_channel_dns` (Brethouwer 2017) | Ro 0-2.7 | Re_τ on unstable and stable walls | none (table only) |
| Axially rotating pipe | `rotating_pipe_dns` (Xiao-Ceci-Orlandi-Pirozzoli 2024) | N 0-4 at several Re_τ | drag reduction ratio | U⁺, W⁺ |
| Curved channel / azimuthal annulus | `curved_channel_dns` (Porpora 2026, Soldati 2025), `annulus_dns` azimuthal | r_c/H 3-40 | C_f convex and concave | U profiles |

### F4. Wall transpiration
| Flow | Data | Rows | T1 |
|---|---|---|---|
| Channel, blowing on one wall and suction on the other | `channel_injection_suction` (Sumitani-Kasagi) | 1 case, 2 walls | C_f on each wall |
| Asymptotic suction BL | vault only | sealed | Re_θ, H12 |

### F5. Rough walls
| Flow | Data | Rows | T1 |
|---|---|---|---|
| Fully rough pipe and channel | `rough_wall` (Nikuradse 1933, Yang 2022) | k_s⁺ in the fully rough range | λ or ΔU⁺ |
| Transitional roughness | `rough_wall_transitional` | k⁺ 4-120 | ΔU⁺ |

Each model uses its own published roughness extension: S-A Boeing, the k-ω 2006 ω-wall condition, and SST in SU2
(`WALL_ROUGHNESS`, Wilcox 1998). This is scored as a separate row group so that its failures are visible.

### F6. Compressible (isothermal-wall) channel and pipe
`compressible_dns` (Modesti-Pirozzoli 2016, 2019): M_b 1.5 and 3, Re_τ 215-1036.
- T1: C_f, and the wall heat flux as a reported-only row.
- The turbulent Prandtl number (0.9) is a declared constant of every model.

### F7. Self-similar free-shear flows
| Flow | Data | T1 | T2 |
|---|---|---|---|
| Plane jet | `free_shear_agard`, `plane_jet_spatial_stanley2002`, `plane_jet_temporal*` | spreading rate S | U/U_c and uv shape |
| Round jet | `round_jet_hcg1994`, `free_shear_agard` | S | U/U_c, uv |
| Plane wake | `plane_wake_*`, `plane_wake_moser1998` | S | U defect shape |
| Round wake | `round_wake_johansson2003` | S (two states) | shape |
| Mixing layer | `mixing_layer_mehta1991`, `_rogers_moser1994` | S at r = 0, 0.6, 0.9 | U shape |
| Plane wall jet | `wall_jet_ercoftac`, `wall_jet_gupta2020` | S, y_m/y_1/2, C_f | U/U_m |
| Plane jet in co-flow | `plane_jet_coflow` | growth | none |

### F8. Equilibrium boundary layers
- **Sink flow:** `sink_flow_spalart1986`, K 1.5-2.75·10⁻⁶; T1 is Re_θ, H and C_f.
- **Asymptotic suction BL:** vault only.

### F9. Homogeneous shear (0-D)
- Data: `homogeneous_shear_*` and AGARD HOM21-23.
- T1: the k growth rate and P/ε at the equilibrium state.
- Reported only, never in the headline: the normal-stress anisotropy, which a linear eddy-viscosity model cannot
  give by construction (structural, stated in advance).

### Declared out of scope for v1, with the reason
- **No data in `data/`, data openly available, phase 2:** heated channel (passive scalar), stably stratified
  channel, Ekman layer, oscillating Stokes layer and pulsating channel.
- **Not 1-D:** Taylor-Couette (the roll cells are not 1-D), and the skewed Couette-Poiseuille of Zhang 2024 (3-D mean).
- **Other physics, out of scope:** MHD and polymer drag reduction.

## 4. Grading

**Tiers.**
- **T1 (headline).** One integral per row, with a pass band.
- **T2 (profiles, reported beside the headline).** The error of U⁺(y⁺) or of the similarity shape, over fixed
  windows: y⁺ 30 to 0.15 Re_τ, plus the outer layer 0.15 to 1 in y/h. Two norms are given: the relative L2 error
  and the maximum error, each with its own band.
- **T3 (stresses, reported only).** uv⁺ and k⁺ against the DNS.

**Bands (T1).** The half-width is the largest of the following three, computed by a committed script from committed
numbers before any model is run on the row:
- (i) twice the reference's stated statistical uncertainty (95%);
- (ii) the spread between independent references for the same case, when two or more exist (for example
  Lee-Moser against Hoyas-Jiménez at matched Re_τ, or Hussein et al. against Wygnanski-Fiedler for the round jet);
- (iii) a floor: 1% for DNS drag, 2% for experimental drag, and for spreading rates the min-max range of the cited
  experiments.

Every band carries its source of width (i, ii or iii). A sensitivity table reports how many rows flip at half and at
twice the band.

**Outcome per row.** Pass (inside the band), marginal (inside twice the band), or fail. The signed error is always
printed so that the sign pattern across Re is visible. Unconverged counts as fail (the 2% two-grid rule).

**Definitions recorded per row.** For example C_f from the wall gradient against the momentum balance, δ_ω against
y_1/2, or the virtual origin. Each row's definition matches its reference's definition.

## 5. Calibration and blindness

- Each standard model's calibration flows are declared from its defining paper, which is read, not remembered:
  - S-A 1992: flat plate, mixing layer, plane wake, (2-D) jet.
  - k-ω 2006: Wilcox's free-shear and boundary-layer set.
  - SST 1994/2003: flat plate, APG and free shear.

  A pass on a calibration row is reported apart.
- Our rules: every new B1D row that no committed script has run a Principle variant on is "never seen". Rows our
  earlier scripts did run are marked seen, with the script named:
  - rotating channel and pipe, curved channel and annulus (`rotcurv.py`);
  - rough wall (R39, R49);
  - sink flow (`turbmom_selfsimilar_r86.py`);
  - compressible (R42).

  That marking is made by a committed tool from `git log` and `grep`, before any of our rules is scored.
- The sealed vault `heldout1` stays sealed: channel Re_τ 8016 and 10000, radial free jet, radial wall jet,
  asymptotic suction BL, and sink flow at two K. It is opened only when the owner decides to score a frozen rule.
- A second sealed set is drawn now from the new B1D rows, about 20% of flows chosen by a committed seeded draw before
  anything is run. Its data directories are not read by any session that develops a rule.

## 6. Weighting and the headline

- **Score of a flow:** the share of its rows passed.
- **Score of a family:** the mean of its flows' scores.
- **Headline:** the mean of the family scores.

Also reported:
- rows passed and flows passed (fully passed, i.e. every row);
- a bootstrap interval over flows;
- the T2 pass share;
- the calibration and never-seen split per column.

## 7. Solvers

- **Solver of record: SU2**, built from source as now, with S-A, k-ω 2006 (patched) and SST (`SST_OPTIONS= V1994m`,
  the TMR variant). Setups:
  - **F1 and F2:** the streamwise-periodic slab already built for v8. The pipe is a 1° wedge.
  - **F3:** `ROTATION_RATE` in a rotating frame for the spanwise-rotating channel and the rotating pipe; the curved
    channel as an azimuthal annulus slab.
  - **F4:** transpiration walls set as inlet and outlet markers with the wall-normal velocity, a no-slip tangential
    component, and the mass balance closed.
  - **F5:** `WALL_ROUGHNESS` with each model's extension.
  - **F6:** the compressible solver with isothermal walls and a body force.
  - **F7:** self-similar rows have no 1-D SU2 form. SU2 runs each as a spatially developing 2-D (or axisymmetric)
    case long enough to reach similarity, and S is read over the similar range.
  - **F8:** sink flow as a 2-D converging channel.
  - **F9:** not SU2; an ODE integration of each model's own k and ε (or ω) equations, which is exact for homogeneous
    shear.
- **In-house 1-D solvers** (`rans1d`, `sa`, `komega`, `cpflow`, `freeshear`, `compressible`) cross-check every row
  that both can run. A disagreement above 1% is a finding to diagnose, not to average.
- **New in-house work, all behind options so that defaults stay bit-identical:**
  - SST in 1-D;
  - a transpiration term V dU/dy;
  - the swirl equation for the rotating pipe;
  - the homogeneous-shear ODE driver.
- **Verification before validation.** Each SU2 setup first reproduces a published code-to-code result where one
  exists: TMR flat plate (done), TMR channel-like cases, and the TMR mixing layer. Each in-house standard model
  reproduces its SU2 twin on F1 within 1%.
- **Every number:** two grids within 2%, a committed log reproduced by `tools/verify_logs.py`, and long runs through
  `tools/run_resumable.sh`.

## 8. Data work

- Each new row goes through `turbmom-find-target`:
  - the source is read, not remembered;
  - the quantity and its definition;
  - the stated uncertainty;
  - a second independent source where one exists.
- The survey's citations are unverified, and none enters a band until checked.
- New data directories carry the citation and the conversion script.
- Papers are registered in `papers.md`, and their PDFs go to the owner's Drive when lawful.

## 9. Order of work (after the GATE)

1. **Freeze the B1D row list, definitions, band rule, weights and the sealed draw.** Commit them, then judge GATE and
   referee, because this restates the bar.
2. **Targets and bands for every row**, with a committed script and log.
3. **SU2 setups and verification:** F1, F2 and F6 first, then F3, F4 and F5, then F7 and F8.
4. **In-house cross-checks**, with SST-1D added.
5. **Score S-A, k-ω 2006 and SST:** T1, T2 and T3, with the two-grid rule.
6. **Publish the B1D tables**, and the README split into 1-D, 2-D and 3-D.
7. **Our rules are not run** until the owner says so.

## 10. Known limits stated now

- **Rotating channel and annulus have integral data only.** No profile tier there.
- **Free-shear rates depend on initial conditions.** The bands are ranges and say so.
- **Homogeneous-shear anisotropy is a structural failure of every linear eddy-viscosity model.** It is reported,
  never scored.
- **Roughness rows test each model's roughness extension,** not the base model.
- **The B1D bands differ from v7's ±3%,** so v7 scores do not carry over. The bar is expected to move for every
  column.
