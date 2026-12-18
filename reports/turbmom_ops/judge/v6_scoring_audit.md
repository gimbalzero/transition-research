JUDGE REPORT — AUDIT — v6 scoring change
JUDGE REPORT  mode=AUDIT  item=benchmark v6 (tools/progress.py; commits 2d8f4ce, 86b8b45, 8d5b534)  commit=8f10d9e
VERDICT: UPHELD WITH LIMITS

The code reads `validation/turbmom_r116_rescore.json` as described, and every number shown recomputes. But the owner_switch overrides the PASS gate with no way back if the replay fails. Several labels in generated and committed files are wrong. The test suite for the bar now fails.

FINDINGS (most serious first)
1. **The owner_switch never turns off on a failed replay.** At `tools/progress.py:162` the gate is `verified(...) or b.get("owner_switch")`. I ran it in memory with the R116 verification row changed to FAIL. The bar still shows the v6 reading, still prints "541 of 542 replay jobs are identical". Only a PASS row removes the sentence. The owner's earlier waiver (404c938, `second_opinion.md`) made the switch conditional: "When the R116 replay passes, the bar switch goes ahead". 86b8b45 goes ahead before that. The later owner decision is recorded in committed files (goal.md dated note, verification.md row), so the deviation is declared. But it has no end condition if the replay fails.
2. **"541/542 identical" cannot be checked from the repository.** No replay log, comparison file or `verify_r116.md` is committed. The branch `claude/r116-replay` does not exist locally or on origin. The count exists only as prose in `verification.md`, RESTART.md and the JSON note.
3. **"Well inside their band" is overstated.** This is the owner_switch text in `progress_benchmark.json` and the README block. The three cells fed by the pending job (`S-A|zpg|None|{"zpg_dx":0.005}|m100`, which I traced to S-A zpg:3626/3969/4061 only) are band-edge candidates by construction. Their V values are 1.53, 2.23 and 2.28 against ±3, with m of 0.014, 0.0070 and 0.0060 and u of 0.0017, 0.0026 and 0.0028. If all three flipped, S-A would fall by about 2.2 points. The headline would not change.
4. **The "corrected inflow for every model" claim is false for the K columns.** The README progress block says "corrected inflow of Result 115 for every model", and the JSON note says "APG inflow of every column is clipped". But R116.md:241 says the K columns are re-reads of R113, with F8 off. R115 §B touched only Principle, Result 61, k-ω and S-A. K1, K2 and K2B enter the best-rule pool and the README table (K2B 29.5%) on the other convention.
5. **R116 contradicts itself.** At HEAD R116.md still says "Not claimed: … anything on the bar, the scoreboard or the README" (§H), while its status line, edited in 86b8b45, says the bar shows it. The judge's R116 audit limits list the same item.
6. **The progress tests fail.** `pytest tests/test_progress.py` at HEAD: 5 failed, 5 passed. I reran it in a scratch copy at 86b8b45 and got the same 5 failures. The test file is unchanged across all three commits. Because of the switch, the v3/v4/v5 code paths can never be reached, and `test_current_reading_r113` asserts 32.6 but gets 39.2.
7. **The planner labels the reading wrongly.** `reports/turbmom_ops/planner.md:5` reads "39.2% (benchmark v6, reading of Result 113)". At 2d8f4ce it read "32.6% (benchmark v6, reading of Result 113)", a v6 label on a v5 number. `planner.py --check` passes, so the label comes from the generator.
8. **The F8 convention was chosen after the outcomes were known.** The coordinator set F8 at 2d8f4ce after R113, R115 and R116 had all been read. The effect: Principle 32.6 → 39.2, S-A 32.7 → 30.5, and the order against k-ω reverses. The stated reason, a harness defect confirmed by R115 (verification PASS), is a physical one. This is a declared limitation, not undeclared peeking.
9. **The README bar does not follow the 8d5b534 goal rules.** The rules require the bar to name the frozen set and to report calibration-row passes separately (goal.md:23-26). The bar does neither. goal.md:78 admits that the calibration rows of `principle-c1` are not yet declared. The registry text (`constants/principle.json` path.method) still describes v5/R113.
10. **The bar shows only part of the uncertainty.** "Up to" covers only UNDECIDED candidate cells. It leaves out non-candidate cells that fail only on tags: R61 S:mix0.6/0.9, which would put R61 at 40.16, and 11 S-A cells, which would put S-A at 38.56. The margin over k-ω is 1.59 points, about 2.2 BL cells. The README states that margin; the bar block does not.

VERIFIED
- `progress.py --check`: current.
- Every displayed value equals P_lo/P_hi in the JSON: Principle 39.22/42.16, k-ω 37.63, S-A 30.47, R61 34.87/35.61, K2B 29.53/30.49. Family counts match.
- The 86b8b45 diff of `progress.py` is limited to the gate and the pending sentence. The 8d5b534 diff is display wording only; the numbers do not change.

WHAT THE RESULT MAY CLAIM: the bar shows R116's P_lo/P_hi exactly, as an owner-authorized provisional display, on the F8-on reading of four columns.

WHAT IT MAY NOT CLAIM:
- A verified reading.
- That the replay matched, beyond the uncommitted count.
- That every model uses the corrected inflow.
- A robust lead over k-ω, or any placement of S-A.
- That the three pending cells are "well inside" their band.

NOT CHECKED: I did not rerun the R116 rescore replay (about 30 CPU-h). I did not check the history of the Principle's constant fits. The CITATION and RESTART wording I checked only by grep.

Paths: /home/user/transition-research/tools/progress.py, /home/user/transition-research/reports/turbmom_ops/progress_benchmark.json, /home/user/transition-research/reports/turbmom_ops/planner.md, /home/user/transition-research/reports/turbmom_results/R116.md, /home/user/transition-research/tests/test_progress.py
