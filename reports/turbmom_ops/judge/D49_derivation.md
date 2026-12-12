# D49 derivation (judge, DERIVATION mode)

Reports stored verbatim.

## Report 1 (commit 5ab0355, branch line/stability, 2026-12-12)

JUDGE REPORT  mode=DERIVATION  item=D49  commit=5ab03550776fab7ccf3659286190faafa82d783a
VERDICT: UNSOUND
The arithmetic reproduces, but three things are wrong. E1's "hence" rests on an optimum that the inviscid problem does not have. R1 claims D47 source 4 "exists" (a determinate log layer), which the operator cannot give because κ needs a calibrated constant. P1 and P2 are not well-posed falsifiers: P2's 4200 bound sits inside the numerical drift of values implied by committed data.

What I ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d49_operator_scale.py` in a detached worktree at 5ab0355, using .venv python. Result: OK, exit 0. The worktree was removed afterwards. I also read the entry (reports/turbmom_derivations.md:4353-4446), the script, src/turbmom/meanop.py, lines/stability/STATE.md, the I10 prior-art report and the draft diffs ead49fe→da96b7b→688e90e. I re-derived E1 and E2 by hand.

FINDINGS
1. E1 (derivations.md:4372-4377) is not exact as used. The invariance itself holds: I checked it by hand and the sympy residuals are 0. But when α=0 and ν=0, the pressure vanishes and v, w stay constant, so u = −U′v₀t. With U′ = u_τ/(κy), the gain grows like (u_τT/κy₀)² and is unbounded as y₀→0. No optimum exists at finite y_c for any horizon T, so "if the optimum has height y_c…" never applies. The sentence "the operator supplies a length ∝ y… with no constant" does not follow. R1 itself (T/t_s rising from 22 to 102) shows that viscosity sets the height map.
2. "No constant" and "D47 source 4 exists" (R1, Statement) overclaim. D47's question is whether κ is determined. Under E1, w/y_c carries no κ, so turning w into l_m needs a calibrated factor a. That factor is 0.26-0.27 at Re_τ 550 and 0.30-0.31 at 2000 (log, part 4), which is not constant. STATE.md:86-88 already reports κ≈0.33 for the compromise value. The operator also carries ν, which is D47 item 8b (open). What R1 shows is a diagnostic on the measured mean, not a determinate log layer.
3. Convergence: the 2% rule fails for every quantitative R1/R2 number, and only N was varied.
   - w/y_c (log window): 1.49→1.44 (550) and 1.25→1.31 (2000), changes of 3.4% and 4.8%. The entry quotes only the fine-grid values.
   - Log/core ratio: 1.112→1.175 at 550 (5.6%) and 1.358→1.311 at 2000 (3.5%).
   - Core l_m/w at 550: 0.234→0.229 (2.1%).
   - The β grid (steps ×1.22 at 550, ×1.285 at 2000, about ×1.32 at 4200), the T+ grid (steps ×1.38) and the 200-mode truncation were never varied.
   - The Re_τ 550 "log window" contains one optimum per resolution (log: y_c+ 73.7 and 75.5; T/t_s "27.1-27.1"), so the 550 ratio and P2's 950 bound rest on single points.
   - Effect: R2's qualitative sign at 2000 survives the drift. Its percentages, and P2's margins, do not.
4. P2 is not blind in practice and is likely undecidable at 4200. validation/turbmom_highre_wall_targets.log, which is in SEEN, gives core l/d at η=0.5 of 0.1137 (2000) and 0.1223 (4200), 7.6% higher at 4200. If w/y_c stays as at 2000, that implies a ratio of about 1.23 against the bound ≥1.20. That margin is smaller than the 3.5-4.5% drift. My estimate comes from reading the log, not from a run. The stated rationale ("rose… as the log window lengthened") ignores this data. Lee-Moser 5200 gives 0.1182, a 3.5% DNS-to-DNS spread, yet the entry says the measurement spread is "not quantified here". The falsifier is "beyond those errors", with none of the errors stated as numbers.
5. P1 is mostly a read-out of the β grid, and it was shaped after seeing data. The band [4.0, 6.2] is about two β steps wide. The 2000 rows already reach 5.84, and the coarser step at 4200 could leave the band for grid reasons alone. Draft 3 (688e90e) narrowed the P1 window from y+≥30, y/h≤0.55 to y+≥60, y/h≤0.5, after 550 rows at y+ 31.5 gave λ_z/y_c = 6.94. P1 at 950 interpolates between two computed Re_τ with the same code; it is a consistency check, and no rival is named.
6. The post-hoc analysis choices are undeclared. B4 says the definitions were fixed before S5/S6. However, the advancing-branch filter (da96b7b) and the log window y+≥60 were adopted after S5 showed l_m/w running from 0.15 at y+ 30 to 0.34 at y+ 100 (STATE.md:74). That window choice raises R2's log value.
7. P1/P2 settings fork:
   - "Horizons to 100 h/u_τ" vs the script's T+ ≤ 2e5. At 4200 the script setting stops at about 48 h/u_τ, so part of the core window would not be reached.
   - Nominal vs header Re_τ (934 vs 950; 4179 vs 4200).
   - load() hard-codes the hoyas_jimenez_Re{re} filename; the 4200 file is lozano_jimenez_Re4200.prof (column order matches).
   - N is left to the implementer, and its 2% test applies to the core value rather than the drifting log ratio.
8. R2 wording: "keeps growing in proportion… or nearly so". In fact w/y_c falls by 20-26% from log to core, so the operator supplies part of the cap. A finding about a two-definition, one-constant class is stated as "the outer cap is not supplied". Other functionals of the operator (for example the horizon-based scale T/t_s, which is not self-similar) are not examined. Scope the negative accordingly.
9. R3 misuses Zare et al. 2017 for its scope. The prior-art report (forced_linear_response_I10.md:13-15) says the result concerns the full covariance matrix at Re_τ 186, k = (2.5, 7), under white forcing, and "does not single out" the stresses. The heading "stresses under unfitted forcing" and the unscoped "not reachable" go beyond that. I could not check the paper myself.
10. R4/E2:
   - The criterion "S = J/(pN)" and the p values (1.5, 2.0 in the script) are defined only in the sketch-lane STATE.md, so R4 cannot be reproduced from the entry.
   - E2's k values are not used by part 3, even though the entry says that is their only use.
   - The S convention for the wake is not stated. Hand derivation gives k = U∞ b b′/ν_t, which requires S = (U∞/U_s)dy½/dx. The script checks only that the stated profiles solve ODEs written by the author, not how those ODEs were reduced from the governing equations. I re-derived both jet reductions and they are correct.
   - The round-below-plane modal ordering is already in validation/turbmom_r69_rayleigh.log (temporal), which the entry does not cite.
   - Only the continuation density was varied, not the domain Y.
11. Minor: the log header reads "draft 3" while the entry says "draft 1". κ≈0.33 and "about 30%" are taken from S5 and not computed by the check script.

Confirmed: the branch's only src change since merge-base 4b31a3a is the new src/turbmom/meanop.py. Nothing imports it except the D49 script, so no default changed. The SEEN claim holds: a grep of data/, validation/ and the results found no optimal-growth or λ_z quantity on 950 or 4200.

WHAT THE ENTRY MAY CLAIM: on the measured 550/2000 channel means, the molecular-viscosity α=0 optimal map gives λ_z/y_c ≈ 4.2-5.8. The outcome is β-quantised and these are not converged numbers. l_m/w falls from log to core by 30-36% at 2000 under post-hoc windows. Inviscid spatial amplification of the similarity profiles ranks the round jet far below the plane jet.

WHAT IT MAY NOT CLAIM: E1 as an exact source of the log length; "no constant"; "D47 source 4 exists"; "the operator does not supply the outer cap" for operators in general; that R3 concerns the stresses; that P1/P2 are discriminating blind tests as written.

NOT CHECKED: the Zare et al., Butler & Farrell and Markeviciute & Kerswell texts; a direct computation of the l_m windows at 950/4200 (I did not run new code, so the 1.23 figure is an inference from the committed log); the sensitivity of the meanop envelope to disjoint lobes.
