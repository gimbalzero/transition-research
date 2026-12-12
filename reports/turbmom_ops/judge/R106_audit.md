# Judge reports: R106 (audit)

## Report 1 (AUDIT, commit eaa2b6d, 2026-12-12)

JUDGE REPORT  mode=AUDIT  item=R106  commit=eaa2b6d
VERDICT: UPHELD WITH LIMITS
The per-cell labels follow the frozen tests, and I reproduced them from the committed logs. The "would-be bar" (Result 61 at 27%) cannot be adopted as it stands. Of the 19 passes Result 61 loses, 18 are lost only because of the convention that a NOT CONVERGED cell counts as failed: their refined values stay inside the band. Several headline sentences say more than the data show.

FINDINGS (most serious first)
1. **The would-be bar comes from the convention, not from refined values.** I recomputed the boundary-layer counts from the R0, R1, R2y, R2x, R2xy and Rn logs and got the same numbers as the result: Result 61 7, S-A 16, k-ω 5, Principle 7, K2 6, K2B 2, K1 0.
   - **Result 61:** all 16 APG cells it now passes keep Vf inside ±5%. 15 of them also keep Rn inside (b1n:1500 is the exception, Rn −5.31). apg:m18n:2300 would actually enter the band (Vf +4.83, Rn +3.26). Of its mixing layers, r=0.6 and 0.9 keep Vf in band; only r=0 (0.0541) leaves it. So 18 of the 19 lost passes are lost by convention alone.
   - **S-A:** 9 NOT CONVERGED boundary-layer cells have Vf in band.
   - **What the frozen text allows:** the convention is frozen only as "reported separately, not part of the verdict" (R106.md:202-204). Gate report 5 says "no rescoring". A rescoring would have to choose and justify its own convention under its own judge. If NOT CONVERGED cells were instead scored on Vf, Result 61's boundary layers would score 24/34, not 7/34.
2. **NODE: a real discretization test, but not a refinement.** It applies only to Result 61 because bl.py:97 is the only node read of δ99 inside a closure. The Principle's edges interpolate (sigma.py:149-153), and so does klbl (klbl.py:155).
   - It is not a change of the scored quantity: C_f is still what is scored. Rn swaps one consistent O(Δy) discretization of δ99 for another on the same grid.
   - Refining with the node read (R2y) moves all 25 cells the same way, by 50-96% of the Rn shift. That supports a real first-order error, so the label NOT CONVERGED is warranted by the frozen definition.
   - But for the 16 cells tagged NODE only, refinement moves them by 1.27-1.89%, under 2%. Their label rests on the same-grid comparison alone, and no interpolated read was run on the refined grid. The text should say this.
3. **Seen cells are presented as findings.** All of Result 61's non-wall cells are seen (42/42). The frozen rule (R106.md:34-35) says seen cells are "reported as predicted, not as findings". Yet the index line and findings bullet lead with them, without saying they are seen.
4. **"Several branches" / "no unique fixed point" for S-A's similarity jet and wake is not shown.**
   - R5 ends at its cap still cycling: last-10 spread 0.60 for the plane wake and 0.058 for the round jet (R5.log:34-36).
   - The frozen BRANCH tag (R5 differs from R1 by more than 0.5%) is applied correctly. The plain-language claim of several fixed points is not supported: no fixed point was reached at all.
5. **The K-series qualifier is missing from the bullet.** The bullet says "every K-series cell" converged. On R2y, 33 of the 51 klwidth solves end at the cap (verdict.log section 6). They pass only because CAP's second clause needs |d(R1,R0)| > 0.1%, and R1 = R0 under the economy rule. The body says this (R106.md:303-304); the bullet does not.
6. **Verification is incomplete.** The run report says verify_logs on R106's own scripts and on the 144 scripts that import a changed module is "running". The defaults-bit-identical control is therefore not closed at this commit. R0 matching every committed JSON value within 1e-9 (383 cells) is strong partial evidence, but it is not the frozen control.
7. **Both control FAILs are honest and immaterial.**
   - Round jet: the R2y minimum 0.0855371 is below the frozen 0.08554 by 2.9e-6, which is inside that bound's own 5-digit rounding.
   - k-ω co-flow layers: +0.24% and +0.32% against a 0.1% limit. This undercuts only the mlconv statement.
   - Neither changes a tag, as frozen (R106.md:185-186).
8. **The same tests were applied across columns where the code has the same feature.** NODE covers Result 61's node read only. Rw covers only the k-ω and S-A rows on rans1d.grid; Principle and Result 61 are excluded, as frozen and declared. Within Result 61, the argmax reads (unify) and the cpflow mask were not node-tested, which, if anything, favours Result 61.

WHAT I RAN AND CHECKED
- **Freeze:** `git diff c44ceff eaa2b6d` on R106.md changes only the status, index and bullet lines. Tests and thresholds are unchanged. The seen log (fc5047e) was committed before the R0 log (253681f).
- **Replay:** `verify_logs.py --jobs 2 validation/turbmom_r106_verdict.py` gave OK.
- **Independent recompute:** I parsed the logs and recomputed the GRID-y, GRID-x, NODE and WALL-y1 tags. They match exactly: Principle 7, k-ω 10, S-A 16, Result 61 28 + 2 CYCLE, total 63.
- **Spot checks of table values against the logs (all match):** Result 61 apg:m18n:1500 (R0 10.449, R2y 7.264, R2xy 7.259, Rn 5.850); k-ω apg:m13n:1500; S-A S:round_jet and S:plane_wake (R5 0.2497 and 0.1561); Principle S:mix0 (R2xy 0.1220); S-A par:channel186; Result 61 S:mix0 and S:mix0.6 (R5 equals R1); S-A zpg:3626; k-ω S:wake_march; K-series maximum R2y shift 0.12% at open_channel541.

WHAT THE RESULT MAY CLAIM
- The per-cell labels and tags under the frozen tests.
- The knobs reached the solvers in every run.
- Every wall row and K-series cell passed every frozen test, with the K-series R2y cap limit stated.
- Result 61's 25 APG values move 2.3-4.2% on 1+e under an interpolated edge-cap δ99, and 9 of them move more than 2% on the refined y grid.
- Result 61's mixing layers move about 14% at n 2401.
- The k-ω m13n, S-A m16n/m18n and Principle m18n APG rows are grid- or step-sensitive.
- S-A's similarity jet and wake reach no fixed point and end at different values from different starts.

WHAT IT MAY NOT CLAIM
- That Result 61's (or any column's) bar "would read" a given value as a finding about the rule.
- That its would-be bar can be adopted by a rescoring as it stands.
- That the NODE-only cells' values leave their bands.
- That S-A has several fixed points.
- Blindness for any Result 61 non-wall cell.
- The gate-report-5 limits and the reservation's "Not claimed" list (R106.md:209-215).

REQUIRED FIXES
1. Qualify the index line, the bullet and the bar section: state that 18 of 19 lost Result 61 passes (and 9 S-A cells) are lost by convention, and give the Vf-scored alternative counts.
2. Replace "several branches" and "no unique fixed point" with what was observed.
3. Add the K-series cap qualifier and the "seen" status of the Result 61 cells to the bullet.
4. Record the completed verify_logs replays before verification.

NOT CHECKED
- Replays of R0, R1, R2y, R2x, R2xy, Rn, Rw and R5 (multi-hour; not run, as instructed).
- The machine log, beyond the verdict section.
- Free-shear would-be counts, beyond the Result 61 mixing-layer cells.
- The test suite.
- The hook code in src/, beyond bl.py:61-100.
- The STALL and CYCLE classification, beyond the R5 log spreads.

Files:
- /tmp/claude-0/s/755704392552/scratchpad/wt_r106/reports/turbmom_results/R106.md
- /tmp/claude-0/s/755704392552/scratchpad/wt_r106/validation/turbmom_r106_verdict.log
- /tmp/claude-0/s/755704392552/scratchpad/wt_r106/validation/turbmom_r106_Rn.log
- /tmp/claude-0/s/755704392552/scratchpad/wt_r106/validation/turbmom_r106_R5.log
- /tmp/claude-0/s/755704392552/scratchpad/wt_r106/src/turbmom/bl.py
