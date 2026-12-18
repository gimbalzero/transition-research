REFEREE REPORT  item=D85 rev 1  commit=ab54a330  judge_report=reports/turbmom_ops/judge/D85_derivation_rev1.md (main, e10ba92)
VERDICT: CONCUR WITH ADDITIONS
The judge's two SOUND WITH LIMITS verdicts hold up against the committed files. Three limits need adding. One concerns the judge's own A5m finding, which its "may not claim" list leaves out.

What the verdict allows: freezing P2r and P3r, and recording Part B as a scoped paper negative with no constant fitted.

OWN READING (written before I read the judge's report)
1. T85.2 sign (validation/turbmom_d85_tensor_form.py:534-552, data/backstep_driver1985_profiles/profiles_alpha0.csv).
   - I wrote my own script using a different slope: a 5-point least-squares fit at the −uv peak, plus the band maximum over −uv ≥ 0.5 of the peak.
   - Measured l/(κd) comes out at 0.13, 0.14, 0.16, 0.32, 0.47 and 0.65 for x/H 1-4. The log gives 0.11-0.60, and validation/turbmom_d42_step_ownership.log A2 gives the same l_pk values (0.0383, 0.0482, ...) from a separate script.
   - Using the band maximum at x/H 4 raises the ratio to 0.95, so the excess is weak there. The sign is robust at x/H 1-3.
   - "Factor 9 / 6" is 1/0.11 and 1/0.16: correct.
   - Unchecked by anyone: reading B's "first argument drops out" needs τ̂_o = |τ_F|/|τ_w| > 1. Here τ_F is the A85.2 ray integral of f, not the measured −uv. Peak −uv is about 0.007 U_ref², and |C_f| ≤ 0.001 under the bubble (cf_table3.csv), so it is plausible, but it is not computed.
2. Does P3r discriminate? The committed scorecard (validation/turbmom_scorecard_sep.log, R114.md:254) gives S-A x_r 6.110 and 6.193, and k-ω 6.698, with coarse value about 6.285 from the +6.58% grid change. Both are ≥ 6.0, so §11.4's "not committed (not checked)" is wrong.
3. Part B arithmetic, by hand:
   - Plane-jet c is at most 1.45/1.262 = 1.149, and round-jet c is at least 2.04/1.609 = 1.268, so the common interval is empty under A80.
   - B6r: 1.006/0.982 = 1.025. This matches the log.
   - verify_logs on the script: OK.

JUDGE FINDINGS CHECKED
- Prev-7, A5m is a tautology: CONFIRMED. At lines 225-227, `np.where(valid, 0, np.where(abs(tauwj[0])>0, 0, -1))` is 0 on both branches, and "(sigma.march: all)" is a literal string.
- N1, P3r is not blind to the step's data: CONFIRMED. The band has been in data/backstep_driver1985/README.md since 2026-12-11, and §11.7 declares the reading of the LDV profiles. ladder.log:210-213 shows no Principle or textbook 2-D run.
- N2a, grid moves on this row: CONFIRMED. sepscorecard log: S-A −1.34%, k-ω +6.58%. N2b and N2c are reasoning; I agree that the §11.4 text does not settle them.
- N3, item 7a off-chord in 2-D: CONFIRMED by reading item 5 and §11.1. Both define it only along n_x.
- N4: CONFIRMED (see own point 2). The textbook part is reasoning: no committed 2-D textbook run exists.
- N5: CONFIRMED. d42 log A4 gives near-floor l/(κy) of 2.0-4.3 at y/H 0.15-0.20 for x/H 6.5-10. The script uses U ≥ 0.99 Ue (line 547).
- N6: CONFIRMED. Lines 258 and 272 both call SG.length, and code_layer re-implements march.geometry rather than calling it.
- N7: CONFIRMED. assumptions.md:246 still reads "the D85 B6 kill does not use it".
- N8: agreed as scoping. It is reasoning, not a computation.
- §0 identity: UNCHECKED. I did not diff 601e703.

MISSED BY THE JUDGE (none of these changes the verdict; they add limits)
a. The judge itself found A5m to be uncomputed, yet "WHAT IT MAY CLAIM" still covers today's inputs on the marched types. Add this limit: E85.5's marched-ownership statement and A5m may not be cited as a computed check. The witness for marched ownership rests on A9's arrays only.
b. Add this limit: P3r's sign also rests on τ̂_o > 1 from the ray traction (A85.2) in the shear layer. That condition was not computed on the step data, so it is part of the condition alongside T85.2 and A85.8.
c. The judge ruled the 0.5% solver-to-solver term of P2r unchecked. Note also that the 2% two-grid criterion is agreement between two grids, not error against the 1-D value. P2r is an implementation check, which §11.5 already says.

STORAGE: ok.
- The first line is its own header, it names commit ab54a330, and the file is unchanged since e10ba92.
- The PREVIOUS FINDINGS section paraphrases the earlier report and does not quote it.
- Two points to note:
  - The remote branch tip is now ba8981f, past the judged commit, and that later commit is unjudged.
  - The judge's RAN line says it registered the worktree with `git worktree add`, which writes git metadata. Its instructions say read-only.

NOT CHECKED: whether §0 is byte-identical to 601e703. I also did not check the 0.5% solver-audit figure, the principle-c1 calibration, or the τ_F ray integral on the step, because the step has no committed pressure or 2-D field to integrate.

Files: /tmp/claude-0/s/755704392552/scratchpad/j85r1/validation/turbmom_d85_tensor_form.py, /tmp/claude-0/s/755704392552/scratchpad/j85r1/reports/turbmom_derivations.md (§11), /home/user/transition-research/reports/turbmom_ops/judge/D85_derivation_rev1.md, my check script /tmp/claude-0/s/755704392552/scratchpad/t852.py
