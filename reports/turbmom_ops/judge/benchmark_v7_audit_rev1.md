# Judge report: benchmark v7 re-audit

JUDGE REPORT  mode=AUDIT (benchmark change, re-review)  item=benchmark v7 calibration/never-seen split  commit=1083f9cb74de7cc4359a54b6085d1b876aa3f91a
VERDICT: UPHELD WITH LIMITS

**Reason.** All seven findings from judge/benchmark_v7_audit.md are resolved or owed in a draft that says so. I found no row where the Principle and a reference are sorted by different standards, and no headline number changed. What remains are factual and wording faults in the reference declarations. Every one of them only lowers a reference's never-seen count.

**What I ran** (in a scratch copy at /tmp/claude-0/s/755704392552/scratchpad/judge_v7b/copy):
- `tools/progress.py --write` reproduces README.md byte for byte.
- `tests/test_progress.py`: 20/20 pass.
- My check script (/tmp/claude-0/s/755704392552/scratchpad/judge_v7b/check.py) compared 76 rows × 3 columns against chain_marks, R116 per-row counts and each declaration's row marks: 0 mismatches. Every calibration and never-seen list is disjoint and covers all rows.
- `git diff 956e5e7 1083f9c` on README and progress_benchmark.json: 39% (up to 42%), the family rows, k-ω 38% and S-A 30% are unchanged. Rows, bands and weights are untouched.

**Status of the earlier findings**
- **F1 (different standards per column): resolved.** The class-level clause is gone, and all three columns are sorted at data-set level (principle-c1.md:15-27). The split reproduces as Principle 3/8, k-ω 18/55, S-A 26/60. The display cannot be read as a never-seen lead for the Principle:
  - the Principle's count is now the lowest of the three;
  - README says "Each column's never-seen rows are a different set: read each line alone, not as a ranking";
  - the "How the number is made" paragraph repeats this.
- **F2 (rule credited to the referee): mostly resolved.** Only clause (b) is credited to the referee. Two small problems remain:
  - The quoted text "the governing choice first fixed in a commit showing the row's outcome" is a paraphrase in quotation marks. The referee wrote (referee/principle-c1_calibration.md:22): "the choice that governs the row was first fixed in a commit that showed that row's outcome".
  - The added words "or of its data set" are not marked as an extension. Only the extension to publications is.
- **F3 (S-A sources): resolved.** Every S-A entry has `verified: false`, and nothing is taken from memory. papers.md was updated to match.
- **F4 (refusal only at family level): resolved.**
  - chain_marks now refuses when a row differs from R106's committed_pass or from R116's per-row counts.
  - There are tests for the kkh:CP1/couette509 swap and for a status swap.
  - The rows no per-row check covers (the wall jet in every column, and S-A's KKH rows) all fail in the columns concerned. Any change to them would therefore break a family total, which is still checked.
- **F5 ("fitted once"): resolved in the generated block.** The phrase remains at goal.md:76, on main and on the branch, until the coordinator applies the draft. README.md:9 and :162 state the goal, not a claim about principle-c1.
- **F6 (main reason missing from the goal note): resolved.** goal_note_draft.md and principle-c1.md:53 now give it.

**Remaining findings**
1. **sa.json gets the free-shear data dates wrong.** Its constants[0] and ambiguous S1 entries say "every free-shear compilation behind our bands predates 1992". This is false by the repository's own record:
   - The plane-wake band (0.060-0.105) comes from Moser, Rogers & Ewing 1996/1998 (scorecard.py, S:plane_wake and S:wake_march source; R55).
   - The round jet includes Hussein, Capp & George 1994 (data/free_shear_agard/README_source.txt:5).

   Under the stated rule, S:plane_wake, S:wake_march, ratio:wake_jet, S:round_jet and ratio:round_plane are not "published before" S-A, so clause (c) does not hold for them. They were still counted as calibration. S-A passes ratio:wake_jet, so its never-seen count could be 27/65 rather than 26/60.
2. **The rule decides nothing for same-year or mixed-date data sets.** Clause (c) needs "published before"; never-seen needs "published after".
   - k-ω channel2000 uses Hoyas & Jiménez 2006, with statistics from 2008 (data/channel_dns/README.md). The book is also 2006. The row is counted as calibration with "data that predate the 2006 book", which is not shown.
   - k-ω passes this row, so the other reading gives k-ω 19/56.
   - The NASA hump (2004/2006) is the same case, but k-ω fails it, so the count does not change.
3. **Outside this commit, these still say v6 or are owed:** goal.md:76, the progress_history row, RESTART.md, lines.json and the scoreboard. principle-c1.md:124-132 discloses this.

**WHAT THE RESULT MAY CLAIM**
- The headline is unchanged.
- The Principle passes 3/8 never-seen rows: the KKH fixed-wall rows only, one data set, wall family, Re_τ about 150, and 0/5 separated rows. Its calibration rows score 40/68, up to 44.
- Each reference's never-seen count is reported under the same data-set standard, partly unverified.

**WHAT IT MAY NOT CLAIM**
- Any ranking between columns on never-seen rows.
- That the references' counts are exact. Under the stated rule they are lower bounds (findings 1-2) and rest on sources that were not read.
- That principle-c1 was fitted once.

**NOT CHECKED**
- What the S-A 1992/1994 papers, Wilcox 2006 and Bin 2023 actually say. They are not in the repository.
- Whether KKH reached the repository after the wall-split rule. I relied on the earlier audit and the referee.
- verify_logs replays: no validation script changed.
