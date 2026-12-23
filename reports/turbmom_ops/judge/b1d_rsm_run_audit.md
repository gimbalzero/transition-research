JUDGE REPORT  mode=AUDIT  item=B1D column SSG/LRR-omega, wall rows  commit=12fffdab

**VERDICT: UPHELD WITH LIMITS.** The scores reproduce from the sealed records: 15 of 112 passed (second edition), 11 of 112 on the same rows under the first edition. No pass depends on a pending replay or on a part that failed the residual reading. The page's text needs corrections before it is quoted.

## FINDINGS

1. **(limits) The first two lines of `column.md` can be read backwards.** "15 of 112 rows passed (...), 13 of them rough rows it cannot run" reads as if 13 of the 15 passes were rough rows. The 13 belong to the 112 and all count as fails. The page's "11 of 114" is on a different row set; on the same 112 rows it is also 11.

2. **(limits) "Possibly a coarse-grid state" is wrong as a description of the seven rows that carry it.** The label follows the earlier ruling's wording for "(a) no", but the records show no such state:
   - Rotating channel Ro 2.7 (both walls), rotating pipe N 2 and N 4: all 18 solves failed (2 starts, 9 grids). There is no converged state at all.
   - Rotating channel Ro 2.1 (both walls): 17 of 18 failed; one start converged on 400 cells only.
   - CPQS C6000a: start 1 has an accepted pair (100, 200); start 2 failed on every grid.
   - They are "unconverged". The page should say so plainly.

3. **(limits) CPQS C6000a is a start and grid outcome, not a model miss.**
   - The earlier start, printed beside, converged from both starts to 524.845. That is -0.16% against a 0.5% limit, so inside.
   - Start 1 of the counting run gives -0.15%.
   - The rule was fixed before opening, so "unconverged", a fail, stands. The total is not 16. The page must say this beside the row.

4. **(limits) The page misstates one failed part.** It calls per-wall 008 (Couette-Poiseuille CP3) "a solve in the accepted grids".
   - The failing solve is start 1 on 100 cells. Start 1's accepted pairs are 400/800 (fixed wall) and 800/1600 (moving wall).
   - `rsm_holes_check.txt` also says "failing solve in the pair: no".
   - The source is `accepted_pair_cells`, a union over rows and starts.

5. **(limits) False coarse-grid states did occur in the rows. The page shows the numbers without saying so.**
   - CP3 fixed wall, start 1: 128.1 and 134.9 on 100 and 200 cells, then 152.96.
   - Rotating pipe N 0.25, start 2: 0.0079 on 100 cells, then 0.0161.
   - Other 100-cell values in the annulus and curved-channel rows are also far off. All are outside the accepted pairs.

6. **(limits) Several passes are thin or non-discriminating.**
   - Superpipe 4af passes at +2.86% against 2.88%.
   - Corenflos moving wall passes at -5.39% against 5.63%.
   - Four passes fail under the first edition: Superpipe 4af and 8f, Corenflos moving wall, Cheng Re 4000.
   - KKH CP2 moving wall passes under an 8.4% limit while its fixed wall fails (+1.00% against 0.91%).
   - All six Superpipe rows pass while all six pipe rows fail at -2.5 to -2.9% in U_b+, about +5 to +6% in friction. The Superpipe passes are therefore not evidence of accurate pipe friction.

7. **(minor) Stale or confusing text.**
   - The scorer's "69 of the 108" and "25 centres" remain in the tables; the note above them corrects this.
   - "Results may be called converged 1-D scores" stands although seven rows are unconverged.
   - `baseline_rsm.md` still opens with "No row of the benchmark is solved and no target is read".
   - The check file says C6000a was "replayed no". Its replay came in later at d1df8612, before opening: identical, largest residual 1.1e-14.
   - "5.8%" is a mean of family pass shares, not an error. It should not be quoted without that explanation.

8. **(minor) The opening order rests on commit times only.** Seal 05:43:31, part 032 check 05:44:04, column 05:44:38. I found no sign of an earlier look, but the repository cannot exclude one. The publication is not in `publishes.jsonl`, because the join tool does not write there.

## RULINGS

**1. Order and freeze: met.**
- All 105 parts are written (39, 26, 24, 6, 10). Every record matches its seal and its run-list hash.
- 99 of 105 parts are replayed, all identical, none with a non-positive node. The six not replayed are the named long ones: run 1 parts 027, 028, 032, 033 and per-wall parts 016, 017.
- Part 032 went through the frozen check before opening.
- No file under `tools`, `src` or `tests`, and no target, limit or SPEC text, changed between af5dbb2 and 12fffdab. The column was committed once, and nothing follows it on the branch.
- I reran the join tool. `answers.json`, `notes.md` and `column.md` came out byte-identical.

**2. Records against page: they agree.**
- My own scoring from the records gives 15 pass, 77 fail, 7 unconverged and 13 cannot run. My check of the answers against the counting records found no mismatch.
- Using the finest grid's value instead changes no verdict.
- The six rows with a pending replay are all "unconverged" and add no pass. A replay can test nodes only for Ro 2.1; the other four rows have no converged solve to test.
- If a replay differs, the row becomes "pending the judge" and family and total counts are withdrawn until ruled. The 15 passes themselves would not be touched. The page should state this consequence; now it says only "pending".

**3. The four parts that failed the residual reading: right that their rows stand.**
- Both starts agree, finer grids to 3200 confirm the values, and no failure is on the finest grid.
- All seven rows are fails anyway: +11.7%; -0.68% and +31.9%; +9.1% and -1.7%; +19.1% and -4.8%. No pass rests on them.
- The page must keep the failures listed, correct finding 4, and say that all seven rows are fails. For the sink parts, the failing 200-cell solve of start 2 really is in the accepted pair.

**4. Independent values: confirmed.** I wrote my own solver from the published equations. Where it did not converge I used the repository's second code on 400 nodes.

| Row | Column | Check | Code |
|---|---|---|---|
| Pipe Re_tau 1972, U_b+ | 20.3168 (finest 20.3210) | 20.3205 | mine, 400 cells |
| Rotating channel Ro 0.45 | 1315.35 / 867.36 | 1315.14 / 867.22 | mine, 400 |
| Rotating channel Ro 0.9 | 615.95 / 430.76 | 615.85 / 430.63 | mine, 400 |
| Rotating pipe N 0.25 | 0.0160725 | 0.0160713 | mine, 400 |
| Rotating channel Ro 1.2 | 418.40 / 353.54 | 418.26 / 353.48 | second code |
| Rotating channel Ro 1.5 | 336.77 / 315.94 | 336.71 / 315.91 | second code |
| Rotating pipe N 1 | 0.0056908 | 0.0056891 | second code |
| Curved channel R 6 | 0.0029296 / 0.0050966 | 0.0029285 / 0.0050946 | second code |
| Curved channel R 3 | 0.0025021 / 0.0046830 | 0.0025011 / 0.0046812 | second code |

The largest difference is 0.04%. My solver did not converge fully on the plane channel, rotating channel Ro 1.5, rotating pipe N 0.5 and N 1, or curved R 6. I do not count those runs as checks.

**5. What a reader may conclude.**
- **Rotation:** 0 of 17 pass. The model responds to rotation, but too strongly. Wall friction velocity is 6 to 9% low at Ro 0.45 and 13 to 38% low at Ro 0.9 to 1.5. The pipe is +12% and +7% at N 0.25 and 0.5, then -39% at N 1. Above that there is no converged answer. The five other columns mostly miss by far more, in the opposite direction.
- **Curvature:** 1 of 10 passes. Convex errors run +0.4 to +15.3%, concave -5 to -12%. On most of these rows that is smaller than the other columns. The one pass, convex R 6 (+0.40%), sits between +1.6% at R 3 and +5.7% at R 10. It is a crossing, not evidence that curvature is right.
- **Moving walls:** plane Couette 0 of 6 (-4 to -8%). Couette-Poiseuille 8 of 16; six of those eight are CPQS and Cheng cases, where only one wall is scored.
- **Low Reynolds number:** not good. Channel Re_tau 186 is -4.3% and open channel 181 is -4.4%, the worst of their families.

**6. By family.** Rows passed, over the 110 rows without injection/suction. V1 is version 1.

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

- SSG/LRR passes: Superpipe (all six), KKH CP2 moving wall, Corenflos Poiseuille-type moving wall, CPQS C3000a, C6000b, C12000a and C12000b, Cheng Re 4000 and 6000, curved convex R 6.
- All three standard models (S-A, k-omega, SST) miss 63 of the 110 rows. SSG/LRR passes 4 of them: CPQS C3000a, Cheng Re 4000, Cheng Re 6000, curved convex R 6. Version 1 passes 5 of the 63, and so does k-epsilon.
- Three rows are passed by this column alone: the two Cheng rows and curved convex R 6.
- Without the 13 rough rows it passes 15 of 97. SST also passes 15 of those 97.

**7. Exact words**

*May be said:*
- "SSG/LRR-omega passes 15 of the 110 wall rows compared here (11 under the first edition's limits). On the same rows S-A passes 26, k-omega 2006 25, SST 18, k-epsilon 16 and version 1 29. Thirteen of the 110 are rough-wall rows it cannot run, counted as fails; seven more are unconverged."
- "On most rotating and curved rows its error is smaller than that of the eddy-viscosity models, but it passes 0 of 17 rotating rows and 1 of 10 curved rows."
- "It passes 4 of the 63 rows that all three standard models miss."

*May not be said:*
- that 13 of its passes are rough rows;
- that transporting the stresses solves, or predicts, rotation or curvature;
- that the model is laminar, or has no solution or two solutions, on the unconverged rows;
- that C6000a is a model miss, or that the total is 16;
- that Couette flow, moving walls or low Reynolds number are captured;
- that the Superpipe passes show accurate pipe friction;
- that a stress-transport model in general fails: this is one published model with its wall treatment, in 1-D;
- "5.8%" as an error;
- that the rows were blind or that the rotation rows are unseen by the model. Its outer pressure-strain terms are SSG's, which `baseline_rsm.md` says were partly fitted to rotating homogeneous shear.

## WHAT I RAN
- Seal and run-list hash checks on all five record directories.
- My own scorer on the sealed records, both editions, and a comparison of counting runs with earlier-start runs.
- The join tool, compared byte for byte.
- The column's eight test files: 41 passed.
- My own solver, and the repository's second code on five rows.
- A parser over the published pages of the other columns on origin/claude/upbeat-ptolemy-prz23u.

## NOT CHECKED
- The residual replays: I read the lists and did not repeat them. `tools/verify_logs.py` was not run; I read the tails of four second-code comparison logs.
- Independent values for the annulus, Couette, Couette-Poiseuille, open channel, supersonic and sink rows. My plane-channel attempt is not a check.
- The published equations against the original papers. My solver uses the same equations as the page, so it does not test the page's reading of the source.
- Other models' records: I took their published statuses as they stand.
- The targets and limits themselves.

## DISCLOSURES
- **Injection/suction:** I used the two rows only to check counts by script, and `data/channel_injection_suction` stayed closed. `column.md` prints those rows. My filters removed their lines, but my scorer's totals include them, and the 110 and 112 counts together allow an inference about them. Quote only one of the two counts. The held-out set was not touched.
- The second-code and own-solver runs were on scored rows, after publication, as the task allowed.
- I read the earlier rulings, and tested their conclusion on the failing parts against the records.
- A folder named `wt` from other work already existed in the scratchpad, at another commit. My first command changed into it and only listed files and history; I left it unchanged. My own worktree and scripts are removed. Nothing was committed or pushed.
