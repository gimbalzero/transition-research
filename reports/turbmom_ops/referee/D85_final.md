REFEREE REPORT  item=D85 final (through §12.9)  commit=6fa170f2  judge_report=reports/turbmom_ops/judge/D85_derivation_final.md (main, 820d8cf)
VERDICT: CONCUR WITH ADDITIONS
The judge's verdict holds: both parts are SOUND WITH LIMITS, D85 may close, and P3rB runs only after the six GATE items. I could reproduce every finding I checked. Two more limits apply to how τ̂ is described.

OWN READING (written before I read the judge's report; run on the extract /tmp/claude-0/s/755704392552/scratchpad/j85f)
1. Do the T85.2 ratios depend on how the slope is taken? I wrote my own script (/tmp/claude-0/s/755704392552/scratchpad/ref/t852.py) on data/backstep_driver1985_profiles/profiles_alpha0.csv. It takes dU/dy at the −uv peak three ways: a 5-point quadratic fit, a forward difference and a backward difference. None of these is the author's np.gradient.
   - Reading B ratio l_meas/(κd):
     - x/H 1-4: 0.10-0.65. The log gives 0.11-0.60.
     - x/H 5-12: 0.69-1.33.
   - Every station stays on the same side of 1, so the over-statement early in the bubble does not depend on the differencing.
   - §12.9.3's corrected ranges match log lines 104-111 (0.70-1.23 for reading B, 0.80-1.33 for reading A).
   - verify_logs.py on validation/turbmom_d85_tensor_form.py: OK.
2. §12.8 says τ̂ < 1 "would weaken, not reverse" the sign. Under reading B, l = κd·τ̂^p when τ̂ < 1, so the sign reverses once τ̂^p falls below the reading-B ratio. With p = 0.639 that happens for τ̂ below about 0.04 (x/H 1), 0.17 (x/H 2.5), 0.30 (x/H 3) and 0.51 (x/H 4). The sentence is false in that range.
3. Is P3rB blind to PT? I searched the validation/ logs for any separated-row run of the Principle, PT or a mixing length and found none:
   - turbmom_rans2d_backstep*.log are S-A runs;
   - D39 says "no step solve";
   - D42 and D53 are data and S-A fields only.
   The claim "blind to PT's output only" stands. The booking asymmetry (a fail conjunction without A85.2 and the forks) is the third weak point. The judge raised it as well.

JUDGE FINDINGS CHECKED
1. The claims file and the text state P3rB differently: CONFIRMED. The P3rB entry in claims/D85.json says "assumption test of A85.8 (with T85.2)", with no τ̂ and no A85.2. §12.8 and §12.9.4 each give a different condition set.
2. The booking is asymmetric: CONFIRMED in the text. §12.9.4's fail conjunction leaves out A85.2, which §12.8 includes.
3. "Weaken, not reverse" still stands: CONFIRMED, with the thresholds in my point 2.
   - x/H 1: τ_w is consistent with zero (C_f table 9e-5 at x/H 0.484, −1.1e-4 at 1.804).
   - x/H 3: τ_F −0.00209 and τ_w −0.00031 have the same sign (log line 118).
4. Stale text in §12.4 ("fully defined now"): CONFIRMED.
5. The P3rA entry keeps frozen_at with outcome "withdrawn": CONFIRMED.
6. §0 is unchanged apart from one trailing blank line: CONFIRMED. I extracted §0 at 601e703 and at 6fa170f; the only diff is one added blank line.
- Rulings on findings 5 and 7: CONFIRMED.
  - A5m is absent from the JSON.
  - One wording point is NOT SUPPORTED. The judge says "14 exact claims, down from 15". The index column that went from 15 to 14 is "Numeric witness" (e220ce2d against 6fa170f). The file has 28 exact claims. The fact the judge relied on, that A5m was removed, is correct.

MISSED BY THE JUDGE (none changes the verdict)
- §12.8 calls τ̂ ≥ 1 "marginal at x/H 4" (1.2). That number depends on the method. Using the measured peak −uv as the traction, with the same C_f table, gives −uv/|τ_w| = 24-1200 at x/H 1-4 (24.5 at x/H 4). The marginal value comes from T85.3's crude A85.2 ray integral, not from the measured stress.
  - D85 may therefore not claim either "τ̂ ≥ 1 holds" or "τ̂ is marginal at x/H 4" on the data.
  - GATE item 3 is load-bearing: the choice of τ̂ definition alone can change what is recorded.
- In reading B the τ̂ thresholds that would reverse the sign are 0.04-0.51 (my point 2). This puts numbers on the judge's "may not claim that τ̂ < 1 cannot reverse the sign".

STORAGE: ok.
- The first line is its own header ("JUDGE REPORT mode=DERIVATION item=D85 final commit=6fa170f2"), and it names the commit judged.
- The report is not mixed with the e220ce2d report. That report is stored separately (D85_derivation_rev2_s12_8.md, header commit=e220ce2d) and is referred to, not quoted.
- Two small departures from the judge's format: there are two VERDICT lines (Part A and Part B), and there is an extra RULING section.

NOT CHECKED:
- tools/check_claims.py, because it needs a git checkout and I created no worktree.
- The sign of the 2-D top-wall traction (fork b), because it needs a solver.
- Unfetched refs, for any PT step run.
- Part B numbers beyond the judge's "unchanged" ruling. I did not diff e220ce2..6fa170f myself for Part B.
