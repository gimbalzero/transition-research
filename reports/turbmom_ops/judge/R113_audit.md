# Judge report, AUDIT, Result 113 (f875db4), 2026-12-15, stored verbatim

JUDGE REPORT  mode=AUDIT  item=R113  commit=f875db4 (branch claude/baseline-verification)
VERDICT: PASS WITH CORRECTIONS (in the agent's terms: UPHELD WITH LIMITS)
The numbers I re-ran reproduce bit for bit, and the column arithmetic is correct. But the scored k-ω total uses a per-march reading of T4, where the frozen text says per cell. One frozen fix (F7) was not applied to a Principle cell. The C1 tag rule is applied two different ways. And the index line and findings bullet state an ordering that the result itself says is not distinguishable.

WHAT I RAN
- git diff b2a3b96..f875db4. The frozen text is unchanged; only the index line, findings bullet and appended sections were added. src/ is identical between 5402fa7 and b2a3b96, and unchanged after c4397da. The F3 function is unchanged after its freeze at 080c999 (only the march `ntinf_rel` hunk differs).
- I parsed turbmom_r113_rescore.json and turbmom_r106_verdict.json.
- In a scratch worktree at f875db4 (now removed), with 1 thread, I spot-replayed:
  - F3 r=0 at n 4801 and 2401, and r=0.6, for both closures: S, S_B and iteration counts are identical to the log.
  - Principle apg m16n at dx 0.005, at dx 0.0025, and the R0' run at 0.005.
  - k-ω apg b1n under the FREE setting and the F4 setting.
  - All of these are bit-identical to the stored jobs.
- `verify_logs` on turbmom_r113_f3_dev.py fails (IndexError: the script needs command-line arguments). Its docstring says it is not a verify_logs target.

FINDINGS (most serious first)
1. F4 applied per march, not per cell (R113.md, Interpretation 1; harness `if trig(tt)` over the whole job, present since c4397da).
   - Frozen R2.2 T4 says "test FREE moves **the cell** by more than 2%", and F4 is "Applied only where FREE triggers".
   - k-ω b1n:1500 moved +1.79% (log §1), so it is not triggered and keeps its Result 109 pass.
   - Frozen score: k-ω boundary layers 5, total **36.9%**, not 36.2%. No other cell depends on this choice (I checked §1 against R106).
   - The choice works against a reference column, not ours. It is still a deviation from the frozen wording and must be scored as frozen.
2. C1 is applied inconsistently, and the reading that decides 8 passes is not declared.
   - C1: "A Result 106 tag lapses only when the fix replaces the solve that produced it: F2 ... F3 ... Every other tag is kept."
   - For F1 (and F4) the harness drops the R106 GRID tags ("re-tested here", rescore.py F1 block). For the Principle mix0 it keeps them ("C1: ... kept").
   - Reading A: GRID-x is kept on the F1 cells, which then all fail. Principle 28.9%, S-A 30.5%.
   - Reading B: the tag lapses because F1 replaces the solve. Principle 32.6%, S-A 32.7%.
   - Reading B fits T1/F1's purpose and R2.4, but it is not listed among the "Interpretations". It decides Principle +5 and S-A +3 passes.
3. The frozen F7 was not applied to the Principle r=0 mixing layer.
   - FLOOR triggered (−24.9%, 0.0769 to 0.0577). Frozen F7 says "umin_rel = 1e-3, scored; independence 1e-4".
   - The harness only adds a FLOOR tag to the R106 Vf (0.1220) and keeps GRID-y/GRID-x; no F7 B', R2y', R2x' or independence run exists.
   - The fail is probably unchanged (0.0577 is below 0.06), but the cell was not tested as frozen, and the write-up does not say F7 was skipped.
4. The CAP rule was changed after the numbers existed (ccbc7d8, 10:50, after the runs from 08:20 to 10:50).
   - I checked it against R106:153. The corrected rule matches R106 ("ends ... at its R1 cap ... while |d(R1,R0)| > 0.1%") and C2 ("tags follow R106 lines 138-155 in full").
   - The frozen R2.4 parenthetical "(a step or solve at its R1 cap)" literally states the stricter rule. That is a fork that GATE 2 missed.
   - The correction conforms to the binding text, and d_cap is 0.00–0.01% for all nine F1 cells (I re-ran m16n R0': −4.7790 and −5.0575).
   - It is still a post-hoc switch that decides the same 8 passes for the Principle and S-A. It is declared; it must be stated as a limitation.
5. Overclaim in the index line and findings bullet.
   - "Both references now read above every law column" rests on S-A 32.7 against Principle 32.6. That is 0.1 point, less than one cell (0.74). The result's own may-not list forbids "a distinguishable ordering among the Principle, S-A ...". The ordering also flips under fork 2.
   - "the earlier lead ... was an artefact" leaves out that the Principle gained 5 cells from the same kind of fix, and that k-ω's 4 F5 cells are a re-reading of a flag.
   - "first-order step error": the quoted sequences (baseline_verification V9: 3.158, 3.078, 3.054, 3.052; R113 3969: 5.71, 3.04, 2.21, 2.18) converge faster than first order.
   - "a marched mixing-layer recipe that reproduced neither model's published rate" is shown at r=0 only. For k-ω r=0.6/0.9, R106-CONVERGED marched values (0.0458/0.0437) are replaced by F3 values (0.0684/0.0678), a 50% gap between two "converged" methods that is not explained. S-A's marched values agree with F3 within 2.7%.
6. Cells that pass at the band edge are not flagged as not distinguishable.
   - Principle apg:m16n:2100 has Vf' −4.754 against −5. B' (−5.065) and R2y' (−5.048) lie outside the band. The margin, 0.25 point, is smaller than the dx/4 to dx/8 change of 0.29.
   - k-ω ratio wake_jet is 1.032 against 1.05 (1.7%, less than the 2% tolerance) and is not in the near-edge list.
7. The audit of S-A's boundary layers for freestream turbulence was vacuous.
   - The S-A `bl.march` FREE runs are identical to the base (§1, all 0.00%; the write-up's Observations).
   - The "Verdict" line "Same audit on all seven columns: met" overstates this. k-ω's FREE test was effective and cost it cells; S-A's could not trigger.
8. Verification is incomplete.
   - The rescore log is a collation of checkpoints. The fresh replay was "started" but its outcome is not committed.
   - R2.5 requires "pytest passes"; there is 1 failure (environment pin, declared).
   - f3_dev.py has no log that verify_logs can reproduce.
   - Log §2 omits the F2 FLOOR and FREE rows (C6). They are in the JSON only: round jet floor +0.48%, wake 0.00%; FREE about 0.

Checked and sound:
- Totals: equal family weights, /26, /34, /11, /5. They match the JSON and my own arithmetic for all seven columns.
- R2xy' thresholds are applied correctly. I recomputed d for every F1 cell, the F2 round jet (0.99%) and k-ω b1n:1500 (0.97%).
- F3:
  - one check per closure, both inside their bands (0.10862; 0.09574);
  - scored at n 4801 with no extrapolation;
  - C5's two FREE runs for k-ω;
  - development log committed with the freeze, all 8 runs at r = 0.3, no r = 0 run before 080c999; it is declared non-blind.
- T5 cells are exactly R106's STALL notes, and no other column has one.
- The coordinator ruling on the k-ω marched wake has no score effect (the diagnostic value 0.1055 is outside the band).

WHAT THE RESULT MAY CLAIM
- The re-read scores under the frozen convention, with k-ω at 36.9% (per cell) and 36.2% given as the per-march alternative.
- The moved cells and their causes, and the options with defaults bit-identical as logged.
- That the Principle, S-A, Result 61 and K2B lie within about 2 points and cannot be ordered.
- That k-ω reads highest under this convention: a 1.6–2.2 cell lead that rests on F5 and on the non-blind F3.

WHAT IT MAY NOT CLAIM
- That the references read above every law column.
- That the earlier lead was an artefact.
- Published model scores, anything about a law, or a blind F3 check.
- That the Principle r=0 cell was tested under F7.
- That S-A's boundary layers are freestream-independent.
- That untouched marched cells are step-converged. Principle APG d_R2x reaches 0.6–2.0% and S-A ZPG 2537–3274 reaches −1.4 to −2.0%, below T1 but comparable to the band margins.
- A distinguishable pass of m16n:2100 or of k-ω wake_jet.

NOT CHECKED
- The full verify_logs replay of turbmom_r113_rescore.py (about 3 h) and of turbmom_r113_defaults.py (about 90 min).
- The F2 marches (36–47 min jobs) and the S-A ZPG F1 runs (up to 47 min).
- The scorecard `sa_nu_inf` implementation behind finding 7.
- The F3 similarity equations beyond the sign of the u·N_t and u·W terms in the code.
- The coordinator ruling exists only as R113.md's own account.
- Whether the "+dirty" first F3 version is byte-identical to the frozen one: the dev log records no hash.
- The R109 MATCH, beyond the log line.
