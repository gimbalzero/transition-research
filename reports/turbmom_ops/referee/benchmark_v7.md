# Referee report: benchmark v7 calibration/never-seen split

REFEREE REPORT  item=benchmark v7 (calibration/never-seen split beside the README bar)  commit=6a6d9b4f88a4bb1f323a6d081e1945eca1258e82  judge_report=reports/turbmom_ops/judge/benchmark_v7_audit_rev1.md (with benchmark_v7_audit.md)
VERDICT: CONCUR WITH ADDITIONS

The split follows the stated rule for all three columns. I re-derived every count independently, the headline is unchanged, and the README block is generated exactly by the tool. However, the commit being shipped carries a rule clause the judge never read, and some claims need limits.

OWN READING (written before I read the judge reports)
1. **The counts, recomputed without `chain_marks`.** I worked from R116's per-family lo/hi totals and its DECIDED lists (validation/turbmom_r116_rescore.json), the base marks in validation/turbmom_scorecard_k.log (lines 20-48), and the R109/R113 changes.
   - S-A: wall 10 equals its 10 DECIDED-IN par rows, so its KKH and Couette rows fail by elimination. All 34 BL rows are never-seen. That gives 26/60, with 4/16 on calibration rows.
   - k-ω: channel186 fails (base ✗, not moved by R109 or R113), so calibration wall is 6 and never-seen wall is 12; BL is 6/34. That gives 18/55, with 13/21 on calibration rows.
   - Principle: KKH CP1 and CP2 pass in the base log and CP3 is DECIDED IN, so never-seen is 3/8. Calibration is 43-3 = 40, up to 47-3 = 44.
   - All of these match.
2. **One standard, KKH timing.** Every Principle fit and the wall-split rule were committed before the KKH data arrived. The fits were 46e2d60, 2a1edec, 8ba3477 and cfd6dbe; the wall split is 0bca321 and R32 is 87fd8e2 (16:35). The KKH data arrived at 633fdde (8 Dec, 17:02). So KKH is never-seen under clause (b).
   - The reference rows follow the stated date rule. I checked: channel2000 is same-year (2006); the plane wake, round jet and wall jet are mixed-date; the cylinder is excluded by the 2008 paper as read.
   - The verbatim referee quote matches referee/principle-c1_calibration.md:22.
3. **Display and tool.**
   - `progress.py` in a scratch copy reproduces the README block exactly, and tests/test_progress.py passes 20/20.
   - Mutation test: I flipped k-ω channel186 to ✓ in the base log. The tool refused ("base marks of k-w 2006 differ from turbmom_r106_verdict.json on rows ['par:channel186']").
   - Headline, family rows, k-ω 38% and S-A 30% are unchanged from main.
   - The reference lines are ordered by headline score, not by never-seen count. No ranking words are used.
   - The goal_note_draft matches principle-c1.json and the goal.md lines it cites.

JUDGE FINDINGS CHECKED (rev1, at 1083f9c)
1. **S-A free-shear dates are wrong:** CONFIRMED. sa.json at 1083f9c says "every free-shear compilation ... predates 1992". Against that: data/free_shear_agard/README_source.txt:5 cites Hussein, Capp & George 1994, and scorecard.py:105-106 cites Moser, Rogers & Ewing. Fixed at 6a6d9b4.
2. **No same-year rule:** CONFIRMED (data/channel_dns/README.md:3-5 dates the data Hoyas & Jiménez 2006/2008). Fixed by the new clause.
3. **Documents still owed:** CONFIRMED. goal.md:76/95, the progress_history row, RESTART.md, lines.json and the scoreboard are still owed.
4. **F2 paraphrase:** CONFIRMED at 1083f9c (principle-c1.md:20). Now verbatim.
5. **F4 refusal and README byte-identity:** CONFIRMED, by the tests and my own mutation test.
6. **First audit (42dd123, NOT UPHELD):** the verdict was warranted, since the class-level clause is gone. Its alternative counts (k-ω 31/75, S-A 30/76) are UNCHECKED.

MISSED BY THE JUDGE (none of these changes the verdict; together they limit what may be claimed)
- **The same-year/mixed-date clause was written after the rev1 judge saw the counts, and no judge has read it.** It holds S-A at 26/60, where the alternatives would give 27/63 or 27/65 (both disclosed). It only lowers the reference counts. It should be named as unjudged, or go back to the judge, before the coordinator applies the goal note.
- **"Lower bounds" is narrower than it reads.** It covers the columns' constants and the unread sources only. It does not cover benchmark conventions. F8 was chosen with every column's APG outcome known (progress_benchmark.json note), and under a reading that counts it, the references' APG rows would no longer be never-seen. The Principle's 3/8 is not affected.
- **Channel dates disagree with the data README.** The declarations' `dates` cite del Álamo & Jiménez 2003-2004 for channel 180/550/950. data/channel_dns/README.md names Hoyas & Jiménez 2006/2008 (and del Álamo 2003 only for Re 180). No count changes.
- **The README's "3/8" does not say near the number that 5 of the 8 rows have no solver.** The never-seen evidence is 3/3 on one KKH data set, wall family, Re_τ about 150; the claim must carry that scope.
- **Rev1 says the Principle's count is "the lowest of the three".** That is true in rows (3) but not as a fraction: 38% against k-ω's 33%. This is harmless only because no ranking is allowed.
- **goal_note_draft does not correct "benchmark v6" in the goal.md:95 tier-0 row.**

STORAGE: ok. Each judge file opens with its own header line ("# Judge report: benchmark v7" and "...v7 re-audit"), has one JUDGE REPORT block, and names 42dd123 and 1083f9c, which are the commits actually judged. 6a6d9b4 itself has no judge report.

NOT CHECKED: the content of Wilcox 2006, Spalart & Allmaras 1992/1994 and Bin 2023 (not in the repository); the pipe and Couette publication years beyond the declarations; no verify_logs replays (no validation script changed).

Paths: /home/user/transition-research/reports/turbmom_ops/constants/calibration/{principle-c1,komega2006,sa}.json, /home/user/transition-research/reports/turbmom_ops/constants/calibration/goal_note_draft.md, /home/user/transition-research/tools/progress.py. Scratch (read-only work): /tmp/claude-0/s/755704392552/scratchpad/referee_v7/w and /tmp/claude-0/s/755704392552/scratchpad/referee_v7/m (mutation copy).
