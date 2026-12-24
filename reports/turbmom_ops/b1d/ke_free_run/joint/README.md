# k-epsilon on the free-shear rows: read this with page.md

[page.md](page.md) was made once (05:30 UTC, 2026-12-23) and isn't edited. [Audit](../../../judge/b1d_ke_free_audit.md): **upheld with limits.** All five values, statuses and verdicts
stand; the judge's own solver gives the same rates within 6e-6 on all five rows, r = 0 included. The second code's fallback did not act on any of the four compared rows.

| Row | Error | Limit | |
|---|---|---|---|
| plane jet | +2.86% | 22.07% | pass |
| round jet | +31.72% | 12.95% | **fail** |
| plane wake | -21.93% | 30.32% | pass |
| mixing r = 0 | -9.84% | 20.00% | pass |
| mixing r = 0.6 | -17.10% | 20.08% | pass |

## What page.md gets wrong or leaves out

- **What is tested:** without walls every Launder-Sharma low-Reynolds-number term vanishes. These rows test the standard k-epsilon constants, not the wall treatment.
- **Calibration:** k-epsilon's rows carry no mark, which looks like "never seen". The right word is **unknown**; any of the five may be a calibration flow.
- "r = 0 was not compared: the second code does not settle there" stands under the S-A, k-omega and SST tables too. It is about k-epsilon's second code only.
- **Second edition of the limits:** SPEC section 13's text is missing above the tables. 67 of the 106 scored wall-bounded limits are the chosen floor and 20 of the 106 centres have
  no second route; these replace the page's "69 of the 108" and "25".
- "Wall-bounded 1-D" and "4 of 117 (5 run)" are the scorer's fixed text: no wall row is in this document. The column's wall rows were scored [elsewhere](../../ke_run1/README.md).
- "75.0%" for three columns isn't equality: k-omega misses the wake, SST and k-epsilon the round jet, and the figure is a mean over flows.
- The outcome was expected ([baseline_ke.md](../../baseline_ke.md) section 8), and all of it occurred. The largest difference between the codes is 7.8e-5 on the rows (7.9e-5 at r = 0.3).
- The joining tool was repaired minutes before it was used, with no independent check of the repair; the judge's rerun, byte for byte, came afterwards.

## May be said

- "On the five free-shear rows the published k-epsilon constants (Launder-Sharma; without walls this is the standard k-epsilon model) lie inside the limits on 4 of 5: plane jet
  +2.9%, plane wake -21.9%, mixing layer r = 0 -9.8% and r = 0.6 -17.1%. The round jet spreads 31.7% too fast, against a limit of 13%. The limits are the scatter of measured
  spreading rates. Not blind; whether these rows were calibration flows of the model is unknown."
- "With its wall rows it passes 20 of 115: 16 of 110 wall rows and 4 of 5 free-shear rows. The 13 roughness rows cannot run and count as misses. The two injection/suction rows
  are not run. Under the first edition of the limits it passes 16 of 117."

| Wall + free shear | k-epsilon | S-A | k-omega 2006 | SST | version 1 |
|---|---|---|---|---|---|
| of 110 + 5 | 16 + 4 | 26 + 1 | 25 + 4 | 18 + 4 | 29 + 1 |
| without the 13 roughness rows, of 97 + 5 | 16 + 4 | 20 + 1 | 22 + 4 | 15 + 4 | 29 + 1 |

## May not be said

Blind, predicted, accurate; any ranking from these totals, or "worse than SST" on 20 against 22 (SST passes three roughness rows that k-epsilon can't run); that the passes support the
Launder-Sharma wall terms; that the committed second code confirms r = 0; "complete"; anything about k-epsilon with a round-jet correction.
