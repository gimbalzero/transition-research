# Judge report: R101 AUDIT

Verbatim report received 2026-12-11; parent replies are in reports/turbmom_results/R101.md ("Audit annotations").

Verdict: UPHELD WITH LIMITS. The frozen test was run as written, the verdict follows from the log and reproduces;
the diagnosis and the "withdrawn-claim follow-up" claimed more about the digitised dissipation than a test that
sees ε only through ε^−¼ can support.

Findings (most serious first):
1. Withdrawn-claim follow-up overclaims: Λ ∝ ν_t^¾ ε^−¼, so 3% agreement in Λ allows ~12% in ε, while P − ε is
   ~10% of ε in the LM core; R101 cannot vouch for the transport flux behind σ_eff. Diagnosis bullet 1 too strong;
   989 untested.
2. Box effect (+0.56 point, Λ up to 7%) is the real spread, not sampling (±0.09); the 20π box is further from R99
   (+4.15 vs +3.32; Λ 1.474 vs 1.346 at y/h 0.9). Band verdict stands (margin 1.19).
3. Restored ledger #2 wording gives the LM 100π range only (Pirozzoli 17–35%, LM 20π 21–47%); drops box spread
   and 989.
4. R2± and SWAP reported without a two-grid check (low risk; base runs agree to 0.004%).
5. "verify_logs OK at 7175b66" but the script is not in 7175b66 (mtimes consistent with the parent's account).
6. README: RSTE_k stdev files do have a Balance column.

Checked consistent: target 1/u_τ with 0.1% check; 20π own Re_τ and target; columns (dU/dy col 3, |uv| col 5, ε col
7); σ formula and pointwise application; 0.1% tolerance; downgrade rules; reproduction control; verdict recomputed
(3.59, |R2 − ORA| 0.28; ±σ 3.51/3.68; 20π 4.15); verify_logs OK at bba68e3; a = 2.858.

May claim: R99's construction on LM tabulated budgets at Re_τ 501 (100π) gives R2 − R1 = +3.59, within 0.3 of
R99's Pirozzoli-509 value, robust to sampling σ and the 20π box; Λ excess reproduced within 3% (100π).
May not claim: that the digitised ε or its transport is validated; that the HUNT σ_eff anomaly is re-opened; anything
at 989 or 1975; a Reynolds-number effect; that the gap must come from Re or HO's conversion; that box effects are
small; anything about a law.
