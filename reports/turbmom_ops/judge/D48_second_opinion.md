JUDGE REPORT  mode=DERIVATION  item=D48  commit=7d779c87a1f3be6cdfd08b8cb2eb1dd142b0f2fc
VERDICT: UNSOUND (section 10 universal conclusion only). SOUND WITH LIMITS for the jet theorem.
The jet comparison holds, but identical wake equations establish identical solution sets without establishing a single rate.

FINDINGS (reports/turbmom_derivations.md)
1. Lines 4557–4585, added at 0ad1172. Integrating the leading thin-wake balance gives g=Sηf since the differentiated profile term is (j+1)f+ηf′. The asserted equality of selected S for *every* metric-independent profile functional needs uniqueness of S or identical branch selection. Counterexample to that inference within the stated broad functional scope: take g[f](η)=f(2)ηf(η). Both f=2^(−η²) and f=2^(−(η²+η⁴)/2) are smooth, positive, strictly decreasing off axis, normalized at 0 and 1, and rapidly decaying. Each solves both equations, with S=1/16 and 1/1024 respectively. No metric enters. The boundary conditions alone cannot exclude different selections. This degeneracy gives no predictive benefit.
2. For C_f itself (4444–4450, 4588–4593), X′=1/Φ(f,SXf) in wakes. A larger S forces a smaller derivative whenever its X is at least the other positive X. Starting together at zero precludes a positive difference, and ending together at one contradicts the strict derivative inequality. Thus S is unique here. Scaling round stress by k multiplies S by k. The jet upper edge and R62.md:61 lower edge 2.6 are incompatible within this scope.
3. Lines 4427–4503. Disc averaging gives θ>f. At equal defect, assuming S_r≤S_p forces (R_r−R_p)′<0 wherever R_r≥R_p. Continuity at zero excludes any positive interval, and interior or final equality contradicts the left derivative. Thus X_r′>X_p′ throughout, impossible at equal half-width. No axis Lipschitz condition, outer tail or fitted constants enter. E4 assumes uniform viscosity. The half factors follow from geometry and normalization.
4. Seen targets (4510–4522, 4580–4585, data commit 4b61102). The scorecard edge (scorecard.py:115) has zero guaranteed margin. No blind numerical prediction or uncertainty interval.
5. Pinned verify_logs.py --jobs 2 replay of validation/turbmom_d48_round_plane.py stopped manually at 610 CPU seconds and 2.56 GB resident (exit −15). No independent log match. Lines 58–72 integrate the plane N=f³ path to 1.6. Yet f′=−SF/(2f²), F′=f imply f⁴=1−SF². With h(z)=z²/√(1−z⁴), the zero occurs at 1+∫₀^½ h / ∫½¹ h ≤ 1+4/(7√15) < 1.15. Thus the requested interval crosses a singularity beyond the theorem domain. The stall location is unconfirmed.

WHAT THE RESULT MAY CLAIM: Strict jet ordering for stated positive similarity solutions and the scoped C_f incompatibility.
WHAT IT MAY NOT CLAIM: Unique wake rates for arbitrary profile functionals, or rejection of both individual jet rates.
NOT CHECKED: Literature priority and all historical classifications, unnecessary for the comparison.

Differences from the first judge
I agree on the jet theorem. Report 2 line 58 accepts equal wake rates for every metric-free functional. Finding 1 rejects that inference for unselected solutions. The later C_f restriction in lines 4588–4593 protects the geometry-factor conclusion.
