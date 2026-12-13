# Judge reports: R109 (audit)

## Report 1 (AUDIT, commit 9605cd2, 2026-12-13)

JUDGE REPORT  mode=AUDIT  item=R109  commit=9605cd2
VERDICT: UPHELD WITH LIMITS
The script applies the frozen revision-2 rules exactly. Every count and total reproduces, and so does my independent recomputation from the R106 JSON. With the switch off the output is byte-identical. But the write-up has one false explanatory sentence and two sentences that go past what the gate allowed, and the K2B lead is too small to call a lead.

FINDINGS (most serious first)
1. The headline lead is not distinguishable. K2B 30.5% vs Principle 28.9% is 1.6 points, about two wall cells (one wall cell is 0.96 pt, one free-shear cell 2.27 pt). That is less than the 2.4-point gap between the two near-wall treatments. "The best is K2B" (findings bullet, R109.md:5) should read "K2B and Principle, not distinguishable". Also, only 34 of K2B's 76 benchmark cells were audited (17 wall, 9 BL, 8 free). All 24 of its passes are among them, and it has no held-out log.
2. Overclaim about Result 52 (R109.md:5). "Read strictly ... no rule clears a third of the benchmark" includes Result 52, which has 40.1% committed and was never audited. The gate forbids "anything about Result 52". It must say "no audited column".
3. V is used as evidence (R109.md:5). "So the gap is mostly convention, not refined values leaving their bands" draws a conclusion from V, which may only be displayed. The Vf values of NOT CONVERGED cells are not converged numbers. The 43.7% is arithmetically right but supports no inference about Result 61.
4. False sentence (R109.md:166-167). "Under N the 14 NODE-only passes return and m18n:2300 is added: 7 + 14 = 21". In fact 13 return: apg:b1n:1500 has Rn −5.314, outside ±5 (log line 44). 7 + 13 + 1 = 21. The count is right; the explanation is wrong.
5. The frozen text is wrong, and the result does not flag it. R109.md:28-29 (and gate report 2) say "16 cells of Result 61 tagged NODE only". The log shows 14 NODE-only plus 2 tagged GRID-y NODE (b2n:1500, m16n:1500). The result states the correct split (line 165) but should say it corrects the frozen text.
6. Risks once the switch is on, in tools/progress.py `audited_view`:
   - Only columns frozen in the R109 JSON are scored. Any column added later would vanish from the README entirely, not be shown as "not audited" as rule 4 requires.
   - The staleness check compares only per-column committed totals, not cells.
   - The planner (deviation 2) would still rank against 45.2% while the README shows 30%, so the two pages would disagree.
7. S-A's wall gain rests on channel 186 at Vf −2.998 against ±3, a 0.002-point margin. It is reference-only, but it should not be cited as an improvement.

Checked and found clean:
- Freeze: `git diff 0c45787 9605cd2` changes no reservation text. The only additions are a header, the index line, the findings bullet and the appended Result section.
- Script choices: none was made after the outcome. The audited/not-audited split and the star handling follow rules 1-4.
- Reproduction: `verify_logs.py --jobs 2 validation/turbmom_r109_rescore.py` gives OK.
- Recomputation: my own code (R106 JSON plus scorecard.ROW bands) gave every S/N/V family count and total. Principle 28.9/28.9/31.1; R61 26.7/36.9/43.7; K2 18.0; K2B 30.5; K1 14.2; k-ω 21.0; S-A 25.9/25.9/32.5. 383 cells; 121 rule-3 cells, all fails; 43 changed cells.
- Default output: progress.py and planner.py output at 9605cd2 is byte-identical to 0c45787, and `--check` passes (45%).
- Switch on (PASS row added in memory): 30% bar, K2B (c1.0), v4. Principle shown at 29%, k-ω 21%, S-A 26%. The pre-audit line shows Result 61 at 45%, Result 52 at 40% is marked "not eligible", and the held-out line reads 1/8 "not audited; leading column: no held-out log".
- Deviations 1-2: harmless while the switch is off. Deviation 3 is resolved on main (5ac1e47 stores report 2).

HONEST HEADLINE: S, stated as "Result 106's strict labels applied to passes; best audited column K2B (c1.0) 30.5%, not distinguishable from the Principle at 28.9%". It must be accompanied by four things:
- S is stricter than the 2% rule. The 14 NODE-only Result 61 cells that move under 2% with refinement fail by convention alone.
- N is 36.9% and V is 43.7%, shown for display only.
- Result 52 (40.1%) is not audited: it is excluded, not beaten.
- The held-out line is not re-read.

CONDITIONS FOR PASS in verification.md
C1. Reword the findings bullet: "no audited column", K2B and Principle "not distinguishable", and delete the clause "gap is mostly convention".
C2. Fix R109.md:166-167 to "13 of the 14 NODE-only cells return (b1n:1500 fails on Rn)".
C3. Add a note that the frozen "16 NODE-only" is actually 14 plus 2 GRID-y NODE.
C4. Before or together with the PASS row: move planner.py to the audited reading (or label it pre-audit on the page), and decide how columns added after R109 appear in audited mode.

WHAT THE RESULT MAY CLAIM: the S table and reference rows as Result 106's strict labels applied to passes; the 43 changed cells and their labels; N and V for display.
WHAT IT MAY NOT CLAIM: that K2B leads the Principle; anything about Result 52 or the held-out checks; that S is the 2% rule; a converged benchmark; any inference from N or V; any physics.
NOT CHECKED: pytest (not run, under the judge's limits; tests read only); check_repo.py; the R106 labels themselves (taken from the audited JSON); the "1.27-1.89%" refinement figures.
