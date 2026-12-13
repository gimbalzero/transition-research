# Judge reports: R109 (gate)

## Report 1 (GATE, commit 82f3f17, 2026-12-13)

JUDGE REPORT  mode=GATE  item=R109  commit=82f3f177c60926d7a7da26ce9e5d20492dd62dd1
VERDICT: FAIL (NOT TESTABLE as written)
R109 cannot run as written. Two of its frozen predictions are already contradicted by the verdict JSON it reads. The bar has a material fork: Result 52, which R106 never audited, would become the best rule. Rule 2d is a new choice made after the outcome was seen, not a consequence of the standing rule, and it affects only Result 61.

What I ran (read-only): I applied rules 1-5 to `validation/turbmom_r106_verdict.json`, taking the bands from `turbmom.scorecard.ROW`. I ran `tools/progress.py` and `progress.compute()`, the `git log` checks, and read the R106 verdict script and the scorecard logs.

FINDINGS
1. **The predictions fail on committed data** (R109.md:64-66).
   - "The wall family is unchanged for every column" is false. S-A goes from 9 to 10 because of `par:channel186`: committed −3.013 (fail), Vf −2.998 (inside ±3), tagged EDGE. The R106 JSON `bar` already shows S-A wall 9→10.
   - My counts: S-A 25.93%, which is outside "26-33%" unless rounded. k-ω 20.98% is "at 21%" only after rounding. No rounding rule is given.
   - Result 61 comes out at 36.2% (wall 20, bl 20, free 1), inside its range.
   - The stop condition therefore triggers by construction.
2. **Fork in the bar (rule 6 and the implementation plan).** `progress.py` also scores Result 52 from `turbmom_scorecard_unified.log`. Result 52 reads 40.1% and is not in R106's scope.
   - Reading A (only the R106 columns are replaced): the bar becomes Result 52 at 40%, on numerics nobody audited.
   - Reading B (only rescored columns are eligible): the bar is Result 61 at 36%.
   - The text does not decide between them, and it does not mention Result 52 or the fallback rules.
3. **Rule 2d is not derived from the cited rule.**
   - AGENTS.md:113 asks that two resolutions agree within 2%. NODE compares two discretisations on one grid, a case that rule does not address.
   - For NODE, 2d uses a weaker test (both values in band) instead of the 2% agreement that 2b requires. By definition every NODE cell has |d(Rn,B)| > 2%.
   - The pairing is not "on the same grid" (R109.md:35). Rn is on the base grid (compared with B), while the scored Vf comes from the refined grid. Rw, by contrast, is on the refined grid. No interpolated read exists on the refined grid (R106_audit.md:17).
   - Only Result 61 carries Rn. Against "NODE fails", 2d adds 14 Result 61 BL passes and removes one (`zpg:2001`, a CONVERGED cell with Rn −3.35 against ±3). That is net +13, and it lifts Result 61 from 26.7% to 36.2%.
   - The Rw cells of k-ω and S-A (23 each) are unaffected.
   - The outcome could be read from R106_audit.md:11 before the reservation, so "not computed by anyone" (R109.md:20-21) understates how much was seen.
4. **Rule 2b is self-contradictory.** "|d(Vf,B)| ≤ 2%" and "(no GRID-y, GRID-x or GRID-xy tag)" disagree on six marched cells: Principle apg:m16n:1500 and m16n:2100, and k-ω apg:m13n:600 and m18n:1800/2100/2300. All six are out of band, so the counts do not change today, but the rule text must choose one reading.
5. **The inputs are incomplete** (R109.md:51). The verdict JSON and the scorecard JSONs contain no bands (lo/hi), so 2a for Rn/Rw and the R106 7b cross-check cannot be computed from them. Nor do they hold the stop-test marks of the Rn/Rw runs.
6. **Rule 5 is vacuous.** The held-out flags (`turbmom_heldout_r61.json`) have no B, Vf or Rn in the verdict JSON, so "re-read under the same four conditions" cannot be carried out.
7. **Rule 3 matches nothing.** No cell is labelled KNOB (knob is [] in all 383 cells). The cells absent from the JSON are not covered by rules 3 or 4: the K-series APG, Couette and CP cells, S-A CP, and Result 61's `S:wake_march`.
   - They are all committed fails, so the outcome is unchanged, but the rule must say how they are counted.
   - Rule 4 changes nothing: no column passes a wall-jet row, and Result 61's y_m 0.132† counts as a fail.
8. **The progress.py switch is unspecified.** The text does not say where the switch lives, nor whether the rescored JSON must be recorded PASS in `verification.md` before it is read (the rule at progress.py:13).
9. **No column is favoured apart from 2d.**
   - k-ω drops 23.9→21.0 and S-A 26.4→25.9, identical to R106's "would" table.
   - Principle and the K-series are unchanged.
   - Rule 2a's "*" gives the same result under either reading (no star changes).

TO PASS, THE FILE MUST (each checkable):
 C1. Restate the predictions so they agree with the committed JSON (S-A wall row, S-A range), and give a rounding rule.
 C2. Say how Result 52 and the fallback rules enter the bar.
 C3. Declare 2d a new choice made after seeing the outcome, and report the bar under "NODE fails" alongside it. Correct the "same grid" sentence.
 C4. Give 2b one reading.
 C5. List the band source and every other input file.
 C6. Define how held-out cells and cells absent from the JSON are treated.
 C7. Name the switch and the verification precondition for it.

WHAT THE RESULT MAY CLAIM: counts under a stated convention, with the cells that changed and why.
WHAT IT MAY NOT CLAIM: that 2d follows from the standing 2% rule; that the bar is converged; anything about Result 52's numerics.
NOT CHECKED: replays (no R109 script exists yet); the test suite; R105's wall-jet evidence beyond the committed marks.
## Report 2 (GATE, commit 2cd051b, 2026-12-13)

JUDGE REPORT  mode=GATE  item=R109 (report 2)  commit=2cd051bc27eaa337cc7cb5bb0530fc603c23f12b
VERDICT: PASS WITH CONDITIONS (FROZEN WITH LIMITS)
Revision 2 settles C1, C2 and C4-C7, and I reproduced its frozen count table exactly from the verdict JSON. Three things must still be fixed in the text before launch: the side reading N has the wrong frozen count, rule 3 does not define "committed fail", and the first-text "seen" and "may claim" sentences are now false.

What I ran (read-only): `git show 2cd051bc:reports/turbmom_results/R109.md`. I applied S and N to `validation/turbmom_r106_verdict.json`, with bands from `turbmom.scorecard.ROW` and families from `bar.now`, then computed the totals. I grepped the committed scorecard logs.

C1-C7
- **C1 met.** Predictions are now counts, and percentages use `round(x,1)`. S-A's wall count of 10 and the channel-186 note are correct.
- **C2 met.** Rule 4 excludes Result 52 and all unaudited columns from the bar. What the text does not say: under S the best eligible column is K2B c1.0 at 30.5%. Principle is 28.9% and Result 61 26.7%; k-ω 21.0% and S-A 25.9% are references.
- **C3 met in substance.** N is shown as a side reading only and is declared post-hoc. Its frozen count is wrong (finding 1).
- **C4 met.** The label is read from the JSON and no tag is re-derived. One wording point: the JSON has no explicit stop-mark field, despite "as recorded in the verdict JSON".
  - The mark is only implicit in `new_pass`, or in the `*` of the `committed` string.
  - The two readings agree on every CONVERGED cell (0 differ), so nothing changes.
- **C5 met.** Inputs are named and include the bands.
- **C6 mostly met.** Held-out is not re-read and is marked "not audited". The rule-3 assertion is ambiguous (finding 2). And when K2B leads, the held-out line has no log: K2B has no `heldout_log` in `progress_benchmark.json`.
- **C7 met.** The switch, the verification precondition, version 4 and tests for both states are named.

Frozen table: all seven rows match S exactly, and S equals R106's "would" table. Principle 20/7/2/0, Result 61 20/7/1/0, K2 0/6/6/0, K2B 16/2/6/0, K1 3/0/5/0, k-ω 18/5/0/0, S-A 10/16/2/0.

CONDITIONS (each checkable in the file)
1. **N's frozen Result 61 count is wrong.** The frozen value is 20/34; N as now defined gives 21/34 (total 36.9%). The judge's earlier 20 used the old rule 2d. That rule also applied the Rn check to all cells, which failed the CONVERGED `zpg:2001` (Rn −3.35 against ±3). The new N leaves `zpg:2001` as an S pass. Correct the number, and say whether an N mismatch stops the session.
2. **Rule 3 does not define "committed fail".** The assertion "every one is a committed fail" must use `progress.py` `row_marks`: ✓ without `*` or `†`. Under a bare-✓ reading, Result 61's wall-jet `y_m/y_1/2 0.132† ✓` (`turbmom_scorecard_k_r61.log:86`) is a pass, and the session would stop. Also state that separated rows, which are absent from the logs, count as failed.
3. **The "Seen" section is now false** (lines 15-22 of the revision). "Exact counts have not been computed by anyone" and "derived from a rule that predates Result 106" no longer hold: the counts are frozen from the judge's pass. And S applies R106's labels, which go beyond the two-resolution rule. Those labels include the same-grid NODE test and CAP, CYCLE and BRANCH. The 16 NODE-only cells fail under S although they move only 1.27-1.89% under y-refinement.
   - Revise that section.
   - Revise the "May" clause "the project's standing convergence rule applied to passes" to "Result 106's labels applied to passes".
4. **Held-out display for a leading column without a held-out log.** Say what the line shows when the best eligible column has no held-out log, which is the case for K2B.
5. **Remove the duplicate "After the result" section** (it appears twice).

WHAT THE RESULT MAY CLAIM: the bar and reference rows under S as Result 106's strict labels; which cells changed and why; the N and V readings as display only.
WHAT IT MAY NOT CLAIM: that S is exactly the 2% rule; anything about Result 52 or the held-out checks; that N or V is the bar; a converged benchmark.
NOT CHECKED: the script and the `progress.py` change (they do not exist yet); the reading V table beyond R106's committed `alt` values; the other files in the 2cd051b commit.

Note (coordinator, 2026-12-13): an earlier commit stored a copy of report 1 under this heading by mistake. The R109 session reported it; the text above is the report as issued.
