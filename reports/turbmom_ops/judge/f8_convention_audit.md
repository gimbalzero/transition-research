JUDGE REPORT — AUDIT — F8 convention decision
JUDGE REPORT  mode=AUDIT  item=F8 convention (progress_benchmark.json v6 note; 2d8f4ce, 86b8b45, 8d5b534)  commit=8f10d9e
VERDICT: UPHELD WITH LIMITS

Reason: the decision has a committed, replay-verified basis. Result 115 shows that both APG marchers set their steps from the inflow's extrapolated domain tail, and F8 is applied the same way to every column that has an APG solver. But the decision was made after its effect on every column was known, and that is not declared. Its stated justification says more than R115 permits. It is not written into the defaults or the run documents. It also moved the bar live before the preconditions the R116 judge had set were met.

FINDINGS (most serious first)
1. Undeclared peeking. F8 was fixed as "the convention" at 2d8f4ce (progress_benchmark.json:6, v6 note). By then R115 (R115.md:287-293) had already shown what it does: Principle 32.6→40.7, k-ω 36.9→36.9, S-A 32.7→26.1. The choice decides the order. Under F8 off (R113) the Principle is below both references (32.6 vs 36.9/32.7). Under F8 on (R116) it is above them (39.2 vs 37.6/30.5). The note gives no statement that the convention was chosen with these scores in view. No judge, discriminator or owner text weighing on against off is committed: the only record is the coordinator's sentence in the note and in RESTART.md:11.
2. The justification says more than R115 shows. The note says "Result 115 confirmed the unclipped inflow as a harness defect".
   - What R115 does support: outcome 3 ("defect confirmed, repair incomplete") and the solver fact that the step rules read the domain tail.
   - What R115 does not support: a score bias for most columns. #84 is refuted for Result 61 only and UNDECIDED for the Principle, k-ω and S-A (R115.md:325-327). The judge's R115 audit says it "may not claim that F8 alone caused any change for the Principle, k-ω or S-A". So the 6.6-point Principle rise on the bar combines F8, step refinement and the GCI re-read. None of it can be attributed to removing the defect.
   - "Clipped to the measured free stream above the boundary-layer edge" also says more than R115 allows. F8 removes the 0.4-1.7% over-speed that the LES itself has inside its domain (R115 GC8, R115.md:228), not only the extrapolated tail. R115 §G also forbids claiming that Bobke's U_e is the LES edge.
3. The convention penalises S-A through labels, not accuracy. At F8, S-A's bl.march ends 54-74% of its steps at the Picard cap, and the option-off jobs have no capped steps (judge/R115_audit.md, finding 2). Eleven S-A APG cells inside ±5% fail only on CAP or GRID tags. If they passed, S-A would read 38.56% (judge/R116_audit.md:7). The README caveats this (README.md:80-81), but the bar still prints 30%. Combined with finding 1, the reference this convention places lowest is placed there by numerical labels.
4. The bar went live before the gate set for it. The R116 audit (judge/R116_audit.md:33) kept the bar at R113 until three things happened: the replay passed, a second opinion was given, and F8 was decided.
   - The replay is still PROVISIONAL (verification.md:127).
   - The owner_switch bypass (tools/progress.py:162,168) contradicts three committed statements: the tool's own docstring (progress.py:13, "Only logs recorded PASS ... are read"), the v6 "frozen" field ("used only once verification.md records ... PASS"), and the owner waiver as it was written at 2d8f4ce (second_opinion.md:52, "When the R116 replay passes, the bar switch goes ahead").
   - The owner's decision is recorded (goal.md, 86b8b45). This audit comes after the switch, not before it.
5. The pending replay job is described as safer than the data show. verification.md:127 says the three S-A cells are "1.5-2.3% inside a ±3% band", and the README says they "sit well inside their band". In the JSON they are values V = +1.53, +2.23, +2.28 (V* up to +2.38) against an edge of +3. That puts them roughly 0.6-1.5% from the edge, and they are R116 band-edge candidates by definition. They are DECIDED IN with u ≤ 0.28%, but they are not "well inside".
6. The convention is neither enforced nor documented. apg_clip stays off by default (scorecard.py:264; R115 "off unless named"). It is not mentioned in the session brief, the skills, requirements.md, coverage.md, lines.md or orchestration.md at HEAD, and progress.py does not check that a scored log used it. A new candidate scored on defaults would therefore be off the bar's convention. AGENTS.md requires every scoring-convention change to update those documents.
7. The bar's wording after 8d5b534 claims more than the record. The README headline says "6 fitted constants, each fitted once ... then frozen", yet goal.md:78/95 says the calibration rows of principle-c1 are "not yet declared". The bar does not separate calibration rows from unseen rows, which the new hard rule requires.
8. A minor point: "every column" covers only the four columns that have an APG solver. K1, K2 and K2B have no APG marcher (turbmom_scorecard_k.log:147).

VERIFIED / RAN
- git show of 2d8f4ce, 86b8b45 and 8d5b534, read against R115.md, R116.md, judge/R115_audit.md, judge/R116_audit.md, verification.md and second_opinion.md.
- Recomputed P_lo from turbmom_r116_rescore.json: Principle 39.22, k-ω 37.63, S-A 30.47. These match.
- The `tools/progress.py` output is byte-identical to the progress block in HEAD:README.md.
- Read the three pending S-A cells from the JSON.

WHAT THE RESULT MAY CLAIM: the bar uses one inflow treatment (F8) for every column that has an APG solver, chosen to remove a replay-verified dependence of the step rules on the domain tail; v6 scores as computed from the R116 JSON, with the judge's existing limits.

WHAT IT MAY NOT CLAIM: that F8 was chosen without knowledge of its effect on the ranking; that the Principle's rise from 32.6 to 39.2 is due to correcting a defect; that S-A's 30.5 reflects its accuracy; that the v6 reading is verified; that the Principle's constants were fitted on declared calibration flows.

NOT CHECKED: the verify_logs replay of turbmom_r116_candidates.py, which failed because scipy is not installed in this environment and installing it is outside my remit. R115 and R116 solver replays (hours long). The working tree has uncommitted edits (AGENTS.md, README.md, session brief, lines.md, orchestration.md and others); I judged HEAD 8f10d9e only, so those edits, which may bear on finding 6, were not read.
