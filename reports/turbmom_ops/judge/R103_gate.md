# Judge GATE report: R103 (verbatim)

JUDGE REPORT  mode=GATE  item=R103  commit=8667d31 (the sha I was given, 541a4ba1f93f..., does not exist in this repository: `git cat-file -t` fails and no branch contains it. I judged HEAD 8667d31, which is the commit that adds both R103.md and R103_design.md.)
VERDICT: FROZEN WITH LIMITS
The test can be run as written: the constructions match the code exactly, and the A and B windows cannot overlap. The label on outcome C, two arithmetic slips and a missing convergence-flag rule should be fixed before launch.

FINDINGS (most serious first)
1. Verdict C is labelled "K RESPONSE" (R103.md, verdict list and meaning list), but its trigger, |X_b − B| ≥ 0.6, measures distance from the discriminator's own k-fixed estimate. The design gives that estimate ±0.3 and names the 9-point interpolation as its main error source (design file, NOT CHECKED section). A miss of 0.6 or more can therefore be estimator error, not k responding. No k diagnostic is frozen to support C (R99's script prints model k at y/h 0.1–0.9; R103 does not require it). Fix required: either rename C to "departs from the k-fixed estimate", or freeze a k-profile check that C must also meet.
2. The B window is centred on numbers from an uncommitted script (scratchpad est.py, design SEEN section). The frozen numbers make the test runnable, but nobody can reproduce B's centre or its ±0.3. That is a recorded limitation.
3. Arithmetic slip: the k-fixed X_b − X_d at 989 is −10.62 − (−12.93) = 2.31, not 2.21. The wrong value is in both R103.md (reported line) and the design file. Reported only, but it must be corrected before launch or the rival D comparison is scored against the wrong value.
4. Rival F: B gives I(509) − I(989) = 0.88 − 0.90 = −0.02, but the file says 0.02. "Flag above 0.3" does not say whether the absolute value is meant. Fork: reading A flags only I(509) − I(989) > +0.3; reading B flags |·| > 0.3.
5. Convergence: C4 tests only the 2% change in C_f. R99 also required the stop test (converged flag) to be met (r99 script, conv_ok). R103 does not say whether an unconverged run fails a control. The file also names no verdict label when a control fails ("voids the verdict" only). Both should be stated.
6. Grid rule: GRID-LIMITED checks only I. B and C compare absolute X_b against windows of 0.3 and 0.6, but the only grid check on X_b is C4's 2% in C_f, which is about 2 drag points. In practice R99's grid changes were 0.004%, so the risk is low, but the rule is looser than the windows.
7. Rival D: the design table gives D the same X_b and X_d predictions as B ("as B"). So the "X_b − X_d against rival D" line cannot separate D from B. A B outcome does not exclude D.
8. LM 501 has no reproduction control against the R101 log. It is reported only, so this is minor.

Verified:
- Constructions. cpflow's oracle path gives L = ½·D·Λ_u and L_eps = 2L = D·Λ_u. Native D7 with cap 'W' gives cap = ∫|τ|/τ_w = 1 = h for Couette (split s_sp = 1), and blend(LW7·y, 1, 2) = LW7·y·[1 + (LW7·y)²]^(−1/2). This equals ½·a·y·g with a = 2·LW7 = 2.858388 (computed). So DEFo is the same as DEF, and C2 is a valid convention check.
- m: a·y·m equals R99's r2_len exactly. Where w > 0 we have y > 0.35, so max(y, 0.35) has no effect.
- X_d is the n = 2 blend with Λc = 2 applied to the R2 length. The design's g values (0.841/0.707/0.573) match my computation.
- Windows: the A centre DEF + R2 − R1 = −12.70/−11.55 sits 0.92/0.93 from B. With C1's ±0.1 on each of the three terms the gap is still at least 0.62 > 0.6, so A and B cannot both hold. C excludes both by construction.
- C1 values match validation/turbmom_r99_couette_decomposition.log lines 32–47.
- No duplication: R99, R100 (solve_named) and R101 run only DEF/R1/R2/ORA. The R99 audit (line 52) names this reverse run as missing. No r103 script or log exists yet.
- Peeking is declared (SEEN section). No outcome is framed as evidence for a law ("None of these is evidence for a law").

WHAT THE RESULT MAY CLAIM: whether, in cpflow D7 with the n = 2 blend cap, the factorial interaction I in the drag-error metric is within 0.3 of zero, or within 0.3 of the k-fixed estimate, at Pirozzoli 509/989.
WHAT IT MAY NOT CLAIM: anything about the principle/sigma solver, other cap forms, or a Couette core law; a k mechanism behind C without a k diagnostic; that rival D is excluded; additivity in velocity units or any metric other than the one frozen.

NOT CHECKED: no solver runs (the gate is before launch). I did not re-run the R99 log through verify_logs. I did not read R98's oracle_from beyond its signature or the derivations file.

## Parent reply
- The wrong SHA in the gate request was the parent's slip (a hash typed by hand, not copied from git). The judge reviewed the correct commit. From now on, the SHA is pasted from `git rev-parse` output.
- Applied before the run: 1 (C renamed, k printed as a diagnostic only), 3 (2.31), 4 (−0.02, absolute value), 5 (stop test in C4, VOID label), 6 (X_b also in the grid rule), 8 (LM 501 reproduction reported).
- Recorded limits: 2 (the estimate script is now committed with a log, so B's centre is reproducible; its ±0.3 is still the discriminator's judgement) and 7 (D is not separable from B).
