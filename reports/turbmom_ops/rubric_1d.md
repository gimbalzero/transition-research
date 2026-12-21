# The 1-D grading rubric: every row, its standing, and what it does not cover

Written 2026-12-21 for the owner's question: is the 1-D rubric full enough to rely on, and could a paper title say
"all flows"? Marks are the official v7 reading (Result 116 chain), printed by `tools/progress.py` `chain_marks` at
c7fb4c4. ✓ pass, ✗ fail, ? undecided (counts as failed in the headline). "cal" means the row's data set was used, or
in view, when the Principle's six constants were set (`constants/calibration/principle-c1.json`); "seen-free" means it
was not. "1-D" here means a flow solved as an ordinary differential equation across the layer: fully developed
(wall family), self-similar (free shear), or marched in x one 1-D slice at a time (boundary layers, which are closer
to 2-D).

## 1. The rows on the bar (71 of 76; the 5 separated rows are 2-D and not listed)

### Wall family: 26 rows, fully developed, truly 1-D. Band ±3% of DNS

| Flow | Re_τ | Quantity | Principle | k-ω (2006) | S-A | Constants saw it |
|---|---|---|---|---|---|---|
| Channel | 186, 550, 934, 2000, 4179 | drag | ✓✓✓✓✓ | ✗✓✓✓✓ | ✓✓✓✓✓ | cal |
| Pipe | 496, 1132, 1972, 3027, 6008, 12055 | drag | ✓✓✓✓✓✓ | ✓✓✓✓✓✓ | ✓✗✗✗✗✗ | cal |
| Open channel | 181, 541, 994, 1996, 3009, 6010 | drag | ✗✓✓✓✓✓ | ✗✓✓✓✓✓ | ✓✓✓✗✓✗ | cal |
| Plane Couette | 170, 258, 509, 989, 1033, 1975 | drag | ✗✗✗✗✗✓ | ✗✗✗✗✗✗ | ✗✗✗✗✗✗ | cal |
| Couette-Poiseuille (KKH), fixed wall | CP1, CP2, CP3 | Re_τ fixed wall | ✓✓✓ | ✓✓✓ | ✗✗✗ | seen-free |
| **Total** | | | **20/26** | **18/26** | **10/26** | |

The KKH moving-wall side (3 rows) is printed by the scorecard but excluded from the bar; the Principle fails 2 of
them (+11%, +55%).

### Boundary-layer family: 34 rows, marched (quasi-1-D)

| Flow | Stations | Band | Principle | k-ω (2006) | S-A | Constants saw it |
|---|---|---|---|---|---|---|
| ZPG boundary layer, marched from Re_θ 677 | Re_θ 1007, 1421, 2001, 2537, 3032, 3274, 3626, 3969, 4061 | C_f ±3% DNS | ✗✗✗✓✓✓✓✓✓ | ✓✓✓✓✗✗✗✗✗ | ✗✗✓✓✓✓✓✓✓ | cal |
| APG, 5 LES cases (b1n, b2n, m13n, m16n, m18n), x = 600 | 5 | C_f ±5% LES | ✗✗✗✗✗ | ✗✗✗✗✗ | ✗✗✗✗✗ | cal |
| APG, same 5 cases, x = 1500-2300 | 20 | C_f ±5% LES | 16 ✓, 4 ? | 2 ✓ | 10 ✓ | cal |
| **Total** | | | **21/34 (up to 25)** | **6/34** | **16/34** | |

### Free-shear family: 11 rows, self-similar or marched

| Row | Band | Principle | k-ω (2006) | S-A |
|---|---|---|---|---|
| Plane jet spreading S | 0.100-0.110 | ✗ (0.181) | ✓ | ✗ |
| Round jet spreading S | 0.086-0.102 | ✗ (0.124) | ✓ | ✗ |
| Plane wake spreading S | 0.060-0.105 | ✓ | ✗ | ✗ |
| Plane wake, marched | 0.060-0.105 | ✓ | ✗ | ✗ |
| Mixing layer r = 0, 0.6, 0.9 | 0.06-0.11 | ✗✗✗ | ✓✓✓ | ✓✓✓ |
| Wall jet S; y_m/y_1/2 | 0.073-0.081; 0.13-0.17 | ✗✗ | ✗✗ | ✗✗ |
| Ratio S_wake/S_plane jet | 0.55-1.05 | ✗ | ✓ | ✓ |
| Ratio S_round/S_plane | 0.82-1.0 | ✗ | ✓ | ✗ |
| **Total** | | **2/11** | **7/11** | **4/11** |

All 11 are calibration rows for the Principle.

## 2. Is the rubric sound enough to rely on? What is wrong with it

1. **Almost every 1-D row is a calibration row for the Principle.** Of the 71 rows above, only the 3 KKH fixed-wall
   rows were never seen by its constants. A 100% on these rows would show the rule can be made to fit them, not that
   it predicts. A paper needs rows the frozen rule has never seen, scored blind.
2. **Rows are not independent.** The wall family is 5 flows; Couette counts six times, pipe six times. The BL family
   is two data sets (one DNS ZPG, one LES APG family).
3. **Mostly integral numbers.** Drag, C_f, spreading rate. No row scores a velocity profile, a stress profile or the
   location of a peak. A rule can pass every row with wrong profiles.
4. **Bands set by us.** ±3%, ±5% and the free-shear ranges were chosen in this project; the outside review of the
   rows (`external_review_brief.md`) is still open.
5. **Not yet on the solver of record.** These marks are in-house; the SU2 re-score of the wall rows (v8) is part
   done and paused. The in-house 1-D wall solver is cross-checked by an independent Dedalus solve (d5c6449).

## 3. 1-D flows not on the bar

### Data already in the repository, no bar row

| Flow | Directory | Why it matters |
|---|---|---|
| Couette-Poiseuille, other data sets | `couette_poiseuille_cheng2023`, `_zhang2024`, `_corenflos`, `_cpqs` | many more wall-stress splits; tests the Couette miss |
| Couette-Poiseuille moving wall (KKH) | `couette_poiseuille_kkh` | printed but excluded |
| Channel with wall injection/suction | `channel_injection_suction` | wall transpiration |
| Spanwise-rotating channel | `rotating_channel_dns` | system rotation, the classic eddy-viscosity failure |
| Axially rotating pipe | `rotating_pipe_dns` | swirl |
| Curved channel | `curved_channel_dns` | streamline curvature |
| Annulus (axial and azimuthal) | `annulus_dns`, `annulus_wang2026` | wall curvature; held-out check only |
| Superpipe to high Re | `superpipe_mckeon2004` | Re extrapolation |
| Sink flow (favourable gradient, equilibrium) | `sink_flow_spalart1986` | FPG has no row at all |
| Rough wall | `rough_wall` | every wall flow's boundary condition |
| Compressible channel and pipe | `compressible_dns` | held-out check only |
| Homogeneous shear | `homogeneous_shear_*` | the simplest test of a stress rule (0-D) |
| Round wake, plane jet in co-flow, temporal jets | `round_wake_johansson2003`, `plane_jet_coflow`, `plane_jet_temporal*` | more free-shear rows |

### Sealed blind set (`vault/heldout1`, 9 targets, never revealed)

Channel at Re_τ 8016 and 10000 (U_b⁺); radial free jet and radial wall jet (spreading); asymptotic suction boundary
layer (Re_θ, H12; two suction rates); sink flow (C_f at two K). These are the only true blind 1-D tests on hand.

### No data, no row

Heated or stratified channel (scalar and buoyancy), Ekman layer, oscillating (Stokes) layer and pulsating pipe,
Taylor-Couette, relaminarising flows, high-Re adverse gradient (no open data), non-Newtonian, MHD.

## 4. Can the paper say "all flows"?

No. `coverage.md` already rules that a title may name the covered classes and may not say "all flows". Even 71/71
here would be a claim about five wall flows, two BL data sets and seven free-shear flows, most of them used to set
the constants. What would support a strong 1-D title: (a) the bar rows passed, (b) the blind vault and the
not-yet-scored flows in section 3 frozen as rows before the rule is scored on them, then scored once, (c) rotation,
curvature and FPG rows passed, since they are the known failures of every eddy-viscosity rule.
