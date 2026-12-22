# DRAFT, NOT IN FORCE: amendment of the rows that cannot all be met

**DRAFT, NOT IN FORCE** until the judge has ruled. No frozen file, centre, limit or status is changed. The direction of
the three changes is the owner's, passed on by the coordinator; where the sources speak against it, this page says so.
Numbers: `validation/turbmom_b1d_target_consistency.log`; evidence: [target_consistency.md](target_consistency.md).
No model result was looked up, and what the draft does to any score was not worked out.

## Where the sources speak against the direction
1. **The reason given for the Couette-type rows holds at the fixed wall only.** There the two points nearest the wall
   need u_tau at least 11.7% and 9.2% above the table (U+ <= y+). At the moving wall the same test is satisfied; what
   fails there is that no single u_tau fits the profile, and that uses Couette DNS. The bound also depends on the
   wall position: 0.1 mm moves the first point's by about 10%. The reason text below therefore says which wall.
2. **The stress route is not independent at the fixed wall** (the source took u_tau there from <uv>), and its spread
   depends on which windows count. Taken here: the four windows about the centre of the gap. With the two half-gap windows
   the limits would be 5.2, 4.6 and 8.7% instead of 4.2, 4.6 and 7.2%.
3. **The Superpipe change goes against the text of SPEC part b**, which admits a reference within 2% of the row's
   parameter. The pipe simulations are compared by interpolation across gaps of up to a factor of 2.5 in Re. It needs a
   new exception, written out below. The contradiction it removes is narrow (one law misses by 1.13 to 1.24).

## Row count
| | Present | Proposed |
|---|---|---|
| Scored rows | 119 | **117** |
| Wall-bounded rows, `rows.json` | 108 | **106** |
| Distinct cases | 82 | 81 |
| Couette-Poiseuille rows | 18 | 16 |
| Rows before the final check | 117 | 115 |

## Replacement text for SPEC.md
**Status line:** "all **117** scored rows are FROZEN WITH LIMITS ... **106** wall-bounded rows".

**Section 3, Flows.** Couette-Poiseuille row: "| | Couette-Poiseuille, four data sets | **16** | Re_τ or u_τ on each wall
| ready |". "Ready" sentence: "**106 rows, 81 distinct cases**". Add to "Reported, never scored": "the Corenflos
Couette-type flow, both walls: the source gives one friction velocity for both walls; at the fixed wall its two points
nearest the wall lie above U⁺ = y⁺ by that value (it must be at least 9 to 12% higher, subject to the probe's position),
and no single value fits the moving wall's profile."

**Section 5, part b**, add at the end: "For a flow fixed by two numbers (plane Couette-Poiseuille: wall speed and flow
rate or pressure gradient), a reference is within 2% only if **both** are. One exception to the 2% rule: pipe λ and U_b⁺
rows that both the Superpipe experiment and the pipe simulations reach are compared by linear interpolation in ln Re_D of
one set to the other's row, and the difference, in the row's own quantity, counts in part b."

**Section 5, part c**, add to "A source against itself": "For Corenflos the route is the total stress ν dU/dy − ⟨uv⟩
fitted by a straight line over y/h 0–1, 0.1–0.9, 0.2–0.8 and 0.3–0.7 and extrapolated to each wall; no wall law is used."

**Section 5, count:** "On the **106** wall-bounded rows a sets **4** bands, a partial figure 2, b **23**, c **7** and the
floor **70**." **Table of rows set by w_c:** "this sets **seven** bands", with three lines added:

| Row | w_c | Route that sets it |
|---|---|---|
| Couette-Poiseuille Corenflos Poiseuille-type, fixed wall | 4.2% | stress balance |
| Couette-Poiseuille Corenflos intermediate, fixed wall | 4.6% | stress balance |
| Couette-Poiseuille Corenflos Poiseuille-type, moving wall | 7.2% | stress balance |

**Section 9:** "the other **115** rows"; "**115 of 115** is not a full pass"; "of **115**, final check not run"; "upheld
the pass on the **115**"; "their headline is also given on the **115**". The historical sentence "106 of the 108" stays.

**Section 11:** "Bands: closed for the **106** rows". **Section 13:** "**70** of the **106** bands are the chosen floor".

**Section 12**, new row: "Sections 3, 5, 9, 11, 13 (date of adoption) | 119 rows | 117 rows; limits of 10 rows widened |
the targets could not all be met (`target_consistency.md`, `../judge/b1d_target_consistency_audit.md`); no centre
changed; made without looking up any model's result".

## Replacement values for the limit files
`rows.json` and `bands.json` are generated (`tools/b1d_bands.py`, `tools/b1d_rows.py`); the values below are what the
tools must produce, here to six decimals. Centres do not change.

**Removed from the scored rows** (moved to `excluded`, reason as in section 3 above):
`cp_corenflos.Retau_fixed.couette_type.typcou4`, `cp_corenflos.Retau_moving.couette_type.typcou4`.

| row_id | field | present | new `w` (= the field) | `w_set` |
|---|---|---|---|---|
| cp_corenflos.Retau_fixed.poiseuille_type | w_c | 0 | 0.042452 | w_c (was w_iii) |
| cp_corenflos.Retau_fixed.intermediate_type | w_c | 0 | 0.045847 | w_c (was w_iii) |
| cp_corenflos.Retau_moving.poiseuille_type | w_c | 0 | 0.072068 | w_c (was w_iii) |
| superpipe.lambda.4af | w_ii | 0 | 0.028823 | w_ii (was w_i) |
| superpipe.lambda.8f | w_ii | 0.0142 | 0.031135 | w_ii (was w_i) |
| superpipe.lambda.11f | w_ii | 0.0318 | 0.039632 | w_ii |
| pipe.Ub.Re1972 | w_ii | 0.0090 | 0.015140 | w_ii |
| pipe.Ub.Re3027 | w_ii | 0 | 0.014220 | w_ii (was w_iii) |
| pipe.Ub.Re6008 | w_ii | 0 | 0.017522 | w_ii (was w_iii) |
| pipe.Ub.Re12055 | w_ii | 0 | 0.019638 | w_ii (was w_iii) |

`bands.md` follows from these. Code to change: `validation/turbmom_b1d_targets.py` prints the Corenflos routes;
`tools/b1d_bands.py` gets the pipe-Superpipe interpolation; `tools/b1d_rows.py` moves the two rows to `excluded`.

**Unchanged:** every KKH row (no reference is within 2% in both inputs, so part b gives nothing on either side), the
Couette rows, Superpipe 14f, 18f, 21f and pipe Re 496 and 1132 (not reached).

## Do the proposed limits remove each contradiction?
| Pair | Removed? |
|---|---|
| Couette-type rows against the Couette rows | yes, by taking them out of the score |
| Intermediate fixed against KKH carried to its flow | **no** (gap 1.40) |
| Poiseuille-type fixed against KKH carried | **no** (gap 1.33) |
| Poiseuille-type moving against KKH carried | was not one (0.28) |
| Superpipe against the pipe simulations | yes (one law 0.61 to 0.84) |
| Couette rows among themselves | nothing proposed (rule: contradictory; my reading: marginal) |

The two remaining KKH gaps come from a comparison that carries KKH across 3 to 5% in flow rate and speed ratio. It was
made after the audit, and SPEC has no part that turns it into a limit. Options for the owner: accept that a rule cannot
pass KKH CP3 fixed with the intermediate row, or KKH with the Poiseuille-type fixed row, or report those two Corenflos
rows as well.

## Not checked
Corenflos' thesis and paper, KKH's paper, hot-wire position and resolution corrections, and whether section 9's
calibration list is touched by the two removed rows.
