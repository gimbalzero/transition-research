# Judge DERIVATION on D70 (at 1966b2c), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D70  commit=1966b2c (D70 files unchanged at HEAD a4e1b6f)
VERDICT: UNSOUND
One-sentence reason: E1, E2 and E3 hold as algebra, and both exclusions are labelled. But the one frozen prediction, T1, is not blind: data committed earlier already show most of its outcome, and that is not declared. Its verdict rule contradicts §3. Its 8% band has no stated basis. Several statements in the "exact" section depend on data or closures.

FINDINGS (most serious first)
1. T1 is not blind. The exposure is undeclared. The D67 collapse log (validation/turbmom_d67_collapse.log, lines 4-10) already gives ℓ_t/(κyD) on Bobke at x 1500-2300, for y⁺ ≥ 30 and y/Y ≤ 0.15 (η ≤ 0.17). That is essentially the T1 band. The APG values are 1.25-1.52; the ZPG values (τ ≤ 1) are 0.83-1.10. In the D70 a-priori log, the "inner" ratios (1.07-1.37) are mean √max(τ̂,1) over y⁺ ≥ 30, η < 0.1. With E1 these fix ℓ_U/ℓ_t, so T1b at x ≥ 1500 is largely SEEN, and T1a can be inferred from it. The T1 basis (derivations.md:8140) declares only R15.
2. The x = 600 rows are probably empty. The a-priori log has no points with y⁺ ≥ 30, η < 0.1 at every x = 600 row (log lines 2, 7, 12, 17, 22: "nan"). If the 0.15 δ₉₉ band also has fewer than 3 points there, T1 cannot test the early ramp. That is the regime the Coleman Fig. 14c conflict (8077-8078) is meant to resolve. The entry does not anticipate this.
3. The T1 verdict rule contradicts §3. Line 8144 says that if T1a and T1b hold, s = 1/2 is the right local form and "the early-ramp deficit then needs Z on top of it". By §3 (8068-8069), s = 1/2 already meets x = 600 to within −2 to +4 points and overshoots x ≥ 1500. Z would then have to remove length downstream, not add it at the ramp.
4. The prediction band is not justified. The ±8% (8136-8137) has no derivation. The LES statistical spread, the Bobke-LES against Schlatter-Örlü-DNS difference and the derivative error are not stated or separated. The comparison has forks the entry leaves open:
   - ZPG matched at "nearest Re_θ" rather than by y⁺ range. At equal Re_θ, the APG δ⁺ differs, so the medians cover different y⁺ ranges. D67 shows F rising from 0.83 to 1.10 across y/Y 0-0.1.
   - The ZPG file supplies dU⁺/dy⁺ directly, while Bobke needs np.gradient.
   - 0.15 δ₉₉ against Coleman's 0.15 δ₉₉₅ (prior-art report).
5. "Exact" statements that depend on data:
   - E1, 8020: "−uv⁺ rises above 1 within the inner layer". The no-slip expansion is exact only to O(y⁺). In the log layer, the convective terms and the viscous share decide.
   - E2, 8026: "τ̂ ≥ 1 for every APG profile near the wall" is an observation, not an exact result.
   - B-i, 8087-8090: "exact monotonicity" holds for D(τ̂). The sign of ∂τ̂/∂x along the ramp, and the C_f response of the solve, are data or closure.
6. B-ii (8091-8093) overreaches. E2 makes only l β-blind. For ν_t and σ the target is l²|S| (src/turbmom/sigma.py:5-8), and S does vary with the pressure gradient, so "nothing to lag" does not follow for them. For those forms the exclusion rests only on the L_r arithmetic, which I checked (253/0.357 ≈ 709; 253/0.288 ≈ 879), and on R48. Two limits:
   - R48 scanned λ only for H-σ (R48.md:57); H-ν was run at λ = 9.61 only.
   - D69 covers b1n and m18n only (turbmom_d69_x600.log), but B-ii uses m16n.
   No script checks B-ii.
7. Omitted rival, and a framing problem.
   - D69 (around 7987) names one open rival: the LES state at x < 700 is out of equilibrium from the trip or inflow. Z1-Z3 omit it.
   - S-A shares the x = 600 deficit (16-21%, D69 log), yet the entry frames Z as what "the Principle lacks".
   - Z1 (Re_θ) is a local quantity, not history, but it sits under the heading "(ii) history".
8. #87 and §7 overreach. "Absent from the local stress profile" and "the shortfall is one state variable" (8173) go beyond what §3 shows. §3 rules out one stress-factor family, at screen grade.
9. Minor:
   - The overshoot at x ≥ 1500 is 6.7-41.1 points, not "7 to 39": m18n x1500 gives 38.7 − (−2.4) = 41.1. The ledger #88 repeats the error.
   - The a-priori numbers have no resolution check.
   - s = 1/2 keeps ℓ_U fixed only where y ≪ Y, because the factor sits inside H.

What I verified:
- E2, the algebra of the rule against sigma.length.
- E3.
- The ΔC_f estimate's form (ν_t = l²|S| and C_f = 2/U_e⁺²).
- The needed-s ranges: 0.42-0.58 at x = 600 against at most 0.235 for x ≥ 1500, a gap of 0.19.
- The x = 600 fit: −2.1 to +3.8 points.
- The F8 values for b1n and m18n against the R115 log.
- `verify_logs` on turbmom_d70_apriori.py: OK.

WHAT THE RESULT MAY CLAIM: E2 and E3 as algebra on the rule. Family A, as written, is disfavoured at screen grade: the needed s does not overlap between x = 600 and x ≥ 1500, and the s = 1/2 value was seen first. Family B is disfavoured for a lag of l only, toward the Principle.

WHAT IT MAY NOT CLAIM:
- That T1 is a blind prediction.
- That Z is history.
- That exactly one state variable is missing.
- That it is missing from every local description.
- That the x = 600 deficit is specific to the Principle.
- That the ν_t and σ lags are excluded by E2.

NOT CHECKED:
- Coleman 2018 and the other primary sources (not read).
- Whether the 0.15 δ₉₉ band holds 3 or more points at x = 600. This needs an ad-hoc computation, which my role does not allow.
- R14's turnover-to-δ conversion.
- The F8 values for b2n, m13n and m16n.
- The rkein2023 data.
