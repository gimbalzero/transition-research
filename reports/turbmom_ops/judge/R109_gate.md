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