JUDGE REPORT  mode=GATE  item=principle-c1r (version 1 + D90 revision 2)  commit=009438f6

**VERDICT: FROZEN WITH LIMITS. GO WITH CONDITIONS (section 7) for one scored run of the 7 rows.**
The rule, constants, solver, grids and scoring are fixed and reproduce. Four things don't stand as written: the launch command would be refused, the register is not up to date, the pipe-miss attribution is not earned, and the seven-row prediction is not blind for the pipes.

**Disclosure.** While listing the row fields I meant to hide the centres, but `row_source_value` got through. I have therefore seen the centres and limits of the 7 rows. I solved no row. I print no centre, and I make no comparison with one. Nothing below rests on them, except that I know the page's two channel limits are not the frozen values. **The prediction's numbers must stay exactly as committed at 009438f6.**

**FINDINGS, most serious first**

1. **decides (launch). The launch command can't run at this commit.**
   - `b1d_v1r_rows.py` sets its default run list to `reports/turbmom_ops/b1d/v1r_runs.jsonl`. That file is not in the tree.
   - `ledger_of` refuses a list that doesn't exist, so the run would stop even with a permission file. The page doesn't say so.

2. **decides what a miss may be called. "It is the outer flow, not the wall condition" (sections 4 and 6) is not earned.**
   - The outer flow is shared with smooth pipes, so I solved version 1 on smooth pipes off the rows and compared at equal R⁺:

   | R⁺ | U_b⁺ above Prandtl's law | above McKeon 2005 |
   |---|---|---|
   | 2.8·10³ | +0.12 | +0.20 |
   | 2.4·10⁴ | +0.23 | +0.50 |
   | 9.8·10⁴ | +0.28 | +0.68 |

   - The predicted rough excess is 0.48 to 0.58. At R⁺ 2.4·10⁴ the smooth excess is about half of that by one law and nearly all by the other. Even the smooth excess mixes the outer flow with κ and B₀.
   - B_s **is** the wall form's constant. The same miss disappears with B_s 7.92 to 8.02, so "no choice of δ consistent with B_s = 8.5 removes it" is circular.
   - The page itself gives the zero plane, also part of the wall form, up to 5% at R/k_s 15.
   - Section 4 at least adds "together with κ and B_s". Section 6 drops even that.

3. **limits. The prediction is an interpolation around the rows, and the pipe part is not blind.**
   - The script solves at R/k_s ± 7% and Re_τ ± 8% and takes the middle. `lessons.md:106` says never to do this. SPEC section 9 doesn't use those words, but it says off-row solves report "agreement between codes, not distance from data". This log prints the distance from Nikuradse's law.
   - The rule's side of the rows is therefore known already. The closed formula ln(R/k_s)/κ + 8.5 − 3.2 gives the five pipe errors within 0.1 point, without interpolation.
   - Nikuradse's law is his own summary of the pipe data, and B_s comes from the same pipes. Only the scatter about the law is unknown.
   - **What follows:**
     - The run confirms bookkeeping and scatter; it is not a test of prediction.
     - Any change of form or constant from now on is a new version with these rows counted as seen.
     - It does not block the run: the form was fixed on 2026-12-22 (87bbeda0), before these solves (054fa0d, 2026-12-23). The later code changes are the guard and a source term for manufactured solutions.

4. **limits. The falsifiers can be read two ways, and they are looser than the table.**
   - "Errors that don't shrink from R/k_s 15 to 252": reading A compares the two ends, reading B needs every step to shrink. Neighbouring rows differ by 0.3 to 0.7 points and the assumed scatter is ± 2%, so under B scatter alone could falsify it.
   - An error outside its stated range is not listed as falsifying, for pipes or channel. A channel row could miss its range widely, with the opposite sign, and still count as "pass, as predicted".
   - The ranges merge prediction uncertainty with measurement scatter, and give no numerical error. No committed script computes them. The upper end at R/k_s 15 (−5) doesn't follow from −7.9 + 2.

5. **limits. The page's limits are not all the criterion.**
   - The five pipe limits, 2%, are right.
   - "About 0.7" and "about 0.8" for the channel are the author's estimates, not the frozen values. The frozen scorer reads `w` from `rows.json`, and that alone decides.

6. **limits. The disclosure is incomplete.**
   - "Input values of all 13 rows" includes the pipe rows' k_s⁺ (quoted in D90 revision 1, section 8). With Re and R/k_s, k_s⁺ gives a rough λ.
   - The channel note that was read lies in the same record as the centre and the authors' own ΔU⁺. "Not seen" can't be checked. I found nothing that contradicts it.

7. **limits. The result page lacks required text.**
   - The row tool bypasses `b1d_publish.py` and doesn't print the "Second edition" text that SPEC section 13 wants directly above the tables.
   - It says nothing of the R/k_s 126 rule (a verdict that a 0.46% lower centre would flip is "undecided"), nor of the unconfirmed limits at 30.6 and 60.

8. **limits. No baseline is given.** `run3/README.md` has S-A 6, k-ω 3 and SST 3 of the 13 roughness rows. The predicted 2 is below all three.

9. **minor. "At least 5% from every row" is wrong for one solve.** The smooth half at Re_τ 920 is 1.5% from a plane-channel row. The guard missed it because it was asked under "rough_channel". It is version 1 on its own calibration flow, so it exposes nothing new.

**1. Earlier findings on revision 2**

| # | State |
|---|---|
| 1 | met (Ap is listed, and now declared false for the channel source) |
| 2, 3, 4 | met |
| 5 | nothing owed |
| 6, 7 | met |
| 8 (register) | **met in part:** the nine earlier lines are in; the solves in section 6 are not |
| 9 | met (code and test read) |
| 10 | stands, and is said |
| owed | seven-row prediction exists, with findings 3 to 5; the gate is this report |

**2. Smooth rows: confirmed**
- `X.solve` equals `V.solve` bit for bit on 11 wall flows of my own, off the rows, on two grids, two starts and two tolerances. For the Couette-Poiseuille forms I rely on the committed log.
- The solver files, everything they import, the runner, adapter, scorer, row map, row files and frozen inputs have the same hashes as at 19a3702.
- **Running only the 7 rows is right.** SPEC's "scored on every row" is met by identity, and that must be said.
- **The count must be stated like this,** with N the rows passed here:
  - "30 + N of 115, final check not run: 19 + N of 63 calibration rows, and **11 of 52** outside them."
  - The 11 are the same passes as version 1's 11 of 65. The denominator falls only because 13 rough rows became calibration rows. "Stays as in version 1" hides this.
  - Beside it, on the same 52 rows: S-A 14, k-ω 9, SST 11. Add the version count and M.

**3. Freeze: holds**
- No frozen file is changed. The tool imports the frozen step-2 limit, status logic, permission check and scorer. Grids, tolerances and the held rule are SPEC's.
- Without a permission file `start --run-rows` is refused, tested with the solver disabled. A direct part call stopped earlier, at the missing run list.
- The 30 tests pass. The two v1r logs and five earlier rough logs reproduce.
- **The registry's place is acceptable,** as for version 1. It must be said that `tools/constants.py` doesn't check it; only a test binds the values.
- Ingredients: 7 constants, one of them new (B_s), plus three declared choices: the zero plane, the unchanged length, and the row class.

**4 and 5. Prediction and naming**
- It is falsifiable at verdict level, but weak: the pipe misses are close to certain from textbook laws.
- **A gain may be called** "N of 13 roughness rows pass, all calibration rows".
- **A pipe miss may be called** "the combination of B_s = 8.5, the supplied k_s and plane, κ and the unchanged outer flow fails on these pipes; which part is not identified".
- **Neither may be called** a prediction, evidence for or against the wall form alone, a failure of the outer flow, or progress outside the calibration list.

**6. Register: all 65 count**
- SPEC counts solving a candidate on a flow "in any solver … whether or not the point is a row". There is no exemption for agreement solves.
- The 45 count by the register's own practice of counting cases. Strictly, only 18 of them are on section 3 flows; the other 27 are rough Couette, rough annulus and unlike walls. Enter 45 and say so.
- The 18 are more than agreement, because they were compared with the flow's published laws. The 2 stand-ins count. Second-code repeats add nothing.
- **Missing from the proposal:** the paper estimates in `rough_zero_planes.md`, partly at the rows' own R/k_s: 15 for the pipes and 3 for the channel. SPEC counts paper work.
- **Total 83.** M goes from 582 on the coordinator's branch to 665.

**7. Conditions for GO**
1. An empty `v1r_runs.jsonl` is committed at the default path before the launch.
2. The 83 are in `versions.md` before the launch.
3. The page is corrected on findings 2 to 6, on the count in section 2 and on the baseline. **The predicted values, ranges and pass/miss calls are not touched.** One reading of the "shrink" falsifier is fixed, and errors outside the stated range are reported as prediction misses.
4. SPEC section 13's text, the R/k_s 126 rule and the baseline stand above the published tables.
5. These git blobs are unchanged at the launch commit, or it comes back here: `b1d_v1r.py` 129dc9b3, `b1d_rough.py` d5426683, `b1d_v1r_rows.py` 7ad93cf6, `principle-c1r.json` 5f691dcd, the check log 1303e3d2. The frozen version 1, runner, scorer and row files also stay unchanged. If condition 4 is met inside the row tool, only that difference comes back.
6. The permission names that commit, the model `v1r` and one output directory. There is one run, published whatever it gives, then an audit.

**NOT CHECKED**
- Any row's solution, and any scores file or `data/channel_injection_suction`. I did read the README pages of runs 3 and v1_free for the published counts.
- The Couette-Poiseuille and free-shear flows with cases of my own.
- The second code line by line, Nikuradse and Yang at first hand, the full test suite, and a second processor class.
- Whether the registry would really fail in `constants/`.

**My own solves, for the register if wanted:** version 1 only, on smooth flows: 11 bit tests, 4 smooth pipes compared with two printed laws, and 4 smooth channels. I also repeated the two stand-ins. My worktree is removed; nothing was committed or pushed.
