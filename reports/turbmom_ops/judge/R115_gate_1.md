# Judge GATE on Result 115 (reservation at 61d2196), stored verbatim

JUDGE REPORT  mode=GATE  item=R115  commit=61d2196
VERDICT: PASS WITH CONDITIONS (FROZEN WITH LIMITS)
F8 is one exact line that matches D68's operation, and the touched-cell trigger is uniform. But the k-ω base setting, the R113 baseline counts, the per-case F1 rule and how the outcome clauses interact are forks or errors. Each can change ΔP_c or the #84 ledger entry, so they must be fixed in the file before launch.

What I ran: read R115.md, R113.md (Rev 2, C1-C8, corrections), R106.md lines 136-169, scorecard.py `_apg_inflow` and the APG jobs, the bl.march and sigma.march step rules, and the D68/D68b scripts and logs (git show on origin/claude/principle-jets-derivation). I tabulated all 100 APG cells from turbmom_r106_verdict.json and turbmom_r113_rescore.json. `git diff a14199e 61d2196 -- src/` is empty, and src is also identical to 3116370. I searched every remote branch for other clipped-inflow code: only the D68 scripts have it.

FINDINGS
1. The k-ω base setting is a fork, and the §E baseline is wrong. §A says k-ω runs at F4 "which is how its APG cells are scored now". Under R113's corrected per-cell reading (Corrections 1), F4 moved only 16 k-ω APG cells. b1n:1500 (+3.75%, a pass), the five x=600 cells, and m13n:1500 and 1800 remain at the default free stream.
   - Reading A (all cells at F4): b1n:1500 may fail because of F4, not F8 (R113 gives +5.6% at F4), and the loss would be booked against F8.
   - Reading B (each cell at its R113 setting): needs two settings per march.
   §E's "k-ω 0 passes" contradicts the JSON (1 pass).
2. The Principle baseline count is wrong. §E says "Principle 5 passes" but lists six cells: b2n:2300 −4.86, plus m16n:1500, m16n:2100, m18n:1500, 1800 and 2100. The JSON gives 6. ΔP_c in the §F texts depends on these counts.
3. F8 and step refinement are confounded. Every touched cell is re-read on a finer F1 sequence (0.01/0.005/0.0025/0.00125). Most R113 values (all CONVERGED Principle, S-A and k-ω cells) came from the 0.02-based R106 Vf. No option-off run on the same sequence exists. So outcome 4 and the ledger line "#84 refuted for every column where outcome 4 does not hold" cannot separate the inflow from the step.
4. F1 is per case, not R113's per-cell rule. R113 F1 picks the pair per cell (the JSON has `seq` per cell). R115 requires agreement "at every x of the case that is not already NOT CONVERGED for another reason". This is undeclared. The exception is also circular: by §B every tag has lapsed, and the other tags are set at B', which depends on the pair chosen.
5. Extending C1 is a new rule presented as R113's. C1 verbatim names only F2 and F3 as replacing a solve. §B asserts that F8 replaces the solve and that NODE, CAP and FREE lapse as well. This is defensible but should be declared as R115's own reading. R113's AUDIT found that the C1 reading alone decided eight passes.
6. The outcome texts overlap and overclaim. Outcome 2 allows up to 2 NOT CONVERGED cells per column (G_c ≤ 2) yet says "every audited column's APG cells are step- and grid-converged". If outcome 4 holds for all columns, outcome 2 still says "was a harness defect". No precedence between them is stated.
7. The S-A FREE test is known to be vacuous. R113 Corrections 7 found that `nu_inf` never reaches the layer in bl.march. R115 repeats the same test without saying so, so FREE cannot tag an S-A APG cell. This is missing from the §G may-not list.
8. The δ₉₉ node check does not cover the region the clip changes. LES U/U_e is about 1.004 at 1.5δ₉₉ (D68b), so the clip changes u above the crossing point, which lies between δ₉₉ and 1.5δ₉₉. σ, l and ν_t are cut only above 1.3δ₉₉, so any crossing below that leaves clipped u alongside non-zero σ, l and ν_t. The §A claim that those arrays are "unchanged … already zero above 1.3 δ₉₉" does not establish this, and the log counts only y < δ₉₉. Also, "The LES does not support the over-speed above δ₉₉" overstates the case: the LES gives 0.4-1.7% inside its domain, and F8 removes that too.
9. A seen number is inconsistent with the table. For S-A b1n clipped at dx 0.02, x 1500, D68b gives −5.16% (marched to x 1500) and D68 gives −4.28% (marched to x 2300). The 0.9-point difference is interpolation between steps. The implementation check correctly uses D68 (X1 = 2300 matches the scorecard). §E calls S-A m18n at dx 0.01 "the converged step", but D68 shows 0.02 → 0.01 moving 2.8% there.
10. Peeking is declared. F8 itself was chosen after D68. The D68 rows were seen for Principle and S-A on b1n and m18n. The thresholds and sequences predate D68. k-ω, Result 61, and b2n/m13n/m16n under F8 are unseen.

CONDITIONS
1. State one k-ω free-stream setting per cell, and state that any change of setting other than F8 is part of the measured difference.
2. Restate the R113 APG baselines from the JSON (Principle 6, k-ω 1, S-A 12, Result 61 0) and use them for ΔP_c.
3. Declare that Vf' − R113 measures F8 together with step refinement. Restrict outcome 4 and the #84 ledger entry accordingly.
4. Declare the per-case F1 rule as a deviation from R113, and remove the circular "another reason" clause.
5. Declare §B's lapse rule as R115's own reading of C1.
6. Reword outcome 2 so it does not say "every … converged" when G_c > 0, and state its precedence against outcome 4.
7. Add to §G that S-A FREE is vacuous.
8. Log the nodes the clip changes between δ₉₉ and 1.3δ₉₉.

WHAT THE RESULT MAY CLAIM: the APG scores re-read under F8 and the R115 convergence rule, with the cells that moved.
WHAT IT MAY NOT CLAIM: that the change is due to F8 alone; S-A free-stream independence; that the k-ω or Principle ΔP is relative to §E's counts; anything about a law; x=600; band-edge passes.

NOT CHECKED: I did not re-run D68 or D68b with verify_logs (they are on another branch and I must not switch). I did not check the run time against the 3 h budget at dx 0.00125. I did not check whether NODE (Rn) is well defined under F8.
