# Referee report: D86 amendments §12-§13 (lobe-end edge anchor)

REFEREE REPORT  item=D86 (§12, §13)  commit=726c6869  judge_report=reports/turbmom_ops/judge/D86_derivation_rev1.md (main 258a652)
VERDICT: CONCUR WITH ADDITIONS
P86b″ is now derived from the closure's own similarity problem, and my own independent code reproduces it. That answers my dissent on P86b. The judge's limits hold, but two more are needed: a rule for results that fall between the inner and the widened intervals, and a statement that no measured row chooses between L and M.

OWN READING (written before I read the judge's report)
1. **Is P86b″ derived?** Yes. I re-derived T2: ψ = xΦ(η) and τ = Λ²U′² give dτ/dη = −ΦU′, so s′ = −Φ/(2Λ). Λ matches sigma.H, and the today anchor at the 50% point matches sigma.edges:174.
   - I wrote a separate solver (/tmp/claude-0/s/755704392552/scratchpad/referee_d86b/sp.py). It shoots from the upper front downward with DOP853 and finds the edges by a damped fixed point instead of fsolve. It gives R = 1.62451 at r 0.6 and 1.62530 at r 0.9. The log has 1.6246 and 1.6254. My r 0.6 edge residual is still 5e-7, so the two agree to about 1e-4.
   - Replay: `verify_logs.py --jobs 2 validation/turbmom_d86_lobe_anchor.py` gives OK.
   - The value I SEEN-flagged is declared in §13.3. It is a number derived from the closure's equations, not from data, so this does not contaminate the prediction.
2. **Is the ±0.59% width defensible?** It is a chosen proxy, not a result. Log line 111: the lag model takes S_today to 0.05772, which overshoots the scored 0.05803. So the 0.59% gap is not explained.
   - One factor makes the transfer plausible. The scored march stops on thickness, not on x (scorecard.py:499: y09−y01 > 40·0.0659), and the fit window is in thickness ([dd_end/2, dd_end]). Both rules are therefore fitted over the same range of growth relative to the initial tanh profile.
   - **Missing outcome for a middle zone.** The claims file gives pass = [1.614, 1.635]. §13.3 falsifies only outside [1.614(1−e_R), 1.635(1+e_R)], which is as wide as 1.549-1.700. The entry does not say what a result in between is.
3. **Do P86d and P86c′ discriminate?**
   - The L column for jets, wakes and boundary layers is bit-identity: a regression test with no risk.
   - L and M are separated only by the sign of a change of under 2% in the wall jet. That compares two rules' code outputs, and no measured target is involved. §12.4's heading, "which rival does the data choose?", overstates this. No data row chooses between L and M.
   - Freezing these is cheap and honest as a test of the implementation and of the sign. It is not evidence for A86.1.

JUDGE FINDINGS CHECKED
1. Registry stale: CONFIRMED. constants/drafts/d86_lobe_anchor.json:132-135 still has "parabola in ln y (walljet.ym_interp)". The note (:3) still describes f of A86.2. There is no dip-tolerance entry.
2. Width chosen: CONFIRMED (log :111). 0.05772/0.05803 = −0.53%.
3. T1 is not independent; T2 is: CONFIRMED. Script :590-604 uses the √g′ quadrature with a front root search. T2 is now also reproduced by a third code (my point 1).
4. L/M differ by 0.055% on the spatial layer: UNCHECKED. I did not run rival M.
5. A P86c′ pass is near-tautological: CONFIRMED. On the judge's NOT CHECKED item: sigma.march defaults to remesh=False (sigma.py:718), and the scored wall-jet call (scorecard.py:522) does not set it. So "same grid" holds for the in-house path. SU2 is not covered.
6. U is weak, and M rests on P86c′: CONFIRMED (§12.4 text).
7. Lag term: UNCHECKED.
8. GATE ambiguity: CONFIRMED in part. §12.2 says "R is formed between runs with the same configuration" (base), but it never names the grid on which R is read.
9. Claims mislabel: CONFIRMED. D86.P1in has under=['D86.A2c'].

MISSED BY THE JUDGE (none changes the verdict; all restrict what may be claimed)
- **Middle-zone outcome (point 2).** Before GATE, decide what a result inside [1.614(1−e_R), 1.635(1+e_R)] but outside [1.614, 1.635] means. It should be NO VERDICT or "not falsified", never PASS.
- **No data choice between L and M (point 3).** A P86c′/P86d pass may not be described as the data preferring item 9′ over M.

STORAGE: ok. The first line is "# Judge report: D86 amendments §12-§13". The report names commit=726c6869, the commit judged. It contains no text quoted from db3d775; it cites earlier findings by number only.

NOT CHECKED:
- Rival M's spatial R.
- The position-dependent lag term.
- How the marched layer approaches similarity under item 9′ (A86.2″'s own failure mode). I did not run any march with item 9′, to keep the frozen test blind.
- SU2.
- Angenent 1988.
- The inventor's screens.

Files:
- /tmp/claude-0/s/755704392552/scratchpad/referee_d86b/sp.py
- /tmp/claude-0/s/755704392552/scratchpad/referee_d86b/sp.out
- /tmp/claude-0/s/755704392552/scratchpad/d86_726c686/reports/turbmom_derivations.md (§12 at :15556, §13 at :15665)
- /tmp/claude-0/s/755704392552/scratchpad/d86_726c686/reports/turbmom_ops/constants/drafts/d86_lobe_anchor.json
