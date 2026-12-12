# Judge reports on R105 (AUDIT, stored verbatim)

## Report 1 (AUDIT, 4dd15b4, 2026-12-12)

```
JUDGE REPORT  mode=AUDIT  item=R105  commit=4dd15b4e09386dd8bb4b341fe62bf43a39d02e87
VERDICT: UPHELD WITH LIMITS
Verdict 3 (NON-UNIQUE, R2) follows mechanically from the frozen rule and the committed numbers, and the rows staying NOT CONVERGED is sound. But "R2" holds only under the frozen-site (Cb) convention and does not exclude R5, and several sentences in the write-up claim more than the rows support.

FINDINGS (most serious first)
1. The R2 statement is scoped to Cb, not to r61's own step equations. R105.md says "under converged steps the step equations hold both the sharp state and the soft state on G0". The sharp converged state is shown only under Cb. Cb holds the argmax site taken at the first iterate (walljet.py diff, nut_r52 `site_mode == "frozen"`). Cc shows that the site convention alone moves S by 10%. Cb's "site changes 0" is zero by construction, because info["site"] returns the held index. So the logs cannot show whether the held site equals the argmax of the converged field. P, the plain argmax scheme, was never restarted from the cap-40 state. Verdict 2's caveat "(with Cb also R3)" applies here too, but the verdict-3 text omits it.
2. The reading is R2 rather than R5 only because of how the rule is worded. D is a cap-40 run with 0.0003 of its steps converged (turbmom_r105_s2_d.log). Its late records are 2.014 to 2.031, which is intermediate. Prescribing Cb's lambda_E moved S from 0.06708 to 0.07194, which is 53% of the gap to S* (0.07617). That points to a large edge-length share, confounded by unconverged steps. B1 keeps the live lagged-lambda_E feedback, so B1 does not separate R2 from R5 either. "R2" therefore means "D not soft". It does not mean R5 is excluded.
3. "Both persist" holds only up to x_end. B1 covers 3.07e5 to 6.0e5 (11 records, 5 in the state window). The Cb reference itself was sharp from the inflow and turned soft between records 24 and 31 (x about 1.4e4 to 2.2e4). Whether B1 would stay sharp past 6e5 is not shown.
4. Outer grid: the frozen statement "not outer-grid converged" holds. But the 18% (G(226) soft against G(1801) sharp) mixes branch selection with a grid effect, and "Refining the outer grid moves the converged march from soft to sharp" describes runs started from the inflow, which select a branch by their history. Comparing the same branch, G0 B1 sharp (0.06757) against G(1801) Cb sharp (0.06374) is still 5.8%, and cap 40 differs by 9.1% between G(226) and G(1801). So the conclusion survives, at a smaller magnitude.
5. Part E: the numbers match the json, and the frozen readings are applied correctly. Two sentences under "Assumption that broke" overclaim:
   - "does not hold for ... the Principle". What is shown is per-step non-convergence at both caps. Its S agrees between caps to 0.1%.
   - "holds for k-omega 2006 where tested". Only Picard-cap independence was tested; there was no grid or dx check.
6. Controls:
   - Bit-identity of the defaults: confirmed by reading the code diff. With relax, site, lamE_hist, state_out and diag at their defaults, the arithmetic is unchanged, and sigma.py's change is diag-only. The A40 S in the json (0.06707966636604323) equals the scorecard-job value in turbmom_r105_default_wj.log. No output from the base-commit run is committed, so "byte-identical at base" rests on the write-up's word.
   - turbmom_wall_jet.log: confirmed that the script writes 6 lines (header, rows, measured) and the log has 8, so the last two parenthetical lines are hand-appended. Correctly called pre-existing. Its default path is untouched.
   - turbmom_unify_length.log: R105 cannot be the cause, since sigma.march with diag=False is unchanged. But "depends on the floating-point path" is an untested hypothesis. A 1.75 against 1.33 edge/y_1/2 difference in the R53 log means that log does not reproduce, which is a defect beyond "not an R105 regression".
   - 10 control replays are still pending, so verification is incomplete at this commit.
7. Stage 1 was run as frozen. Between ace328c and 368eb86 the s1 json gains only the `exit2` keys and the s1 log changes only one label. No retakes and no second exits occurred in any run, so the clarification could not change any number. P misses convergence only on max r (2.97e-5 against the 1e-5 bound). Even if P counted, P and Cb agree within 2%, so verdict 2 would not fire and verdict 3 would still follow. The verdict is robust to this.

What I ran: turbmom_r105_verdict.py in a detached worktree at 4dd15b4. Its output was identical to the committed log; the worktree was removed. I also recomputed the converged, flag and state fields, the 2% tests, and the percentages in the write-up (2.47%, 17.8%, 13.3%, 9.4%, 1.5%) from the committed json. All match.

WHAT THE RESULT MAY CLAIM:
- At cap 40 the r61 wall-jet march is not per-step converged (10-19% of steps).
- Under the frozen-site scheme on G0, the converged march ends sharp or soft depending on its history, up to x_end.
- The values are not outer-grid converged.
- The Principle is not per-step converged at either cap.
- The rows stay NOT CONVERGED.

WHAT IT MAY NOT CLAIM:
- That the plain r61 equations have two fixed points.
- That R5 is excluded.
- That the states persist beyond 6e5.
- An outer-grid effect of 18%.
- Convergence of k-omega beyond Picard-cap independence.
- Any rescored row or blindness.

NOT CHECKED: I did not replay the 10 R105 run scripts or the control logs (the coordinator is doing that). I did not run pytest, did not do a base-commit run of turbmom_r105_default_wj.py, and did not run the base replays of the two DIFF logs. Files: /home/user/transition-research/reports/turbmom_results/R105.md, /home/user/transition-research/validation/turbmom_r105_verdict.py, /home/user/transition-research/src/turbmom/walljet.py (all at 4dd15b4).
```
