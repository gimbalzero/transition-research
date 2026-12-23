JUDGE REPORT  mode=AUDIT  item=B1D version 1, free-shear rows and joined score  commit=ee884226

**VERDICT: UPHELD WITH LIMITS.** Every published number is right, and it is the frozen rule's own. The limits are on what page.md lets a reader conclude: above all, version 1's lead over the standard models comes from its own calibration rows.

| Item | Verdict |
|---|---|
| 1. Launch conditions | UPHELD (one test fails, minor) |
| 2. Records against page | UPHELD |
| 3. Checks | UPHELD |
| 4. Labels | UPHELD WITH LIMITS |
| 5. Claims | see the end |

## FINDINGS

**1. [limits] The comparison in the top table misleads without its split.** It shows version 1 at 30, k-omega 29, S-A 27 and SST 22 of 115. It splits only version 1. My count:

| | Version 1's 50 calibration rows | The 65 others | Free shear, of 5 |
|---|---|---|---|
| Version 1 | 19 | **11** | 1 |
| S-A | 7 | 20 | 1 |
| k-omega 2006 | 17 | 12 | 4 |
| SST | 8 | 14 | 4 |

- On rows outside its own calibration list, version 1 is last. Thirteen of the 65 are rough-wall rows it cannot run.
- Of the 24 passes on rows at least one standard model misses, 19 are its own calibration rows. Of the 5 that all three miss, 4 are. page.md says neither. My run 3 audit already asked for this.
- The 50 rows are version 1's calibration list. The other models have calibration rows of their own, so this split does not rank the models either.

**2. [limits] The "upper branch" sentence is not supported by the frozen equations as I solve them.**
- page.md repeats Result 50: other solutions exist, for example 0.111 for the plane jet. That value would *pass* (+5.7%), so a reader may think the miss depends on the branch.
- I scanned the edge condition, xi_e = c xi01, on 132 edge positions from 1.005 to 8 for both jets and the plane wake. It is met **once** in each, at the published value.
- The other values may belong to Result 50's code and grids. I did not run that code, so their origin is open.
- The scan does not cover the mixing layer. Its uniqueness remains unknown.

**3. [limits] The title "all rows run" is not true as written.** Of the 117 rows, 13 cannot run and 2 are held back. The next line says so, but the title will be quoted alone.

**4. [limits] Two wall misses are still unexplained on the page.** It explains the two annulus rows only. CPQS C12000a and the Corenflos intermediate fixed wall have no solution under the rule. These are failures of the rule, not numerical ones (run 3 audit, finding 4).

**5. [limits] Text lower down that is stale or wrong.**
- "69 of the 108" and "25 centres" are repeated under the tables. The top of the page corrects them.
- "Results may be called converged" stands over a column with four unconverged rows.
- "Reference columns absent: S-A (with f_t2), k-omega 2006, SST" refers to the scorer's document only. The page's own top table has these models.
- "single-code" beside the headline comes from the rough-wall rows it cannot run. All five free rows have a second code.

**6. [limits] The register is out of date.** `versions.md` still says "incomplete (free shear … not run)" and 29 of 110. SPEC section 9 says no score of our rule is quoted without the register.

**7. [minor] One committed test fails at this commit: 50 passed, 1 failed.** `test_the_page_has_a_place_for_the_audit_and_its_verdict` looks for the words "(fill in at launch)", which filling in the tick list removed. The launch commit has the same page lines, so it fails there too. No number is affected.

**8. [minor]** The reported round wake is off by **−91.9%**, about twice its limit. It is not counted, and the top of the page does not mention it.

## 1. LAUNCH CONDITIONS
- **Files:** solver, constants, statement, rows, limits, runner, adapter, publisher, scorer and second code are identical at run 3, at my difference check, at launch and at publication. SPEC is unchanged since the difference check.
- **Repairs between aa127792 and a262cb5c:** they do what findings 1 to 3 asked, and nothing else in the tool changed. No value of an unverified flow is shown, valueless rows keep their status, and comparisons are logged. None of these paths was used in this run.
- **Order:**

| Time (UTC) | Event |
|---|---|
| 04:36 | standard models published |
| 05:02 | their audit committed |
| 05:07 to 05:11 | version 1 run |
| 05:13 | records sealed |
| 05:14 | page published |

- The run list holds one version 1 free-shear run, 57c28baa94fa: seven starts, seven written.
- `tools/b1d_free_holes.py` was extra, and the page discloses it.

## 2. RECORDS AGAINST PAGE

| Row | Error | Limit | Verdict | Error over limit |
|---|---|---|---|---|
| plane jet | +72.7% | 22.1% | fail | 3.3 |
| round jet | +36.2% | 13.0% | fail | 2.8 |
| plane wake | −14.6% | 30.3% | pass | 0.5 |
| mixing r = 0 | −23.8% | 20.0% | fail | 1.2 |
| mixing r = 0.6 | −30.4% | 20.1% | fail | 1.5 |

- My own scorer gives 30/115, 19/50, 11/65, 29/110, 1/5, 24/108, 5/63 and 27/117, all as printed. The standard models' 27, 29 and 22 also agree.
- At half the limit version 1 passes 17 rows, at twice the limit 43. For free shear these are 1 and 3.
- Using the 3200-interval values changes no free-shear verdict.
- All seven record hashes match. The 112 wall answers are run 3's text byte for byte.
- Running `join` again gives both published files byte for byte.

## 3. CHECKS
- **States solved again:** all seven rows, start 1, five grids each. All 35 values are bit-identical to the records, and every state passes the check.
- **My own solver**, written from the statement with adaptive integration, against the published 3200-interval values:

| Row | Mine | Published, 3200 |
|---|---|---|
| plane jet | 0.1813715 | 0.1813715 |
| round jet | 0.1238982 | 0.1238982 |
| plane wake | 0.0694572 | 0.0694572 |
| mixing r = 0 | 0.0639419 | 0.0639421 |
| mixing r = 0.6 | 0.0583761 | 0.0583763 |

- **The −4.7e-17: right to pass.** At r = 0.6 on 400 intervals it is one node, the last one, where the stress must be zero. The largest value in the layer is 0.097. It is rounding, far inside the tool's 1e-12 allowance. The page's wording "≥ 0" omits that allowance.
- **Second code at r = 0: the agreement is real.** It gives 0.06394190 on 400 to 3200 intervals and from two other first guesses at 800. My solver agrees to about 1e-8. The printed 1.1e-4 is the first code's error on its accepted 400-interval grid.

## WHAT MAY BE SAID
- "Version 1 (principle-c1) passes 30 of 115 rows: 19 of its own 50 calibration rows and 11 of the 65 others. Thirteen rough-wall rows cannot run and count as misses. The final check, two injection/suction rows, is not run. Under the first edition of the limits it passes 27 of 117."
- "On the same 65 rows S-A passes 20, k-omega 12 and SST 14."
- "It passes one of five free-shear rows, the plane wake, whose limit is 30%. It misses the other four, although all five are its own calibration flows. The misses are far larger than any numerical error."
- "It spreads both jets too fast and both mixing layers too slowly."
- "Two codes and the judge's own solver agree on these values."

## WHAT MAY NOT BE SAID
- That version 1 beats, or ranks first among, the models on 30 against 29, 27 and 22.
- That free shear is evidence for the rule, a prediction or blind. Most of these errors were printed in SPEC beforehand.
- That the plane-wake pass shows accuracy.
- That the jet misses are a matter of branch choice, or that the mixing-layer solution is unique.
- "All rows run", "complete", or "converged" for the whole column.
- That every rule of this kind fails. Only this formula with these constants was tested.

## WHAT I RAN
My own scorer, my own solver and edge scan, the re-solve of all seven rows, the second code on four grids, `join` again, and the committed tests.

## NOT CHECKED
- Wall values were not solved again; they rest on the run 3 audit.
- The two version 1 logs were not replayed at the launch commit. They replayed OK at 9e282d98, and those files are unchanged.
- Start 2 was not solved separately; it is the same iteration.
- The permission file, the shard logs (hashed but not committed), another processor type, and the targets' sources.
- Result 50's code.

## DISCLOSURES
- I loaded the standard models' published answer files, which include their injection/suction rows. I dropped those rows and displayed nothing from them. `data/channel_injection_suction`, `ke_free_run` records and other sealed sets were not opened. A commit listing showed file names in `ke_free_run`.
- For the standard models' statuses I used the frozen scorer, cross-checked by my own code on every row with a single solve. There was no disagreement.
- The checkout is unchanged. My scripts are in `/tmp/claude-0/s/755704392552/scratchpad/jv1f` (72 KB): `score.py`, `own.py`, `redo.py`, `br.py`, `br2.py`.
