JUDGE REPORT  mode=AUDIT  item=R109  commit=9605cd2
VERDICT: UPHELD WITH LIMITS
The amended scoring convention reproduces all frozen counts, but two descriptions of the underlying cells are wrong.

FINDINGS (most serious first; each with file:line or commit, and what you ran)
 1. R109.md:165–168 incorrectly says all 14 formerly passing NODE-only cells return under N and another is added. Recounting turbmom_r109_rescore.log:44–60, b1n:1500 fails N because Rn = −5.314 lies outside ±5. Thirteen return and m18n:2300 joins them, giving 7 + 13 + 1 = 21. S loses 16 APG and three mixing-layer passes. V restores 18 and adds one.
 2. R109.md:138–140 reports 121 rule-3 cells. There are 7 × 76 − 383 = 149. turbmom_r109_rescore.py:158–163 collapses 35 absent separated cells into seven entries. All count as failures. No score changes.
 3. Git history shows 82f3f17’s rule 2d, held-out rescoring and prediction ranges superseded by 2cd051b, 6fa9303 and 0c45787 before implementation db3b1fd. S is a disclosed retrospective choice. No new physics constants, solvers, grids, bands or family weights. One audited-reading switch, two display alternatives and an eligibility restriction. The planner retains v3 even after activation (tools/planner.py:256).
 4. Ran python3 tools/verify_logs.py --jobs 2 validation/turbmom_r109_rescore.py, OK. Recounted changes against committed totals (log:12–82). S passes in wall/BL/free/separated order, denominators 26/34/11/5:
 Principle 20/7/2/0 28.9%
 Result 61 20/7/1/0 26.7%
 K2 0/6/6/0 18.0%
 K2B 16/2/6/0 30.5%
 K1 3/0/5/0 14.2%
 k-ω 18/5/0/0 21.0%
 S-A 10/16/2/0 25.9%.
 Result 52 40.1% excluded. Result 61 held-out 1/8 unaudited. K2B lacks a held-out log.
 5. R106.md:511 shows S-A channel 186 clears ±3 by 0.002 points against a 0.015-point grid shift. Physically indistinguishable. No independent prediction uncertainty or measurement-spread comparison here.

WHAT THE RESULT MAY CLAIM: K2B leads eligible columns under S.
WHAT IT MAY NOT CLAIM: Physical superiority, blind validation, or benchmark-wide convergence.
NOT CHECKED: Original solver runs, independent measurement and treatment uncertainties, pytest and other judge reports, outside this scoring replay.

## Coordinator comparison with first report

Both verdicts agree. The first audit also counted 121 entries as cells. The second distinguishes grouped absences. The N explanation and planner were already corrected at 8e0ddbe. The frozen log is retained with this interpretation.
