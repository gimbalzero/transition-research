JUDGE REPORT  mode=AUDIT  item=R116  commit=aad6f4bd4ae1ea21d954c98e3964a05e6dc53582
VERDICT: UPHELD WITH LIMITS
The frozen rule was applied exactly and every count and bracket recomputes. But "order decided", "S-A is below" and "survives the strict reading" hold only inside the 133-cell candidate set. Cells outside it that fail only on discretisation tags were never re-read, and counting them as R116 counts its own NOT TESTED cells would undo the order.

FINDINGS (most serious first)
1. The order depends on cells outside the scope. The two Result 61 free rows S:mix0.6 and S:mix0.9 (Vf 0.0613 and 0.0622, band [0.06, 0.11]) fail only on GRID-y (R106 d(R2y,B) −13.7%). They are not candidates. Bracketed the way GC2 G4 brackets candidates (pass at the high end), they would raise Result 61's P^hi from 35.61 to 40.16, above the Principle's P^lo of 39.22. Verdict 2 is correct as frozen (GATE 1 excluded cells more than 2% from an edge), but it is conditional on these two marks. I found them with my own scan (scratch near.py).
2. The S-A reference sentence is fragile. S-A has 11 non-candidate APG cells inside ±5% (−0.08 to −3.00) that fail only on CAP or GRID tags. Their candidate neighbours all moved toward the band interior (+0.8 to +3.4). If all 11 passed, S-A would read 38.56. Principle m13n:2300 is decided with m − u = 1e-5 and is the only DECIDED IN cell with no solved value inside the band (solves −5.785 to −5.013; V* −4.989 comes only from the additive extrapolation). Without it the Principle's P^lo is 38.49, below 38.56. R116.md:330, "S-A's bracket is below the Principle's either way", is overstated.
3. The CAP lapse is not earned by convergence. In every caps-×10 run (JSON `jobs[...|m100].capped`) S-A bl.march still ends 3,701 to 4,198 steps at its cap, and every S-A L1/L2 level is capped too. The Principle's b2n, m16n and m18n end 673 to 907 sigma.march steps at the cap. So U_it is a difference between two capped runs, not an iteration-error bound. The six S-A APG passes and the Principle's m16n/m18n decisions rest on this. This follows the frozen §C, but it is a limit the write-up does not state.
4. The margin over k-ω is about two cells. 39.22 against 37.63 is 1.59 points, or 2.2 bl cells. Principle b2n:1800 and b2n:2100 are non-candidates at 2.02% and 2.03% from the edge, in jobs where the Principle's own y-knob u reaches about 1.9%. Not claimed, but not "robust" in the sense of R116.md:322.
5. The numbers are not on the bar's convention. The bar's 32.6 / 36.9 / 32.7 is R113 with F8 off. R115 (F8 on): Principle 40.69, k-ω 36.89, S-A 26.06, R61 36.34. R116 changes, in bl cells: Principle −2 (m13n:2300 now in; b1n:1800, b1n:2100 and b2n:1500 now UNDECIDED; m13n:1500 still a fail at lo), k-ω +1 (m13n:1500 GRID-y lapsed), S-A +6. These are partial re-reads of an F8-on reading, not a rescoring of all columns.
6. Replay pinning. R116.md:233 says "`git diff c6506c5 -- src/` is empty". That is true at e8dcf3a and false at aad6f4b, where scorecard.py, sigma.py, baselines.py, rans2d*.py changed through other merges. The owed verify_logs replay must run at e8dcf3a. Defaults BIT-IDENTICAL (98 of 98, checked in the JSON) compares the same src, so it shows determinism only.
7. Provenance gap. All five launches went through run_resumable (.log.runs). The launcher log ends "DONE exit 1", so the report pass that wrote the committed .log ran outside run_resumable and is not in .log.runs. It is report-only: the script diff ae92eae→e8dcf3a is 3 str() casts.
8. Minor text error. R116.md:253-254 lists the caps-×10 bases incompletely. The JSON also has Principle APG b1n and m13n and Principle ZPG.
9. Goal wording. R116.md never says that all seven columns carry fitted constants. "Eligible leader" and "reads highest … above both reference columns" read as standing toward the goal. Under goal.md:36 the Principle is a fitted reference.

VERIFIED
- Freeze order: GATE 2 adopted at a4e1b6f (22:48). Script ae92eae (22:56) before the first launch (22:56:02). Script, src, r106_common, the candidate list and the input JSONs are unchanged across the launch commits up to e8dcf3a. R116.md §A-GC2 are unchanged after a4e1b6f (append only).
- Recomputed from the JSON with my own code (scratch recompute.py): every V*, u, m, decision and lo/hi matches. Brackets: Principle 39.22-42.16, R61 34.87-35.61, K2B 29.53-30.49, K2 18.05, K1 14.25, k-ω 37.63, S-A 30.47. The 8 UNDECIDED and 2 NOT TESTED cells sit on the unfavourable side (CYCLE cells fail at both ends).
- Every one of the 132 members has V0 equal to the source field (R106 B, R113 touched.B or R115 on.B) with difference 0.0. KNOB: none.
- Finest pair within 2% on every knob (max 1.82%, S-A m18n:1500 y).
- verify_logs --jobs 2 turbmom_r116_candidates.py: OK.
- No checkpoint files committed.

REQUIRED FIXES
1. Qualify "order decided" and the findings bullet as holding within the candidate set, and list the R61 S:mix0.6/0.9 condition (finding 1).
2. Replace "either way" (:330) with the 38.56 against 39.22 / 38.49 dependence.
3. State that the caps-×10 runs remain capped and that U_it is not an iteration bound.
4. Correct the src sentence and the caps-×10 base list. Pin the replay to e8dcf3a. Record the report-pass command.
5. Label every column as fitted, the Principle with its 6.

WHAT THE RESULT MAY CLAIM: under the frozen rule, the decided marks and brackets of the 131 re-solved candidates; the 8 UNDECIDED cells; within the candidate set, the Principle's P^lo above every other eligible column's P^hi and above both reference columns' readings, all on the F8-on R115 reading of fitted models.

WHAT IT MAY NOT CLAIM: a strict or complete reading of any column; that the order is decided independent of non-candidate tagged cells; that S-A's or k-ω's placement is robust; iterative convergence of S-A APG; anything on the bar, scoreboard or README. The bar stays R113 until the verify_logs replay at e8dcf3a passes, a different-family judge reviews, and the F8 convention is decided. It may not claim any progress toward the zero-fitted-constants goal or any law evidence.

NOT CHECKED: the verify_logs replay of turbmom_r116_rescore.py (about 30 CPU-h); pytest; whether the 13 non-candidate tagged cells would pass if re-read; that a reused job equals a fresh one (no committed check); cost estimates.

Scratch scripts: /tmp/claude-0/s/755704392552/scratchpad/r116audit/recompute.py, /tmp/claude-0/s/755704392552/scratchpad/r116audit/near.py, /tmp/claude-0/s/755704392552/scratchpad/r116audit/nosolve.py
