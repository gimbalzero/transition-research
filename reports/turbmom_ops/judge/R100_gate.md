# Judge GATE report, Result 100 (stored verbatim)

JUDGE REPORT  mode=GATE  item=R100  commit=45e7478cbb7c3e4a580192730678b51e82320469
VERDICT: FROZEN WITH LIMITS
The gated quantity (R2 − R1 at Re_τ 1975, n = 1600) can be built without ambiguity from R98/R99 code plus the D37 loader. But the reservation's motivation misstates the source discrepancy, it leaves out R99's ORA clause and its reproduction control without saying so, and it does not declare that DEF and R1 at 1975 are already in a committed log.

FINDINGS (most serious first)
1. The premise compares different ranges. R100.md:12 and :38 say the excess is "1–8% ... not 15–27%" at y/h 0.4–0.6. The committed R98 log (validation/turbmom_r98_couette_oracle.log, rows "Lam/y") gives Pirozzoli Λ/y = 2.947/3.106/3.339 at 509 and 2.929/3.126/3.376 at 989 for y/h 0.4/0.5/0.6. That is +2 to +18% over 2.858, not 15–27%; the 15–27% band applies at about y/h 0.6–0.9. At matched stations the disagreement is much smaller than claimed. R2 also replaces y/h 0.35–1.0, and no committed HO Λ exists beyond 0.6 (the D37 log covers 0.4–0.6 only). So the "<1.5 points" expectation has no computed basis. It is ungated (R100.md:39–40 says so), so this limits interpretation and does not block the test.
2. Undeclared prior knowledge. validation/turbmom_r89_step1.log:15 already gives cpflow couette1975 centreline velocity errors with no cap (+1.46%) and cap W (+5.96%). The same conversion reproduces R99's 509 numbers exactly: +3.78% gives −7.15 and +9.12% gives −16.02. So R1 ≈ −2.86% and DEF ≈ −10.93% drag at 1975, and DEF − R1 ≈ 8.1 points, were committed before the freeze. These numbers do not set the thresholds (2.4 and 1.5 come from R99), but R100.md does not declare them.
3. The criterion is weaker than R99's and this is not declared. R99's CORE SUPPORTED needed |R2 − ORA| ≤ 1.0 AND R2 − R1 ≥ 2.4. R100.md:44 keeps only R2 − R1 ≥ 2.4 and moves ORA to "reported" (:48). So "CONFIRMED" also accepts an R2 that overshoots far past the oracle or the target.
4. Fork on the reproduction control. R99 stopped INCONCLUSIVE unless DEF and ORA reproduced R98. R100.md:17 ("Everything not stated here is as in R99's frozen setup") could import that control (reading A: rerun Couette 509/989 and channel 1000 and gate on them) or not (reading B: run 1975 only). The verdict differs only if the control fails, which is unlikely with unchanged code.
5. Fork on the principle reference (reported, not gated, R100.md:49). Committed values for couette1975 include −2.7% (turbmom_lowre_damping.log:66), −2.4% (turbmom_local_damping.log:13), −2.2% (R12.md:10) and the U-error form +2.27 (turbmom_d4_stage1_wall.log:10). R100 does not choose one. R100.md:48–50 also lists no k-ω baseline, although turbmom_komega_baseline.log:12 gives k-ω 2006 −8.9%.
6. The bands do not come from a measured spread. The 2.4 threshold is R98's treatment difference and 1.5 is a convention (R99.md limits). The 0.35/0.45 joins were set with the estimates in view. Both are declared, by inheritance, at R100.md:54–59.
7. Minor fork with negligible effect: the driving Re_τ is not stated. turbmom.data gives Re_τ = 1975.309; R98's friction_reynolds median would be ≈1975.3; the budget file gives 2013.2. Only the budget value would matter, and the ε conversion clause implies mean-file units.

Freeze order: R100.md has one commit (45e7478). No R100 script or log exists yet. The D37 numbers (the source of the prediction) were seen; this is declared.
Ingredients: none new. Inherited: D7 constants, C = 0.1374, C_D = 0.8371, F = 2, a = 2·LW7, 0.35/0.45 joins, 0.05/0.10 oracle blend, convert factor 1.0789 (a 2% effect on r per the D37 log), lower half mirrored.
Ran: tools/verify_logs.py on validation/turbmom_d37_couette_ho2000.py, which gave OK (r = 1.014/1.049/1.084). Read R99/R98/D37/R89 logs and scripts, and checked turbmom.data couette1975 (Re_τ 1975.309, U_c+ 23.661 at y⁺ = Re_τ).

WHAT THE RESULT MAY CLAIM: whether, in cpflow D7 at Re_τ 1975 using HO tabulated ε (converted), replacing the length beyond y/h 0.45 by Λ_DNS moves Couette drag by ≥ 2.4 points, < 1.5 points, or in between.
WHAT IT MAY NOT CLAIM: that the Pirozzoli source is unreliable as distinct from a Reynolds-number effect (R100.md:54–57). That "CONFIRMED" matches R99's SUPPORTED (finding 3). That the D37 0.4–0.6 ratios predicted the outcome (finding 1). Anything about a law, a rule or the principle solver. That DEF − R1 at 1975 is a new measurement (finding 2).
NOT CHECKED: the HUNT #1 follow-up's σ_eff argument; whether cap="ls" with G = 0 is bit-identical to cap="none" (inferred from the numerical match only); judge/R99 audit text beyond its index line.

---
## Parent reply
Findings 1–5 and 7 were applied to R100.md before launch:
- the premise is corrected and the expectation is marked as having no computed basis;
- the R89 prior numbers are declared;
- R99's two-clause criterion is restored;
- reading A of the reproduction control is fixed;
- the principle (−2.7%, lowre_damping.log:66) and k-ω (−8.9%) references are chosen;
- the driving Re_τ is 1975.309.
Finding 6 is inherited and already declared.
