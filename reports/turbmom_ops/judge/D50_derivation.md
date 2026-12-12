# D50 derivation (judge, DERIVATION mode)

Reports stored verbatim.

## Report 1 (commit ef1d0e2, branch line/nonlocal, 2026-12-12)

JUDGE REPORT  mode=DERIVATION  item=D50  commit=ef1d0e236feb6ee2bff138bcb53a95bcf7f6c0a5
VERDICT: UNSOUND
The axis identity E1 is correct, but P1 and P2 are not blind. Files committed before the freeze already settle them, and SEEN does not declare those files. Committed numbers put P1, and P2's frozen W-ratio band, outside their bands. "Nothing is calibrated" is also false.

FINDINGS (most serious first)
1. P1 is not blind and committed data already contradict it. `data/round_jet_hcg1994/README.md` (commit ff0486b, 2026-12-10) states "nu_t/(sqrt(k) r_1/2) rises only from 0.10 (axis)". That is Λ₀ for this jet. D50 A2 even cites "HCG" flat ν_t as its justification, yet SEEN (§6, §7) lists only "the first rows". Those first rows (U at η 0.005-0.02, k₀, and the nut column) are enough to get κ. I applied the script's own fit to profiles_lda.csv: κ = 1.73/1.72/1.68 for fit ranges 0.3/0.5/0.7, which gives Λ₀ = S/(2√k₀κ) = 0.092-0.095. Both values are below 0.16-0.22, even after the ±8% spread is allowed (lower edge 0.147).
2. P2 is not blind. `validation/turbmom_r74_kwidth.log` lines 6-7 already hold the k-L similarity solutions for the plane wake and plane jet at n 2001: S 0.0850/0.1751, √k axis 0.359/0.339, W/y½ 1.196/1.215. From these, F_kL = 2.18 and W_S/W_T = 1.016, which is outside the frozen 0.85-0.95. The implied κ ratio is 1.07. SEEN does not list this log.
3. "Nothing is calibrated" (§4) is false. The P1 band centre Λ₀ ≈ 0.187 is a median fitted at this commit, and it rests on one spatial curvature: Stanley reuses GW76's κ (log: "kappa of GW76 used"). The temporal κ for vRH, also reused for Er, is 2(ln2 − c) with c = 0.146 from R79's fit, not an axis measurement. So of five Λ₀ values only three curvatures are independent, and the ±15% "spread between sources" is understated.
4. A3 and the data reduction do not support the "Reading". GW76 (SHL31) has 5 points at ξ ≤ 0.5, given to 3 decimals, and 1−f = 0.005 at ξ = 0.1. κ_GW moves 0.43-1.07 (log), and κ_S/κ_T at range 0.3 is 0.33, which the quoted 0.68-0.85 leaves out. The two temporal curvatures (1.10 vs 1.51, 38% apart) are averaged. Taken one source at a time, the implied Λ ratio runs about 0.95-1.31, not 0.97-1.21. Because Λ₀ is never measured separately but always inferred through E1, "one Λ₀ ≈ 0.19" is the same statement as "κ_S/κ_T ≈ F/2", so it carries no independent evidence.
5. The class statement contradicts E3. If Λ₀ is a functional of f alone, k-L is not in the class. If it includes the stress shape, then the Λ₀ ratio is 0.90 at Δf = 0 (E3), so "F = 2κ_S/κ_T(1+O(Δf))" is false. The P2 falsifier ("class statement falsified if κ_S/κ_T < 0.9") does not test the class statement, which follows from an identity. It tests only the side claim about one-scale closures.
6. "Exactly, for any closure and any data" overstates. E1 inherits D46's thin-layer equations: normal-stress terms are neglected, and HCG recovers 0.97 of the momentum. It also needs A1. For data, Λ₀ is defined through E1, so the identity holds by definition. Units are inconsistent: k₀ is said to be divided by U_s², yet Λ₀ = ν_t(0)/(√k₀ y½) and S = √k₀Λ₀κ/U_s.
7. The round-jet axis form is said to be "derived in §5". It is not derived there and the script does not check it. I re-derived it (τ/U_s² = S G f/ξ, G ≈ ξ²/2), giving S = 2√k₀Λ₀κ/U_s, which is correct.
8. P1 does not quantify its numerical (curvature-fit) error, and its falsifier ignores it. P2's F band is inconsistent with its own component bands: 2·1.20·0.95 = 2.28 > 2.2. P3 does not discriminate: k-ω already gives 1.74 (S10), and k-ε is not implemented.
9. Intro: "equivalently, the small-deficit wake". S12 (STATE.md) found the MRE wakes 12-14% off the temporal jets, and D50 leaves the wakes out of D1. This should be stated.

Verified: E1 and E2 (sympy); I re-derived D46 E2/E4 by hand. `tools/verify_logs.py --jobs 2 validation/turbmom_d50_axis_factor.py`, run on a git-archive copy, gives OK.

WHAT THE ENTRY MAY CLAIM: under thin-layer self-similarity with ν_t(0) finite and f″(0) ≠ 0, F = 2(κ_S/κ_T)(Λ₀,S/Λ₀,T). Uniform ν_t gives 2.24 (D45's ratio). The measured F is 1.65-1.71 under its stated definitions.
WHAT IT MAY NOT CLAIM: that data show one axis mixing length per √k (0.19) or a flatter spatial axis; that P1 or P2 are blind; that any constant is uncalibrated; that the class statement covers k-L.

NOT CHECKED: D45 and D46 beyond the identities used; R79's fit of c; the source of the HCG curve fits (make_profiles.py); MRE files; the S10 k-ω numbers.
