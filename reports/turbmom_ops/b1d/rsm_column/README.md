# SSG/LRR-ω on the B1D wall rows: what may be said

Audit: [judge/b1d_rsm_run_audit.md](../../judge/b1d_rsm_run_audit.md), **upheld with limits**: the scores reproduce from
the sealed records and no pass depends on a pending replay or on a part that failed the residual reading. `column.md`,
`notes.md` and `answers.json` are as published at 12fffdab and are not edited; the corrections are below. **Quote the
counts from this page.**

> **Converged is not the same as right on a coarse grid.** Off the rows this solver converges, on both processor classes, to false states on coarse grids (seen on 100 to 400 cells), some with a node residual at round-off. A small residual therefore does not show that a value is right, and a large one in a component that symmetry makes zero does not show that it is wrong. The published values rest on the grid pair, the two starts and the finer grids to 3200 cells: for all 15 passes the starts agree and no finer grid moves the value. A false state shared by both starts on every grid to 3200 is not excluded. The records were made on AVX-512 processors; whether each row has the same status on AVX2 has not been tested.

## May be said (the judge's words)

- "SSG/LRR-omega passes 15 of the 110 wall rows compared here (11 under the first edition's limits). On the same rows
  S-A passes 26, k-omega 2006 25, SST 18, k-epsilon 16 and version 1 29. Thirteen of the 110 are rough-wall rows it
  cannot run, counted as fails; seven more are unconverged."
- "On most rotating and curved rows its error is smaller than that of the eddy-viscosity models, but it passes 0 of 17
  rotating rows and 1 of 10 curved rows."
- "It passes 4 of the 63 rows that all three standard models miss."

## May not be said (the judge's words)

- that 13 of its passes are rough rows;
- that transporting the stresses solves, or predicts, rotation or curvature;
- that the model is laminar, or has no solution or two solutions, on the unconverged rows;
- that C6000a is a model miss, or that the total is 16;
- that Couette flow, moving walls or low Reynolds number are captured;
- that the Superpipe passes show accurate pipe friction;
- that a stress-transport model in general fails: this is one published model with its wall treatment, in 1-D;
- "5.8%" as an error;
- that the rows were blind or that the rotation rows are unseen by the model. Its outer pressure-strain terms are SSG's,
  which `baseline_rsm.md` says were partly fitted to rotating homogeneous shear.

## By family (rows passed, of 110; the judge's table; V1 is version 1)

| Family | Rows | S-A | k-omega | SST | k-epsilon | V1 | SSG/LRR |
|---|---|---|---|---|---|---|---|
| Channel | 5 | 2 | 4 | 0 | 0 | 5 | 0 |
| Pipe | 6 | 1 | 4 | 0 | 3 | 6 | 0 |
| Superpipe | 6 | 6 | 6 | 6 | 2 | 6 | 6 |
| Open channel | 6 | 1 | 5 | 0 | 0 | 4 | 0 |
| Annulus | 12 | 6 | 0 | 0 | 2 | 0 | 0 |
| Couette | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| Couette-Poiseuille | 16 | 1 | 3 | 8 | 4 | 5 | 8 |
| Rotating channel | 12 | 0 | 0 | 0 | 1 | 0 | 0 |
| Rotating pipe | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| Curved channel | 10 | 0 | 0 | 0 | 0 | 0 | 1 |
| Rough, fully | 7 | 4 | 0 | 0 | 0 | 0 | 0 (cannot run) |
| Rough, transitional | 6 | 2 | 3 | 3 | 0 | 0 | 0 (cannot run) |
| Supersonic | 7 | 2 | 0 | 0 | 3 | 2 | 0 |
| Sink flow | 6 | 1 | 0 | 1 | 1 | 1 | 0 |
| **Total** | **110** | **26** | **25** | **18** | **16** | **29** | **15** |

## Corrections to the published text

1. **The rough rows are not passes.** The first lines of `column.md` can be read backwards. The 13 rough-wall rows are
   among the rows compared, and every one counts as a fail. The first edition's count on the same rows is 11.
2. **The seven rows labelled "possibly a coarse-grid state" are plainly unconverged.** The records show no such state.
   Rotating channel Ro 2.7 (both walls) and rotating pipe N 2 and N 4: all 18 solves failed (2 starts, 9 grids), so there
   is no converged state at all. Rotating channel Ro 2.1 (both walls): 17 of 18 failed; one start converged, on 400 cells
   only. CPQS C6000a: start 1 has an accepted pair (100, 200); start 2 failed on every grid.
3. **CPQS C6000a is a start and grid outcome, not a model miss.** The earlier start, printed beside, converged from both
   starts to 524.845, which is -0.16 % against a 0.5 % limit: inside. Start 1 of the counting run gives -0.15 %. The rule
   was fixed before opening, so "unconverged", a fail, stands, and the total is not 16.
4. **Per-wall 008 (Couette-Poiseuille CP3): the failing solve is not in the accepted pair.** It is start 1 on 100 cells;
   start 1's accepted pairs are 400/800 (fixed wall) and 800/1600 (moving wall). The page's "a solve in the accepted
   grids" is wrong for this part. For the two sink parts the failing 200-cell solve of start 2 really is in the accepted
   pair. All seven rows of the four failed parts are fails in the scores in any case (+11.7 %; -0.68 % and +31.9 %;
   +9.1 % and -1.7 %; +19.1 % and -4.8 %), so no pass rests on them.
5. **False coarse-grid states did occur in these rows**, all outside the accepted pairs: CP3 fixed wall, start 1: 128.1
   and 134.9 on 100 and 200 cells, then 152.96; rotating pipe N 0.25, start 2: 0.0079 on 100 cells, then 0.0161. Other
   100-cell values in the annulus and curved-channel rows are also far off.
6. **Several passes are thin or do not discriminate.** Superpipe 4af passes at +2.86 % against 2.88 %; Corenflos
   Poiseuille-type moving wall at -5.39 % against 5.63 %. Four passes fail under the first edition: Superpipe 4af and 8f,
   Corenflos moving wall, Cheng Re 4000. KKH CP2 moving wall passes under an 8.4 % limit while its fixed wall fails
   (+1.00 % against 0.91 %). All six Superpipe rows pass while all six pipe rows fail at -2.5 to -2.9 % in U_b+ (about
   +5 to +6 % in friction), so the Superpipe passes are not evidence of accurate pipe friction.
7. **If a pending replay differs**, its row goes to the judge as "pending the judge" and family and total counts are
   withdrawn until it is ruled; the 15 passes are not touched. Pending at publication: the rows of run 1 parts 027, 028,
   032, 033 and per-wall parts 016, 017, all unconverged. Only Ro 2.1 has a converged solve whose nodes a replay can test.
   Since: the replay of per-wall 017 is in (identical, no converged solve), and of per-wall 016, the Ro 2.1 rows
   (identical, one converged solve, node residual 1.9e-15, no non-positive node): 101 of 105 parts replayed.
   Since: run 1 parts 027, 028, 032 and 033 are in, all identical with no non-positive node (027 has one converged solve,
   node residual 1.9e-16; the other three have none, so no node of theirs was tested): 105 of 105 parts replayed, none
   differs, and nothing is pending.

Also stale in the published files: the scorer's "69 of the 108" and "25 centres" stand in the tables (the note above them
corrects the count); "Results may be called converged 1-D scores" stands although seven rows are unconverged; and
`rsm_holes_check.txt` says C6000a was not replayed, whose replay came in before opening (identical, largest node residual
1.1e-14). The judge's by-family list of passes and independent values are in the audit.
