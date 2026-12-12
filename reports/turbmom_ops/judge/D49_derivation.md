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

## Report 2 (DERIVATION re-check, revision 2 at 2b5112b, 2026-12-12)

```
JUDGE REPORT  mode=DERIVATION  item=D49 (revision 2)  commit=2b5112be35cb63988397a44dd870058ab433ada6
VERDICT: SOUND WITH LIMITS
The Re_tau 2004 negative holds and converges. The Re_tau 546 "9%" does not hold, because it disappears under the window used before the sketch. Two smaller items remain: a failing λ_z number is still printed, and the measurement spread is never stated.

WHAT I RAN AND READ
- `tools/verify_logs.py --jobs 4 validation/turbmom_d49_operator_scale.py` in a detached worktree at 2b5112b, with .venv python. Result: "OK", exit 0. The worktree has been removed.
- Read: derivations.md:4401-4499, the script, src/turbmom/meanop.py, STATE.md, lines.json, scoreboard.md, data/channel_dns/README.md and validation/turbmom_highre_wall_targets.log.
- Recomputed by awk from the committed log: the window means under other lower edges of the log window.

REPORT 1 FINDINGS
1. E1: resolved (4425-4428). I re-checked the no-optimum argument: p''-β²p=0, p_y(0)=0, so p=0 and the gain is unbounded as y0→0.
2. "No constant" and "D47 source 4": resolved. The Statement (4476-4477) disclaims both. STATE.md:8 still says "class statement on operators of the mean" (wording only).
3. Convergence: resolved for l_m/w and w/y_c. I recomputed every row of the log's matrix (4 axes, worst change 1.5%), and the ratios derived from them (2004: 1.257-1.269; 546: 1.087-1.106) also stay within 2%. Open: see F2.
4, 5, 7. P1, P2 and their forks: resolved, by withdrawal (4479-4483).
6. Post-hoc choices: declared (B6, B7), with results without the filter. Window sensitivity is not reported: see F1.
8. R2 wording: resolved (4461-4464, 4472-4477).
9. Zare et al.: resolved. It is scoped to the covariance matrix, Re_tau 186 and one wavenumber pair, and kept out of the result (4410-4414). I did not read the paper.
10. Wake S convention and R4: removed. Result 69 is now cited, and the far-field Y is varied (log part 3). Residue: see F4.
11. Header and κ: resolved; the entry and log both say revision 2, and κ≈0.33 is gone from the entry.

FINDINGS
1. The Re_tau 546 gap is created by the window.
   - Recomputed from the log (reference N, filter on), the log/core ratio of l_m/w against the lower edge of the log window is:
     - Re 546: 1.003 (y+≥30, 8 optima); 1.054 (≥40); 1.083 (≥50); 1.095 (≥60, 2 optima).
     - Re 2004: 1.162 (≥30); 1.221 (≥40); 1.26-1.27 (≥50 to ≥100).
   - The y+≥60 edge was adopted after S5 (B6). Under the earlier y+≥30 window the 546 gap is zero.
   - The entry says "9% apart" and adds only the two-optima caveat (4463-4464). It does not report this sensitivity.
   - The 2004 conclusion survives every edge I tried, with a gap of 16% or more. The "21%" figure is specific to the window.
2. A non-converged number is still printed. The λ_z/y_c row (4454) and R1's "about 4.5-5.6" (4457) quote numbers that fail the 2% rule at 2004: T +2.3% and modes +4.1% (log, final lines). This breaks 4445, "a number is kept only if every axis changes it by ≤2%". The mode-count axis also changes the number of log-window optima at 2004 from 17 to 15. So individual map points are not converged, only the window means.
3. Measurement spread is not stated.
   - The entry gives no uncertainty for the measured l_m.
   - From committed data: the spread of l/d between independent sources at matched Re_tau is at most 3.2% (highre_wall_targets.log:62-69).
   - The entry's core l_m agrees with that log's quadratic-fit estimate for HJ2000. At y/h≈0.5: 0.225×0.507≈0.114 against 0.1137. At y/h≈0.3: 0.0897 against 0.0879 (y differs slightly).
   - So the 2004 gap is large against both the numerical error (≤0.6%) and the committed spread (about 3%). The entry should say so, not leave it implicit.
4. Minor items:
   - "21% apart (ratio 1.264)" uses the log value as the base; the same ratio is 26% above the core value. State the convention.
   - B5 does not say that l_m is evaluated at y_c (script `lmsp(yc)`). That is a third analysis choice inside the "size definition" scope.
   - The log prints "S N ... ratio 0.072 (public bands, Result 90: 0.78-1.02)". This contradicts "No spreading criterion is evaluated here" (4470).
   - part2() is dead code.
   - The near-wall w/y_c jumps from 1.76 to 3.90 between adjacent horizons at 2004, y+ about 19. This lies outside the windows but shows that the half-power width is discontinuous on the map.

WHAT THE RESULT MAY CLAIM
At Re_tau 2004, for the α=0, molecular-viscosity optimal response of the HJ2008 mean, mapped by B6, the following holds. l_m(y_c)/w is 0.283 in the window y+≥60, y/h≤0.15 and 0.224 in the window y/h 0.35-0.55. These are converged within 1% on four axes. Under every lower log edge from y+ 30 to 100, the ratio between the two windows is at least 1.16. This is well above the numerical error and above the committed DNS spread of about 3%. So one constant does not map w to l_m in both regions.

WHAT IT MAY NOT CLAIM
- Any gap at Re_tau 546.
- That the 13% cross-Re log value rests on more than two optima at 546.
- A λ_z/y_c range.
- Anything for other size definitions, other evaluation points, oblique optima, eddy-viscosity operators or other Re_tau.
- Anything about κ or a log-layer source.

NOT CHECKED
- The texts of Zare et al. 2017, Butler & Farrell and del Álamo & Jiménez.
- Upper-edge sensitivity of the log window (I varied only the lower edge).
- Statistical uncertainty of HJ2008 itself, which no committed file gives.
```
