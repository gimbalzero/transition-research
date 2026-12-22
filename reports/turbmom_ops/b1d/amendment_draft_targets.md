# DRAFT, NOT IN FORCE: amendment of the rows that cannot all be met

**STOPPED on the final ruling** ([gate](../judge/b1d_target_amendment_gate_final.md), frozen with changes). Nothing has
been put into force. The table now generated, with the condition read literally, widens **11** rows, not the ruling's
14. Sections below still describe the table before that ruling (18 rows).

Read literally, "in the parameter and in its logarithm" tests the row source's own values with linear-in-Re as well as
linear-in-ln Re for one-input flows. Then three of the 14 are not widened: channel 934 (error 0.53% against its 0.50%),
pipe 1132 (1.29% against 0.86%) and pipe 3027 (0.52% against 0.50% for the Superpipe reference). A scratch run that
tests one-input flows in ln Re only (the variable the interpolation uses), and keeps both for the annulus radius ratio,
gives exactly the ruling's 14 rows and limits. Which reading is meant is the judge's to say.

**DRAFT, NOT IN FORCE.** No frozen file, centre, limit or status is changed. Rulings:
[first gate](../judge/b1d_target_amendment_gate.md), [second gate](../judge/b1d_target_amendment_gate2.md) (approved with
changes). Evidence: [target_consistency.md](target_consistency.md); numbers:
`validation/turbmom_b1d_target_consistency.log`. No model result was looked up.

**One change, at one gate; nothing is frozen in between.** It has two parts: **1** the wording and the set-aside case,
**2** the general part b and the one table of limits for all rows. Where they differ, the table (part 2) holds.

## 1. Wording and the set-aside case

**SPEC section 3, "Reported, never scored"**, add:

> A case is reported, not scored, when it contradicts independent sources beyond the limits left by a to c, and its
> source's own data contradict its tabulated value or the flow of section 2. All walls of the case go together. Its error
> is still printed. Its source sets no part b for other sources.
>
> Corenflos Couette-type flow, both walls: it contradicts the Couette rows by 24 to 26%, and no source-based limit covers
> that; fixed-wall points at y⁺ 11 to 57 need u_τ 11 to 16% higher, and no single value fits the moving wall; equal wall
> stresses need Re_q 4950, the table has 4800. At the fixed wall only, the two points nearest the wall also lie above
> U⁺ = y⁺ (by 11.7 and 9.2%); that depends on the probe's position and is not a ground by itself.

**Section 5, part b**, add: "For a flow fixed by two numbers, a reference is within 2% only if both are."

**Section 5, part c**, add: "Corenflos: ν dU/dy − ⟨uv⟩, straight-line fit over 0.1 ≤ y/h ≤ 0.9, extrapolated to each
wall." Other windows are variants of the route: their spread is printed as its uncertainty, not counted in w_c.

**Limits from the stress route** (all other limits come from the table in part 2)

| row_id | now | route | limit |
|---|---|---|---|
| cp_corenflos.Retau_fixed.poiseuille_type | 1.0% (floor) | 3.9% | 3.9% |
| cp_corenflos.Retau_fixed.intermediate_type | 1.0% (floor) | 0.7% | 1.0% (floor) |
| cp_corenflos.Retau_moving.poiseuille_type | 1.0% (floor) | 5.6% | 5.6% |

Spread of the stress route over other windows about the centre (nominal included): fixed Poiseuille-type 2.5 to 4.2%,
intermediate -4.6 to +0.1%, moving Poiseuille-type -7.2 to -5.6%.

**Counts**

| | Now | New |
|---|---|---|
| Scored rows | 119 | **117** |
| Wall-bounded rows | 108 | **106** |
| Distinct cases | 82 | 81 |
| Couette-Poiseuille rows | 18 | 16 |
| Rows before the final check | 117 | 115 |
| Set by: a / partial / b / c / floor (wall-bounded) | 6 / 2 / 18 / 4 / 78 | 4 / 2 / 31 / 6 / 63 |

**Other SPEC text:** status line "all 117 scored rows ... 106 wall-bounded rows"; section 3 Couette-Poiseuille "16" and
"106 rows, 81 distinct cases"; section 5 "On the 106 wall-bounded rows a sets 4 bands, a partial figure 2, b 31, c 6 and
the floor 63", "this sets six bands", with rows "Corenflos Poiseuille-type fixed wall 3.9%" and "moving wall 5.6%, stress
balance"; section 9 "117 rows" (before the final check) becomes "115" throughout, the historical "106 of the 108" stays;
section 11 "closed for the 106 rows"; section 13 "63 of the 106 bands are the chosen floor".

**Section 12**, new row: "Sections 3, 5, 9, 11, 13 | 119 rows | 117 rows; 18 limits widened | targets that could not
all be met; no centre changed. The author of the draft looked up no model's result; the coordinator had seen two models'
scores."

## 2. The general part b and the table of limits
Added to section 5, part b, replacing any exception for a single pair:

> An independent source of the same flow whose cases span the row in every input is also carried to the row by
> interpolation, printed with its uncertainty, and the difference counts in part b. This applies to every row,
> contradictory or not. No extrapolation. A source with a case set aside sets no part b for other sources.

**Table, every wall-bounded row but F4:** [amendment_bands_draft.md](amendment_bands_draft.md), generated by
`python tools/b1d_bands.py --general-b reports/turbmom_ops/b1d/amendment_bands_draft.md`. With the option off the tool
writes today's `bands.md` unchanged. It widens 18 rows and narrows none. Set by (104 scored rows, plus F4's two on the
floor): a 4, partial 2, b 31, c 6, floor 63.

### Choices made in applying the sentence
- **"Span in every input"** = the row's input point lies inside the convex hull of the source's cases. In one input that is
  the range. In two it is not the same as each input being inside its range: KKH's three (Re_w, Re_q) points lie almost on
  a line, both Corenflos non-Couette points are inside each range but far outside the triangle (barycentric weights of
  ±100), and a plane through the three gives fixed-wall Re_tau of 233 and 99 where the rows say 144 and 140. So KKH spans
  no Corenflos row. **The judge's provisional 6.8 and 7.1% therefore do not follow**: they need a bridge that
  extrapolates in the speed ratio.
- **The floor:** an interpolated reference widens a limit but does not take it below the floor, as SPEC already says of a
  figure reading. By SPEC's floor rule as written, pipe Re 496 would fall to 0.46%, annulus outer 0.5 to 0.91% and Cheng
  Re 6000 to 0.05%.
- **Sources taken:** Cheng's DNS cases from Re 1000 (no laminar, no LES); CPQS combined to zero residual stress; the full
  Superpipe friction file.
- **Not reached by any second source:** rotating channel, rotating pipe, curved channel, rough pipe and channel,
  supersonic, sink flow (keeps its present figure reading), KKH. Free-shear and transitional rows are built by another
  tool and are not in the table.

### The annulus: the sentence as written does not work there
| Row | Now | Under the rule | Interpolation uncertainty printed |
|---|---|---|---|
| inner 0.111, 0.2, 0.5 | 1.0% | 9.2, 16.2, 4.7% | 1.2, 6.5, 1.3% |
| outer 0.111, 0.2, 0.5 | 1.0% | 5.0, 2.9, 1.0% | 0.1, 0.5, 0.4% |

Wang has radius ratios 0.1, 0.5 and 1 only. The same interpolation applied to the **row source's own** values (0.111 and
0.5, to get 0.2) is wrong by +7.7% (linear in alpha) or +3.7% (in ln alpha) at the inner wall. So much of these widenings
is interpolation error, not disagreement between sources. **Proposed condition, not applied in the table:** an
interpolation counts only if its error, tested on the row source's own values at the same spacing, is smaller than the
difference it reports.

## Contradictions left
| Pair | With part 1 alone (not proposed) | With the whole change |
|---|---|---|
| Corenflos intermediate fixed against KKH carried | yes (4.7) | yes (4.7) |
| Corenflos Poiseuille-type fixed against KKH carried | yes (1.4) | yes (1.4) |
| Superpipe with pipe DNS | yes (1.05 to 1.22, the judge's figure) | no (0.57 to 0.80) |
| Annulus, radius ratio 0.1 | yes (5.2 to 5.6% against 1%) | row 0.111 is widened to 9.2 and 5.0%; row 0.048 stays at 1% |
| Rotating-pipe source at N 0 against the joint pipe law | no (0.66) | marginal (1.08): the joint law moves with the wider limits |
| Couette rows among themselves | recorded contradictory; one smooth curve meets all six (0.82) | the same |

"A full pass is possible" is not claimed.

## Not checked
Source papers of the annulus, Corenflos and KKH; hot-wire corrections; the free-shear and transitional rows under the
general sentence; section 9's calibration list against the two removed rows.
