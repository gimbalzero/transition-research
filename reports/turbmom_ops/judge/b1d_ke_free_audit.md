JUDGE REPORT  mode=AUDIT  item=B1D k-epsilon, free-shear rows  commit=2a25adc6

**VERDICT: UPHELD WITH LIMITS.**
All five values, statuses and pass/fail calls stand: 4 of 5 inside the limits, round jet outside. My own solver, a different method, gives the same spreading rates within 6e-6 on all five rows, including r = 0. The limits are about the page's wording and two gaps in the opening record.

## RULINGS

**1. Order and freeze: UPHELD WITH LIMITS**

| Time (UTC, 23 Dec) | Event |
|---|---|
| 02:30 | run commit 7d320420 |
| 02:49–02:53 | five parts, one attempt each |
| 02:53 | records sealed (eb1f6d5) |
| 04:29 | solver replays complete |
| 04:36 | standard models published |
| 05:10–05:11 | second-code comparison |
| 05:24 | repaired joining tool (5310627) |
| 05:30:17 | merge 32b5d11 |
| 05:31:01 | page 2a25adc6 |

- `SHA256SUMS`, the run list, `compare.json` and the record files name the same five hashes.
- The solver and tool hashes in the records equal those of 7d320420. The three source files are unchanged at 2a25adc6.
- The six files in the sealed second-code folder match `second_code/SHA256SUMS`. Its source and tool hashes equal 181ddad7.

**2. Records against page: UPHELD (my own scoring)**

| Row | S | Error | Limit | Error/limit | Verdict |
|---|---|---|---|---|---|
| plane jet | 0.107998 | +2.86% | 22.07% | 0.13 | pass |
| round jet | 0.119869 | +31.72% | 12.95% | 2.45 | fail |
| plane wake | 0.063458 | −21.93% | 30.32% | 0.72 | pass |
| mixing r = 0 | 0.075647 | −9.84% | 20.00% | 0.49 | pass |
| mixing r = 0.6 | 0.069516 | −17.10% | 20.08% | 0.85 | pass |

- **Counts:** 2, 4 and 4 of 5 at half, one and two times the limit. The r = 0 pass at half the limit is marginal (9.84 against 10.00).
- **Grids:** every row is accepted on 400/800, with pairs within 3.9e-4 (limit 1e-3). The 3200-interval value moves S by at most 1.1e-4 and changes no verdict. There are no finer-grid labels.
- **Starts and tolerance:** the two starts agree to about 1e-15, and the tighter tolerance to 4e-15.
- **Correction:** at most 1.6e-10, so no row is held (limit 1e-5).
- **Residual:** at most 5.0e-8 (limit 1e-4). No solve was refused and no node is non-positive.
- **Standard columns:** all 15 answers and their column entries are identical to `run4/answers.json`.
- **Rerun:** the join gives `answers.json` and `page.md` byte for byte. Both value-free checks come out clean.

**3. Independent values: UPHELD (decides)**

I wrote a solver with zero ambient. It uses the stretched coordinate ds = dη/ν_t, which moves the edge to infinity, with ln k and ln ε and adaptive collocation. No repository code is in it.

| Row | Mine | Record, 3200 | Difference |
|---|---|---|---|
| plane jet | 0.1080013 | 0.1080011 | +2.1e-6 |
| round jet | 0.1198747 | 0.1198743 | +3.2e-6 |
| plane wake | 0.0634626 | 0.0634624 | +4.2e-6 |
| mixing r = 0 | 0.0756561 | 0.0756557 | +5.8e-6 |
| mixing r = 0.6 | 0.0695206 | 0.0695203 | +3.4e-6 |

- Each value is steady when my domain is lengthened.
- This closes the r = 0 gap numerically. The committed second code still has no value there.
- My solver uses the same model page, so a mistake on that page would not show. I re-derived the jet and wake momentum and scaling. The k and ε convection terms were derived at the first gate.

**4. The second code's fallback: it did not act, and no agreement is meaningless (decides)**
- I read the coordinator's replay tool (c8d52ab) and did not use it. I put my own marks into a copy of the second code in memory. They log every failed solve, not only the fallback line.
- On all four compared rows, both starts:
  - no solve failed anywhere in the procedure
  - the fallback was never reached
  - S is bit-identical to the sealed value
- With the fallback removed, S is again bit-identical.
- The related silent rule in `adapted()`, "an earlier pass still stands", needs a failed solve, so it did not act either.
- I set the module's `SEALED` flag from my script. I wrote no permission file.

## FINDINGS

1. (limits) **The repaired joining tool had no independent check before opening.** The first gate asked for a joining step "committed and checked". The second gate examined the version at 181ddad7 and asked for repairs. The repaired version (5310627) was used six minutes later, and I found no judge's check of it. My rerun closes this afterwards.

2. (limits) **The r = 0 sentence stands under the wrong columns.** `page.md` lines 445, 616 and 787 print "r = 0 was not compared: the second code does not settle there" under the S-A, k-omega and SST tables. It is about k-epsilon's second code only. A reader would take it as a defect of the other three.

3. (limits) **k-epsilon's calibration is hidden in its own rows.**
   - In lines 946–950 its "marks" are blank, while S-A and k-omega carry "fitted". The split table says "no label".
   - Read alone, that looks like rows the model never saw. The correct word is "unknown", and any of the five may be a calibration flow.

4. (limits) **The page never says which part of the model is tested.**
   - Without walls every Launder-Sharma low-Reynolds-number term vanishes (`baseline_ke.md` section 5).
   - These rows test the standard high-Reynolds-number k-epsilon constants. They are no evidence for the Launder-Sharma wall treatment.

5. (limits) **The second-edition text that SPEC section 13 requires above the tables is missing.** The page prints the superseded "69 of 108" and "25 centres". The run 4 audit found the same fault, and it was repeated here.

6. (limits) **Headings and counts mislead.**
   - "Wall-bounded 1-D" heads every table. "Results may be called converged 1-D scores on the wall-bounded 1-D rows" is printed, but no wall row is in the document.
   - "4 of 117 (5 run)" and "not run" for wall rows hide that this column's wall rows were scored elsewhere (16 of 110).

7. (limits) **"Headline 75.0%" for k-omega, SST and k-epsilon alike is not a finding of equality.**
   - The three fail different rows: k-omega the wake, the other two the round jet.
   - It is a mean over flows, not 4 of 5.
   - At r = 0.6 they lie at −18.3, −17.1 and −17.1% against 20.1%.

8. (limits) **The outcome was expected.** `baseline_ke.md` section 8 names the round jet too fast by a third to a half, the plane jet close and the wake too slow. All three occurred. The page discloses that the expectation existed, not that it was met.

9. (minor) **The largest difference is stated two ways.** The page gives 7.8e-5. The answers carry 7.9e-5 on both mixing rows, from r = 0.3, including the r = 0 row that was not compared.

10. (minor) **The second gate's report is committed together with the comparison output** (e5bffe3, 05:13). That the ruling came first rests on the README, not on git. The sealed hashes do match the judged commit.

11. (minor) **A narrower scope was committed after the judged one.** 13adeb6 left out r = 0.6. The run used the judged, stricter scope. The README does not mention the later version.

12. (minor) **The two value-free checks' output is described, not committed.** They reproduce.

13. (minor) **Stale text.**
    - `launch_ke_free.md` line 135 says the published model on these flows "has not been solved". Lines 29 and 180 still call jets and wake single-code.
    - The docstring of `b1d_ke_join.py` says the same.
    - The README says it "wasn't recorded" whether the fallback acted. That is now settled.

## WHAT MAY BE SAID
- "On the five free-shear rows the published k-epsilon constants (Launder-Sharma; without walls this is the standard k-epsilon model) lie inside the limits on 4 of 5: plane jet +2.9%, plane wake −21.9%, mixing layer r = 0 −9.8% and r = 0.6 −17.1%. The round jet spreads 31.7% too fast, against a limit of 13%. The limits are the scatter of measured spreading rates. Not blind; whether these rows were calibration flows of the model is unknown."
- "The round-jet miss is far larger than any numerical error."
- "A second code agrees within 0.008% on the four rows compared. The judge's own solver agrees within 0.001% on all five."
- **Total:** "With its wall rows it passes 20 of 115: 16 of 110 wall rows and 4 of 5 free-shear rows. The 13 roughness rows cannot run and count as misses. The two injection/suction rows are not run. Under the first edition of the limits it passes 16 of 117 (12 of 112 and 4 of 5)."
- At half and twice the limit: 13 and 26 of 115.
- Beside it, always shown split: S-A 26 + 1, k-omega 25 + 4, SST 18 + 4, version 1 29 + 1.
- Without the roughness rows, of 102: k-epsilon 16 + 4, S-A 20 + 1, k-omega 22 + 4, SST 15 + 4, version 1 29 + 1.

The other columns' counts come from the earlier audits.

## WHAT MAY NOT BE SAID
- Blind, predicted, accurate, unseen, or "wall-bounded" for these rows.
- That k-epsilon equals or beats SST or k-omega on free shear, or any ranking from the totals. SPEC bars comparing counts across families until the calibration labels are reconciled.
- That it is worse than SST on 20 against 22. SST passes three roughness rows that k-epsilon cannot run.
- That these passes support the Launder-Sharma wall terms, or that the wake pass (30% limit) or the r = 0.6 pass shows accuracy.
- "20 independent successes". The wall audit's limits on its 16 still hold.
- That r = 0 was confirmed by the committed second code, or that agreement of codes checks the model page or the 1974 paper.
- "Complete" or "all rows run".
- Anything about k-epsilon with a round-jet or other correction.

## WHAT I RAN
- My own scoring of the records, hash comparisons, and the comparison of the 15 standard answers.
- The join and both value-free checks again, in a scratch copy of 2a25adc6.
- The second code with my marks, and with the fallback removed, on four rows.
- My own solver on five rows and on r = 0.3, where it gives 0.0707628 against the second code's committed 0.070763.
- The first-edition free-shear centres and limits are identical to the second's.

## NOT CHECKED
- I did not solve the records again with the frozen first code; my own solver replaces that.
- The manufactured-solution, status, altered-model and replay logs, and the repository's tests, were read or cited, not rerun.
- The permission files, another processor type, the 1974 paper and the targets' sources.
- The 16 wall passes and the other columns' wall counts: taken from their audits.
- The value-free tool at c8d52ab was read, not run.

## DISCLOSURES
- No injection/suction data, held-out set, or stress-model or rotation-corrected record was opened.
- My first runs had failures: an input error in the fallback script, too-short domains on the mixing layers, and a first guess that failed on the round jet. Longer domains and continuation from the plane jet fixed them. No record value was used to steer a solve.
- I made no change in the worktree. Its branch moved on to 47161a1 while I worked.
- My scripts are in `/tmp/claude-0/s/755704392552/scratchpad/jaudit_ke` (`own.py`, `rj.py`, `mx.py`, `fb.py`). The scratch copy of the repository is deleted.
