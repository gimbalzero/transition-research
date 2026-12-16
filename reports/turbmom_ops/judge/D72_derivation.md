# Judge DERIVATION on D72 (at 22aedab), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D72  commit=22aedabc8cc823f95e29e231ee9700ec7b3fdcb2
VERDICT: UNSOUND

D72 is not ready to freeze. The rule as written does not do what A72.1 and A72.3 say it does. The band merges sources that are not derived. P72a's premise rests on a different quantity from the one T72 measures. Several outcomes of the 2/3 rules have no verdict.

FINDINGS (most serious first)

1. **The rule contradicts A72.3, and meets A72.1 only as y/Y → 0** (reports/turbmom_derivations.md:8994-9009). For τ̂>1, p=0.639>½ makes the H argument bind. So l = κD·yF(Y−y)/(Y−y+yF).
   - Above y_s the length ratio to the Principle is F/(1+η(F−1)), with η = y/Y. With F=1.5 that is +20% at η=0.5 and +2% at η=0.9. So the middle and outer layers change, while A72.3 says the outer length is "unchanged".
   - "H then fades it" is wrong: the effect only fades as y → Y. This middle-layer lengthening is the family-A defect that D70 §3 found (validation/turbmom_d70_apriori.log, mid ratios 1.14–1.56).
   - Below y_s the implied ℓ_U is κyD(Y−y)/(Y−y+yF). At y_s with F=1.5 that is 0.81κyD, not κyD. So "l = κyD√τ̂" (line 8989) is not what the rule computes.

2. **The band is merged and not derived** (lines 9044-9049).
   - U adds the tolerance "5" (a scorecard convention, not a measured spread), 0.25 and 0.5 (from a judge's scratch run on a generic profile, which is not committed or reproducible), 0.1·max(|X_P−X_ref|,|X_72−X_ref|), and u_ref. The prediction, measurement and numerical parts are not stated separately.
   - Rkein has no stated uncertainty (its README says "none stated").
   - The 0.1·max term widens X_72's tolerance in step with the Principle's own error.
   - The 2:1 check is used only as a gate. Its error (up to about 2 points) is not in U.
   - X_ref is not independent: c was fitted with this estimator (D71 §9).
   - The ZPG match is on Re_θ, but Rkein's Re_τ (760–1257) is far below that of a ZPG layer at the same Re_θ. The ZPG estimate drifts with Re (−2.5 to +3.5 points, D71 §9). That bias is not in U.

3. **P72a's premise rests on a different quantity** (lines 9052-9054).
   - The seen Bobke deficit of −13 to −26 is for the inner part only, y⁺≤100 (lines 8938-8941). T72's X is a whole-layer number.
   - The whole-layer Bobke numbers (−4.6 to −11.1, older constants) against ZPG (−2.5 to +3.5) straddle the P72a threshold, which is about −6.5 or lower.
   - Not declared: validation/turbmom_d70_t2p.log:70-75 shows the Principle's Rkein march C_f at +40.6 and +19.2, the opposite sign. §6 says only "UNRESOLVED".

4. **The ≥2/3 rules do not map every outcome** (lines 9060-9066).
   - P72b counts all β, while P72a counts only β≥1. So "removes the deficit" can pass on stations that had no deficit.
   - There is no minimum count of resolved stations.
   - P72c has no verdict if it fails. It is probably vacuous: by E1, p⁺>0 gives τ̂>1 next to the wall at every APG station.
   - The P72b-fail branch names only A72.1 or A72.2. It leaves out A72.3 and the estimator's own assumptions.
   - The "y-resolved split" of a nonlinear X is not defined.

5. **The table is incomplete.**
   - Missing as closure rows: frozen stress, the fixed-u_τ mapping, and the choice of ZPG reference.
   - "−uv⁺→τ̂" is listed as an exact limit (line 9075), but it is an approximation: at y⁺=30, dU⁺/dy⁺ ≈ 0.08.
   - The rule applies √τ̂ below y⁺=30, outside A72.1's stated domain. "D handles it" is not shown.
   - A72.1 is justified by papers that call both ℓ_U and ℓ_t resilient. D70 E1 shows both cannot hold where −uv⁺>1. The actual support is the seen Bobke data (D67), and the table does not say so.

6. **These forks are still open:**
   - **U_e⁺ and the top of the "increment above δ":** Rkein's U_e is vorticity-based.
   - **Wall point:** Rkein profiles have none (first point y⁺=1.89), so it is unclear whether U⁺ is integrated from 0.
   - **Edge Y:** Y comes from the dataset column, whereas D71 §8 used sigma.edges. Coleman uses δ99.5, against A72.2's text "taken here as δ99".
   - **ZPG reference:** its edge convention is not stated.
   - **Matching:** on Re_θ or on Re_τ.
   - **Derivatives:** the np.gradient edge_order.
   - **2:1 subsampling:** which half of the points is kept, and whether the 2% applies to X_P, X_72 or X_ref.
   - **Coleman β:** how dŨ_e/dx is differentiated.
   - **Closed:** u_τ source and τ⁺≤0 handling. The fixed-u_τ effect is declared, but the 0.1 is not derived for APG.

7. **E1 and E2 are exact but carry no load.** I re-derived E1. The convective integrand is ½aa′y²+…, so the term is O(y⁺³), with coefficient (ν/u_τ²)(du_τ/dx)/3. That holds only under the BL approximation (νU_xx would add O(y²)), and only as y⁺→0. The rule uses the measured or balance τ̂, not 1+p⁺y⁺, so "from the near-wall momentum balance" overstates. E2 is an identity where −uv>0. No check script exists; I verified both by hand.

8. **Constants.**
   - κ, A, p: calibrated on channel flow (principle.py:20).
   - c: calibrated on one ZPG station with this same estimator. It now also sets y_s.
   - ½: follows from closure A72.1.
   - 0.15: published, but picked after looking (confinement chosen over family A with Bobke seen; declared). The literature has a β-dependent version (Bi 2026 eq. 17).
   - The test constants (5, 0.25, 0.5, 0.1, 2/3, β≥1, 2%) are design choices.

9. **Exposure list is incomplete.** Nothing I found computes a Principle length or a frozen-stress X on these data, but these files are not declared:
   - origin/line/vortgrad 5fe4b0f: an ν_t coefficient on Rkein Re_θ 6002.
   - cleanslate diag_t12_upstream.py and t12_thin_layer.py: Coleman upstream momentum terms.
   - r108/coleman_columns.py.
   - wildcard a21, a29, a32 and d1.
   - Separately, the declared highre log gives measured l/δ at η 0.3–0.7 on all 12 Rkein stations. That is the region where finding 1 says the rule changes l.

10. **Prior art and citations.** The form is Galbraith/Bi (N1, prior-art report d72_apg_inner_length_before.md). D72 cites neither. Johnstone 2010 is cited in D72 but is not in papers.md.

11. **No baseline, and omitted limits.**
    - No standard model is evaluated on the rows.
    - As τ_w→0⁺, F→∞ and l→κD(Y−y). This matters for Coleman stations near separation, which are counted even though the table expects A72.1 to fail there.
    - Rkein 7686 and 7826 are 5 code units apart, so one state is counted twice.

WHAT THE RESULT MAY CLAIM (after fixes): at most, a frozen-stress, fixed-u_τ, a-priori test of ledger #92 on held-out profiles. It is screen-grade relative to solver C_f.

WHAT IT MAY NOT CLAIM: a derived law (the form is published, the key closure choice rests on seen data, and 0.15 was chosen after looking); an unchanged outer length; independence of X_ref; any solver C_f improvement; attribution to A72.1 alone.

NOT CHECKED
- I computed no T72 quantity on project data, and did not compute β at the Coleman stations.
- No D72 script exists, so verify_logs was not run.
- I did not read the Coleman and Johnstone texts, so the 0.15 δ99.5 limit and Fig. 14c are not checked.
- I did not check the distance of the Coleman stations from separation or from the inflow.
