# Judge GATE round 2 on Result 115 (reservation at 1ff17db), stored verbatim

JUDGE REPORT  mode=GATE (round 2)  item=R115  commit=1ff17db
VERDICT: PASS WITH CONDITIONS (FROZEN WITH LIMITS)
§GC meets conditions 2, 5, 6, 7 and 8 as written, and meets 1, 3 and 4 in intent. But the new option-off control and the per-cell k-ω setting open four forks. A count error and an undeclared change to the F1 sequence must also be fixed before launch.

What I ran: read R115.md lines 1-223 and my GATE 1 report, R113.md (R2.2-R2.4, Corrections after AUDIT 1-2), and `git log --follow` on R115.md (205147b, then 1ff17db). I listed every k-ω APG cell in `validation/turbmom_r113_rescore.json` (touched/moved, `src`, tags).

FINDINGS
1. GC4 changes R113's F1 sequence without saying so. R113.md:199 defines the sequence as "dx/2, dx/4, dx/8" (0.01/0.005/0.0025), with B' taken from the pair (dx/2, dx/4) or (dx/4, dx/8). That means B' ≥ 0.005 step refinement. GC4 (R115.md:198) says "As in Result 113" but uses "(0.02, 0.01, 0.005, 0.0025)". That allows B' = 0.01 on agreement between 0.02 and 0.01. §C:96-97 still lists R113's sequence. GC prevails, so the sequence is determinate, but it is a coarser rule than R113's presented as R113's. It can change B', R2x' and the labels.
2. The k-ω FREE test is a fork for the 8 default-setting cells. §C:106 defines k-ω FREE as "`kinf = 1e-14` (Result 113's F4 independence run)". That is defined only relative to F4. R113's FREE test for default k-ω marches (R113.md:189-190) is "`nutinf_rel` ×100".
   - Reading A applies kinf 1e-14 to default cells.
   - Reading B uses R113's ×0.01 test.
   This matters for the column's only R113 pass, b1n:1500, which moved +1.79% under R113 FREE (R113 correction 1), close to the 2% trigger. GC1's "no setting other than F8 changes" also leaves open what a FREE trigger on a default cell does. My reading is a NOT CONVERGED tag rather than F4, but the file does not state it.
3. GC1's count is wrong. The JSON has 17 k-ω APG cells scored at F4 (b1n 1800-2300, b2n 1500-2300, m13n 2100/2300, m16n ×4, m18n ×4; three of them carry GRID-y) and 8 at the default. GC1 says "16 … the other 9" while naming exactly those 8. The per-cell JSON rule decides it, but the numbers in the file contradict the JSON.
4. The control's labels are undefined (GC3:191-195). Outcome 4 requires "same labels", but GC3 forms Vf'_off "exactly as Vf'", and Vf' covers only B'/R2x'/R2y'/R2xy'. It does not say whether the control runs CAP, NODE and FREE, which labels are compared (on against off, or on against R113 as in §F:158), or what d is when one side or both are NOT CONVERGED and have no Vf'.
5. The file does not say what a budget stop or NOT TESTED in the control does to outcome 4 and #84. The S-A option-off control sits on the floor step (dx = dx_frac·500 when θ < 0). At 0.0025 and 0.00125 it is 8-16× the cost of R106's dx/2 run, so a stop is plausible. §F5 covers only scored cells. Reading A: #84 is refuted (outcome 4 "does not hold"). Reading B: #84 is undecided.
6. Limit: "matched resolution" means matched dx_frac, not matched dx. For `sigma.march` the option-off dx is 16-25× larger at the same dx_frac (R115.md:22-23). Each Vf' carries up to a 2% step/grid tolerance, so a single-cell |d| a little above 2% cannot be told apart from convergence tolerance. Yet one such cell refutes #84 for the column.

CONDITIONS
1. Declare GC4's added 0.02 member as a deviation from R113, or restore R113's sequence, and remove "As in Result 113" if the sequence stays.
2. State the k-ω FREE test for default-setting cells and what a trigger there does.
3. Correct the k-ω counts to 17 F4 cells and 8 default cells.
4. State which tests the control runs, which labels outcome 4 compares, and how outcome 4 is decided when either side is NOT CONVERGED.
5. State what a control budget stop does to outcome 4 and to the #84 ledger entry.

WHAT THE RESULT MAY CLAIM: the APG scores re-read under F8 and the R115 per-cell rule, with ΔP_c against 6/1/12/0. Per column, the F8 effect on/off, each side at its own converged step.

WHAT IT MAY NOT CLAIM: that F8 alone caused any cell whose |Vf'_on − Vf'_off| is near the 2% tolerance; that "matched resolution" means equal physical steps; anything excluded by §G and GC.

NOT CHECKED: I did not check run times against the 3 h budget or the default `kinf` of the k-ω `sigma.march`. I did not run D68 or D68b with verify_logs (they are on another branch). I took the pass counts in GC2 from my GATE 1 tabulation and did not recount them.
