# Version 1's whole published score: read this with page.md

[page.md](page.md) was made once, 2026-12-23 ([launch page](../launch_v1_free.md), run 57c28baa94fa at 02e32b43), and isn't edited.
[Audit](../../judge/b1d_v1_free_audit.md): **upheld with limits; every number is right.** The limits are about what the page lets a reader conclude.

## The comparison, split as the audit asks

| Rows passed | Version 1's own 50 calibration rows | The 65 others | Total of 115 | Free shear, of 5 (inside the 50) |
|---|---|---|---|---|
| Version 1 | 19 | **11** | 30 | 1 |
| S-A | 7 | 20 | 27 | 1 |
| k-omega 2006 | 17 | 12 | 29 | 4 |
| SST | 8 | 14 | 22 | 4 |

- **Outside its own calibration list version 1 passes the fewest rows.** 13 of those 65 are rough-wall rows it can't run. The other models have calibration rows of
  their own, so the split doesn't rank them either.
- Of its 24 passes on rows that at least one standard model misses, 19 are its own calibration rows; of the 5 that all three miss, 4 are.
- At half the limits it passes 17 rows, at twice the limits 43.

## What page.md gets wrong or leaves out

- **"All rows run" isn't true as written:** of 117 rows, 13 can't run and 2 are held back for the final check.
- **The branch.** The page repeats Result 50's list of other solutions (plane jet 0.111, which would pass). The judge scanned the edge condition from 1.005 to 8 for both
  jets and the plane wake: it is met once, at the published value. The jet misses aren't a matter of branch. Whether the mixing-layer solution is unique isn't known.
- Two more wall misses have no number: CPQS C12000a and the Corenflos intermediate fixed wall have no solution under the rule. That is a failure of the rule.
- Four rows of the column are unconverged, though the scorer's text says "converged"; "69 of the 108" and "25 centres" lower down are out of date; "reference columns
  absent" is about the scorer's document only; "single-code" comes from the rough-wall rows, and all five free-shear rows have an agreeing second code.
- The round wake (reported, not scored) is off by -91.9%, about twice its limit.

## May be said

- "Version 1 (principle-c1) passes 30 of 115 rows: 19 of its own 50 calibration rows and 11 of the 65 others. Thirteen rough-wall rows cannot run and count as misses. The
  final check, two injection/suction rows, is not run. Under the first edition of the limits it passes 27 of 117." With it: "On the same 65 rows S-A passes 20, k-omega
  12 and SST 14."
- "It passes one of five free-shear rows, the plane wake, whose limit is 30%, and misses the other four, although all five are its own calibration flows. The misses are
  far larger than any numerical error: both jets spread too fast, both mixing layers too slowly."

## May not be said

That version 1 beats or leads the other models; that free shear is evidence for the rule, blind or a prediction; that the wake pass shows accuracy; "complete", or
"converged" for the whole column; that every rule of this kind fails.
