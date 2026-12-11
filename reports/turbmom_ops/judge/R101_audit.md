# Judge report: R101 AUDIT (verbatim)

```text
JUDGE REPORT  mode=AUDIT  item=R101  commit=9210125 (results); main HEAD bba68e3; freeze 2049005 + 7175b66
VERDICT: UPHELD WITH LIMITS
The frozen test was run as written and the verdict follows from the log and reproduces. But the diagnosis and the "withdrawn-claim follow-up" claim more about the digitised dissipation than a test that sees ε only through ε^-¼ can support.

FINDINGS (most serious first)
 1. The withdrawn-claim follow-up overclaims (R101.md, last bullet). It says R101 "removes" the assumption that the digitised Pirozzoli source was unreliable, at Re_τ ≈ 500. The HUNT #1 σ_eff ≈ 2.5 figure was built from T = −(P−ε) taken from the digitised ε (hunt_k_diffusion.md:15). R101 compares only Λ_DNS, and Λ ∝ ν_t^¾ ε^−¼ (turbmom_r98_couette_oracle.py:42-50; I re-derived this). A 3% agreement in Λ therefore allows ε to differ by roughly 12%. In the LM core, P−ε is only about 10% of ε (LM 100π row y/δ 0.648: P 6.02e-3, ε 6.69e-3). So R101 cannot vouch for the transport flux that σ_eff rests on. By the same weak sensitivity, diagnosis bullet 1 ("does not depend on the digitised Pirozzoli dissipation") is too strong. What R101 actually shows is that the Λ profile and drag share are reproduced at 509. The "R99's core share" in that bullet is also unqualified: R99's 989 value is untested.
 2. The box effect, not sampling, is the real spread, and the write-up treats it unevenly. The sampling spread moves R2 − R1 by only ±0.09 (log:70). The 20π box moves it by +0.56 and Λ by up to 7% (log:58,68). The 20π box is the one closer to Pirozzoli's streamwise length, yet it sits further from R99 (+4.15 against +3.32; Λ 1.474 against 1.346 at y/h 0.9, about 9%). That undercuts "the same Λ_DNS profile ... from a different code and box" (diagnosis bullet 1), which holds only for the 100π box. The verdict margin (3.59 − 2.4 = 1.19) still exceeds both spreads, so the band verdict stands.
 3. The restored ledger #2 wording (assumptions.md row 2) says "18–38% at y/h 0.6–0.9 ... on two sources". That is the LM 100π range only. On Pirozzoli-509 the log gives 17–35% (log:59) and on LM 20π 21–47% (log:58). The wording drops the box spread and the 989 value from the old entry.
 4. Some reported numbers have no two-grid check: R2± (log:28-29,47-48) and SWAP (log:52-53) were run at n 1600 only, which breaks the hard rule for every reported number. The risk is low, because the base runs agree to 0.004%.
 5. The write-up says "verify_logs OK at 7175b66", but the script is not in 7175b66. Mtimes: the script was saved at 04:36:46, 28 s after the freeze commit, and the log at 04:36:55. That fits the parent's account of a filename fix (script line 34) followed by one run of about 1.6 s. I cannot verify that nothing was run earlier. The stdev mtimes equal the commit time, so mtimes are weak evidence either way.
 6. A minor README error: the RSTE_k stdev files do have a Balance column, contrary to data README line 20.

CHECKED AND FOUND CONSISTENT WITH THE FREEZE
- Target: 1/u_τ from the header (script:52), with the 0.1% last-row check passing for both boxes.
- The 20π case uses its own Re_τ 502.635 and its own target.
- Columns are right: dU/dy is mean column 3; uv is vel_fluc column 5, passed as |uv|; ε is RSTE_k column 7 (headers checked).
- The σ formula matches gate fix 6, uses stdev column 5 and column 7, and is applied pointwise to R2.
- The C_f tolerance is 0.1% (script:81).
- The downgrade rules are implemented (script:173-180).
- The reproduction control holds: all six values within 0.005 point.
- I recomputed the verdict: R2 − R1 = 3.59 (≥ 2.4) and |R2 − ORA| = 0.28. At ±σ it is 3.51 and 3.68, with |R2 − ORA| 0.19 and 0.37. The 20π box gives 4.15 and 0.26. All rows fall in REPRODUCED.
- `verify_logs` OK at bba68e3 (1.6 s).
- a = 2·LW7 = 2.858.

BASELINES: none. This is an assumption test, so none is required.
INGREDIENTS: no rule. Since R100 it adds the 0.1% tolerance, the σ_Λ propagation and the 20π downgrade rule.

WHAT THE RESULT MAY CLAIM: In cpflow D7, R99's construction run on Lee–Moser tabulated budgets at Re_τ 501 (100π box) gives R2 − R1 = +3.59, which is within 0.3 of R99's Pirozzoli-509 value. The verdict is robust to the authors' sampling σ and to the 20π box. The Λ_DNS excess is reproduced within 3% in the 100π box.

WHAT IT MAY NOT CLAIM: That the digitised Pirozzoli ε, or its transport, is validated; R101 tests ε only to the ¼ power. That the HUNT #1 σ_eff anomaly is re-opened or supported. Anything at 989 or 1975. A Reynolds-number effect. That the R99–R100 gap must come from Re or HO's conversion: HO's own code and box are not excluded. That box effects are small relative to the 509 comparison. Anything about a law.

NOT CHECKED: I did not compare LM ε directly with Pirozzoli's ε, because that would mean running new code. I did not re-run R98, R99 or R100 beyond R101's built-in control. I cannot verify that no LM quantity was computed before 7175b66.
```

## Parent reply
See reports/turbmom_results/R101.md, "Audit annotations". The σ_eff question the judge says R101 cannot settle was
then tested directly on the tabulated LM transport (HUNT #1 follow-up 2, pre-registered at 6fca9d8): reproduced.
