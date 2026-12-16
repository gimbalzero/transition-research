# Judge DERIVATION on D71 rev 2 (§8, at 0c6c57c), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D71 rev 2 (§8)  commit=0c6c57cb17e5fee6ffe5fcfb49b16fac516bd8a9
VERDICT: UNSOUND
The estimator is now algebraically right, but A1′ is not blind: committed logs, undeclared, already compute almost the same construction on the same data, and the edge-cap constant c was fitted with this construction. The band also leaves out a baseline offset that those logs suggest is several points.

PREVIOUS FINDINGS
- Answered: 1 (buffer layer and linearisation), 2 (P1, now two-sided), 4a/b/c/f (P2 and P3 dropped), 6 (assumptions table, #91, D71.json), 7 (claim narrowed), 8 (§1 and title), 9 (D70 §10 line), 10 (κ values).
- Partly answered: 3 (see F3–F4), 4d/e/g (new forks, F5), 5 (new undeclared exposure, F1).

FINDINGS
1. **Not blind; undeclared exposure.**
   - `validation/turbmom_edge_cap_apriori.py/.log` (commit cfd6dbe) uses the same steps on the same data. It takes the exact root 2τ/(1+√(1+4l²τ)), the measured τ = S − uv⁺ and κy⁺D·min(τ^p, 1−η/c), integrates U⁺ to δ₉₉, and computes (U_e/U_e,model)² − 1. It does this on Schlatter–Örlü ZPG (1421: −2.5%, 2537: +1.5%, 3969: +3.5%) and on Bobke b1n and m18n at x 787, 1226, 1666 and 2105 (b1n −10.9/−8.3/−6.3/−4.6; m18n −11.1/−8.1/−7.2/−9.9). These are older constants (κ 0.4066, A 26.03, p 2/3, D without √τ).
   - `validation/turbmom_apg_x600_apriori.log` (1d75826) uses the current constants and the exact root. It gives the inner part (y⁺ ≤ 100) at the A1′ stations x 596, 699, 1504 and 1797: b1n −17.6/−18.3/−14.4/−12.7, m18n −21.0/−23.1/−25.7/−23.7.
   - D71 declares neither file (grep of §1–§8). Its claim that only R5 is exposed is therefore false for R2 as well.
2. **c is calibrated with this estimator.** principle.py:17 says "c on one zero-pressure-gradient boundary-layer station". The edge_cap log shows c = 1.118 was fitted so that this construction gives zero at Re_θ 2001. X_raw(ZPG) is therefore near zero by calibration, not "cancelling a bias" (table row 2). §8 does not say this.
3. **The E/X baseline difference is left out of U_X but is probably of band size.**
   - With X_raw(ZPG) ≈ −2.5…+3.5 (F1) against Z_off6 −3.9…−5.6 (t2p.log:64-82), the gap is about 2–8 points.
   - Expected U_X: u_E alone is 0.16–1.86, and u_grad is ≈0 (F4).
   - So a cell can fail P from the baseline alone. Neither reading out of band includes this cause.
4. **U_X is not derived.**
   - u_grad compares np.gradient edge_order 2 with 1. That changes only the two end points, so u_grad is near zero by construction. It is not a derivative-method spread.
   - The "/2" factors and the linear sum are not justified.
   - u_E already merges u_x, u_num, s_off and σ_t. P is judged against one merged U_X, not against the prediction, measurement and numerical parts separately.
   - X has no two-resolution check (hard rule).
5. **"Exact" still rests on an assumption.**
   - Step 4 holds u_τ fixed and maps the change in U_e⁺ to C_f. A model at fixed U_e would change u_τ, and so y⁺ and τ⁺.
   - On a generic Reichardt+Coles profile (scratch, no project data), the log-law remap at fixed U_e changes X_raw from 19.8 to 17.6 at Re_τ 500, and from 16.3 to 14.7 at Re_τ 1300. That is about 10% of X_raw.
   - This is in neither the assumptions table nor the band.
   - Sensitivities on the same profile: u_τ ±1% moves X_raw by about ±0.25; Y ±3% by about ±0.5.
6. **Open forks.** For each, reading A and reading B give different X or a different status.
   - Where u_τ comes from: the `ut` column or the profile's wall gradient.
   - U_hi in sigma.edges: the `Ue` column or the profile top; and whether δ₉₉ in step 3 is the column value or edge/c.
   - How τ⁺ ≤ 0 is handled (clip or not).
   - How U_e⁺ is defined.
   - Mixed outcome: "P holds if all four in band" implies P fails otherwise, but "without a pooled verdict" says there is no verdict. The two readings leave ledger #91 either refuted or open.
   - Step 2 as written loses precision where 4l⁺²τ⁺ ≪ 1. I found up to 6e-4 relative error in S; this does not affect the result.
7. **K1 is nearly a tautology.**
   - sigma.parallel ('principle') iterates to the fixed point of the same equation. I ran it at Re_τ 550 (scratch) and got X_raw = 5e-5.
   - K1 passes no edge (sigma.py:510), so it does not exercise edges, the δ₉₉ increment, measured derivatives, the u_τ normalisation or the ZPG subtraction.
   - It checks the algebra only, not "the Principle's equilibrium" on a BL state.
8. **Not named.** The R2 caveat (LES momentum-integral residual, x 400–700, D69; t2p.log) means the measured total stress may not equal the balance stress at R2. It is not in the table.
9. **§6 is not superseded.** It still says D71 "can say" whether the lost stress is set by (a), (b) or (c), and that it "reopens family A". This contradicts §8's narrowed claim.

WHAT THE RESULT MAY CLAIM (after fixes): a per-cell comparison of the Principle's frozen-stress C_f shift (at fixed u_τ) with its T2′ excess. It is an assumption test of #91.

WHAT IT MAY NOT CLAIM: blindness at R2 or R5; that X_raw(ZPG) is an independent reference; that agreement or disagreement attributes the dip to any mechanism; any law.

NOT CHECKED
- No A1′ quantity on project data (per instruction).
- verify_logs was not rerun on the edge_cap, x600 or t2p logs.
- Near-wall resolution of the LES profiles.
- Whether the old-constant edge_cap numbers carry over to the current constants. I give magnitudes only.
