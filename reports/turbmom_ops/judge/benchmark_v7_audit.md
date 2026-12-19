# Judge report: benchmark v7

JUDGE REPORT  mode=AUDIT (benchmark change)  item=benchmark v7 calibration/never-seen split  commit=42dd123d3ff7fa906d7a52969aaeb496ae5c46c4
VERDICT: NOT UPHELD

**Reason.** The Principle's own split now follows the earlier audit and the referee, and the tool reproduces it. But the README sets the three never-seen counts side by side when the columns were sorted at different levels: data set for ours, flow class for the references. That asymmetry is what produces the Principle's apparent never-seen lead.

**FINDINGS** (most serious first)

1. **The standard is not the same for the three columns, and the difference flatters ours.** All three declarations carry the same rule_of_assignment, and it adds "for a published model ... the outcome of its flow class" (principle-c1.md "The class level for published models is an addition"). The Principle is sorted at data-set level; k-ω and S-A at class level (W1/S1, 60 rows each, "ambiguous, counted"). I printed the per-row marks for all three columns from progress.chain_marks:
   - k-ω passes all three KKH fixed-wall rows, but they are calibration for k-ω only through the class-level W1.
   - **Class level applied to all three:** KKH is in the same wall class as the channel and Couette rows that were printed when κ, A and p were fitted. The Principle falls to 0/5, and every column reads 0.
   - **Data-set level applied to all three:** komega2006.json data_level says only the backward-step row was seen, giving k-ω 31/75. sa.json gives no data-set match, giving S-A 30/76.
   - Under either consistent standard, the README line "never-seen 3/8 / 0/6 / 0/7" (README.md progress block; tools/progress.py render_current) does not hold.
   - The asymmetry is disclosed only in a footnote clause, and principle-c1.md's own admission ("only the Principle has passes") does not reach the display.
2. **The rule's wording is misattributed.** The goal note draft (goal_note_draft.md, "The rule (referee's wording)") and principle-c1.md's heading present the class-level clause as the referee's wording. The referee's report has no such clause.
3. **S-A's calibration does not come from primary sources.** sa.json sources: Bin et al. 2023 §II, secondary. Two further entries are labelled "From memory, not read" (c_w2, c_w3, f_w) or rest on an unverified "secondary report" (jets). Each one only moves S-A rows into calibration.
   - **k-ω** relies on Wilcox 2008, which the helper read, but the book that sets α, β* and β_o was not read. Counting C_lim's backward-step row as calibration is correct: Wilcox made that choice with Driver-Seegmiller in view. It has no effect on the pass counts, because every column fails the row.
4. **The "refuses otherwise" check works at family level only.** chain_marks compares per-family lo/hi totals, not rows. In a scratch copy I swapped the base marks of kkh:CP1 and couette509, a row no later result touches. The tool printed Principle never-seen 2/8 without refusing. R116's per-row `counts` lists exist and are not compared. With the committed files, every row agrees: I checked 76 rows × 3 columns against the declarations and R116 counts, with 0 mismatches.
5. **"Fitted once" is still claimed after the audit said it may not be.**
   - The regenerated block still says "each fitted once on a reference flow and then frozen" (README.md:29; progress.py line kept in this commit).
   - goal.md:76 says the same, and the goal note draft does not list it for correction.
6. **The goal note drops the main reason.** Its three reasons omit "the scripts were committed with or after their runs", which is the direct breach of condition 2 ("committed before the fit"). principle-c1.json fitted_once keeps it. "q and c fitted with earlier companions" is not itself a breach of fitting once. The note does say that principle-c1 predates the rule and is kept with no refit.
7. **What does hold for principle-c1.**
   - A5 has been revised: all 11 free rows are calibration, and xe0 now decides only S:plane_wake.
   - KKH is the fixed-wall rows only, with the v3 exclusion and its known misses (+11%, +55%) named.
   - The scope sentence is present.
   - The split is 40/68 (up to 44) against 3/8. I reproduced it.
   - The headline numbers (39/42%, family rows, k-ω 38%, S-A 30%) are unchanged. In a scratch copy, `progress.py --write` reproduced the README byte for byte, and tests/test_progress.py passed 17/17.

**WHAT THE RESULT MAY CLAIM**
- The Principle passes 3 of the 8 rows its own record shows were never seen: the three KKH fixed-wall rows, one data set at Re_τ about 150, and 0 of the 5 separated rows.
- Its calibration rows score 40/68, up to 44.
- The headline is unchanged.

**WHAT IT MAY NOT CLAIM**
- Any comparison of never-seen counts between the Principle and k-ω or S-A.
- That the references have no never-seen passes, except under a standard that would also take away the Principle's.
- That principle-c1 was "each fitted once".
- That the class-level rule is the referee's.

**NOT CHECKED**
- What Wilcox 2008 and Bin 2023 actually say. The PDFs are not in the repository.
- Whether the SA1992 paper shows jets or the wall jet.
- No verify_logs replays: no validation script changed.
- The progress_history and RESTART drafts, beyond reading them.

**Files:**
- /tmp/claude-0/s/755704392552/scratchpad/v7_42dd123/reports/turbmom_ops/constants/calibration/{principle-c1,komega2006,sa}.json
- /tmp/claude-0/s/755704392552/scratchpad/v7_42dd123/reports/turbmom_ops/constants/calibration/goal_note_draft.md
- /tmp/claude-0/s/755704392552/scratchpad/v7_42dd123/tools/progress.py
- My check script: /tmp/claude-0/s/755704392552/scratchpad/judge_v7/check.py
