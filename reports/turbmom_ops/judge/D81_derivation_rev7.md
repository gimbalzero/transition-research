JUDGE REPORT  mode=DERIVATION  item=D81 §9 + §9.1 + §9.2 (K2b)  commit=2e3f0ce
VERDICT: SOUND WITH LIMITS. K2b may run, screen-grade, once the script follows the reading in finding 1.

Reason: §9.2 closes forks 1–3 from report 7. One new inconsistency is left. The operative rule settles it, and the script must follow that rule, not the sentence that glosses it.

What I did:
- `git diff --stat 71fc41a 2e3f0ce`. The only changes are text: derivations.md, RESTART.md and the judge file. No code or validation file changed since report 7 re-ran the four checks, so I did not re-run them. No K2b script exists in any branch.
- Read §9, §9.1 and §9.2, `rolls_steady.ptc`, `couette_fixed_tau`, `mean_wall_shear`, `rolls.Problem.eigs`/`jacobian`, and `turbmom_rolls_base_check.log`.

FINDINGS
1. Residual fork in channel seed agreement (derivations.md, §9.2 "Fork 3", third bullet).
   - The rule reads seed agreement on Δ.
   - The next sentence says "this is the same test as on e_2D". That is true of the difference e_a − e_b, but not of the tolerance.
   - Reading A: 0.02·max(|Δ_a|,|Δ_b|,1), which is 0.02 point for |Δ| ≤ 1.
   - Reading B: 0.02·max(|e_a|,|e_b|,1). With e_1D = +3.487 (R2) and Δ in [−1, 1], that is 0.05–0.09 point.
   - Two seeds that differ by 0.02–0.09 point would be UNRESOLVED (no verdict) under A, but could be SURVIVES under B. So the fork can move the channel row.
   - The operative sentence ("read on the decision number … Δ for the channel") gives reading A. A script that uses the e_2D tolerance is not the frozen test, and AUDIT will score it as a deviation.
2. Fork 1 is closed. I re-derived the size myself.
   - At a mean τ_w 0.1% off 1, √τ_w changes U_b⁺ only through the outer increment above y⁺ 100. That increment is about 5 of the 21.8 in U_b⁺, so the effect is about 0.1 × 0.23 ≈ 0.025 point. That agrees with §9.2.
   - At steady state the integrated x-momentum balance gives a mean τ_w of G·h = 1. The 1D channel bases log τ_w = 1.0000 on both grids.
   - Not verified: whether the one-sided node derivative stays within 0.1% in 2D. If it does not, the run is VOID, which gives no verdict rather than a wrong one.
3. Fork 2 is closed. The precedence is now explicit ("takes precedence over §9.1's …").
4. Fork 3 is closed for the R1/R2 rule on Couette e_2D and on channel Δ. The channel formula is written out.
   - Minor: the Couette reference value is implied to be R2's (§9.1 "R2 value carried") but is not written out. The effect is second order (2% of the R1–R2 gap) and cannot move the verdict in practice.
5. The finding 6 change (λ_b = max over n = 1…nz/2 of Re λ at nβ, Problem.eigs with nz 8) is determinate. Two readers get the same number.
   - At nβh up to about 320 (channel R2) the y-grid may produce spurious eigenvalues. A larger λ_b only shrinks dt.
   - The worst case is NO STEADY STATE or VOID, which gives no verdict, not a wrong verdict.
   - The saturation check validated the cap with the fundamental's λ only, not with this rule.
6. Findings 4, 5, 7 and 8 are now stated as I wrote them in report 7.
7. Scope. The owner direction committed in RESTART.md (aa9d0e9) asks that every dimensional reduction be named as a ledger assumption with the test that would lift it. In §9–§9.2, streamwise invariance (2D-3C) and the single spanwise period appear only as the setup and as a claim limit. Neither is named as a ledger assumption for K2b. This does not affect the verdict, but it limits what K2b may claim.

WHAT THE RESULT MAY CLAIM: screen-grade drag of the converged steady 2D-3C root(s) reached from the two frozen seeds, at the frozen single periods, measured on the outer increment above y⁺ 100.

WHAT IT MAY NOT CLAIM:
- that the root is stable or is the attractor;
- that NO STEADY STATE means unsteady flow;
- that the cap was necessary;
- anything at other periods, for α ≠ 0 or oblique modes, or in 3D or unsteady flow;
- that the Couette row is independent of the DNS inner layer;
- any evidence for a law, or any number on the scoreboard.

NOT CHECKED:
- Re-runs of the check scripts: the code is unchanged since report 7 ran them.
- The 2D node-derivative τ_w against G·h: there is no 2D turbulent run yet.
- Eigenvalue spectra at the high harmonics: not computed.
- Run time and memory of K2b.
- Uncommitted runs.

Files: /home/user/transition-research/reports/turbmom_derivations.md (§9.2, at the end), /home/user/transition-research/reports/turbmom_ops/judge/D81_derivation_rev6.md, /home/user/transition-research/src/turbmom/rolls_steady.py, /home/user/transition-research/validation/turbmom_rolls_base_check.log
