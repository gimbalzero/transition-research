# How far each model is from passing, by family of flow

**Use:** every decision on direction cites this table. It may choose a family of flow. It never sets a constant or a form, and it shows no single error.
Made by `python tools/b1d_distance.py --write` from the committed answers and the current limits; the final-check flow is left out.
"Near" is a miss within twice the limit. The published score files stay the record; for rows held or not run, read them.

<!-- table -->
| Family | Rows | Ours: pass / near / far / no answer | Ours outside its calibration rows | Best other model | Rows no model passes | No model passes, one is near |
|---|---|---|---|---|---|---|
| channel | 5 | 5 / 0 / 0 / 0 | 0 of 0 | 4 (k-omega) | 0 | 0 |
| pipe | 6 | 6 / 0 / 0 / 0 | 0 of 0 | 4 (k-omega) | 0 | 0 |
| Superpipe | 6 | 6 / 0 / 0 / 0 | 6 of 6 | 6 (S-A, k-omega, SST, SSG/LRR) | 0 | 0 |
| open channel | 6 | 4 / 1 / 1 / 0 | 0 of 0 | 5 (k-omega) | 1 | 1 |
| annulus axial | 12 | 0 / 2 / 8 / 2 | 0 of 12 | 6 (S-A) | 5 | 2 |
| couette | 6 | 0 / 0 / 6 / 0 | 0 of 0 | 0 (none) | 6 | 0 |
| couette poiseuille | 16 | 5 / 6 / 3 / 2 | 4 of 11 | 8 (SST, SSG/LRR) | 2 | 1 |
| rotating channel | 12 | 0 / 0 / 12 / 0 | 0 of 12 | 1 (k-epsilon) | 11 | 0 |
| rotating pipe | 5 | 0 / 0 / 5 / 0 | 0 of 5 | 0 (none) | 5 | 0 |
| curved channel | 10 | 0 / 0 / 10 / 0 | 0 of 0 | 1 (SSG/LRR) | 9 | 2 |
| rough wall | 7 | 2 / 0 / 5 / 0 | 0 of 0 | 4 (S-A) | 3 | 1 |
| compressible channel | 4 | 1 / 1 / 2 / 0 | 0 of 0 | 1 (S-A, k-epsilon) | 2 | 0 |
| compressible pipe | 3 | 1 / 0 / 2 / 0 | 0 of 0 | 2 (k-epsilon) | 1 | 0 |
| sink flow | 6 | 1 / 1 / 4 / 0 | 1 of 6 | 1 (S-A, SST, k-epsilon) | 5 | 2 |
| plane jet | 1 | 0 / 0 / 1 / 0 | 0 of 0 | 1 (k-omega, SST, k-epsilon) | 0 | 0 |
| round jet | 1 | 0 / 0 / 1 / 0 | 0 of 0 | 1 (k-omega) | 0 | 0 |
| plane wake | 1 | 1 / 0 / 0 / 0 | 0 of 0 | 1 (SST, k-epsilon) | 0 | 0 |
| mixing layer | 2 | 0 / 2 / 0 / 0 | 0 of 0 | 2 (k-omega, SST, k-epsilon) | 0 | 0 |
| rough wall transitional | 6 | 0 / 0 / 0 / 6 | 0 of 0 | 3 (k-omega, SST) | 1 | 0 |
| **all** | 115 | 32 / 13 / 60 / 10 | 11 of 52 | 29 (k-omega) | 51 | 9 |

| Model | Pass | Near (within twice the limit) | Far | No answer | Pass on the rows outside OUR calibration list |
|---|---|---|---|---|---|
| ours (1r) | 32 | 13 | 60 | 10 | 11 of 52 |
| S-A | 27 | 22 | 66 | 0 | 14 of 52 |
| k-omega | 29 | 12 | 74 | 0 | 9 of 52 |
| SST | 22 | 12 | 81 | 0 | 11 of 52 |
| k-epsilon | 20 | 6 | 76 | 13 | 10 of 52 |
| SSG/LRR | 15 | 10 | 65 | 25 | 10 of 52 |
<!-- end -->

## Reading (coordinator, 2026-12-23)
- **Most to gain within known reach: annulus and Couette-Poiseuille** (28 rows). We pass 5 and are near on 8 more. S-A passes 6 annulus rows where we pass none; two models
  pass 8 Couette-Poiseuille rows. In both the two walls carry unequal stress, so ideas on unequal walls and supply across the layer aim here first.
- **Rotation and curvature** (27 rows): none passed by us, one each by two other models. Work here needs new physics, not a better version of a known model.
- **Plane Couette** (6 rows): no model passes or is near one. That suggests a missing mechanism; the table does not show which.
- 51 of the 115 rows are passed by no model; one is near on 9 of those. No known model shows that a full pass is possible.
- Outside our calibration list we pass 11 of 52, S-A 14. This number, not the total, says whether a new version is better.
