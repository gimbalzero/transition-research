# Judge reports on D51 (stored verbatim)

## Report 1 (DERIVATION, b8d19ab, 2026-12-12)

```
JUDGE REPORT  mode=DERIVATION  item=D51  commit=b8d19ab9d509fdd43600bd7e38f82625411ed670
VERDICT: SOUND WITH LIMITS
The proof holds under (M), (A), (W) and S > 0; I re-derived every step and found no logical gap. The problems are elsewhere: the coverage table credits published rules that the project's own D45 places outside class C, §1 contradicts that table, (W) is not verified for any listed member, and the status line does not say a second opinion is owed.

FINDINGS (most serious first; line numbers are reports/turbmom_derivations.md at b8d19ab)
 1. The coverage table credits published rules it does not cover (4643-4650).
    - The row "Prandtl (1942) constant exchange on y_½, Görtler, Reichardt" and the row "Prandtl mixing length on y_½" are recasts on y_½. They are not the published forms.
    - D45's own table (4057) classes the published forms as outside class C: "Prandtl (1942) ν_t = κ U_s b and Schlichting's l = β b, b the layer's full width ... a profile functional". So the published forms are outside C_mono too.
    - The y_½ recasts are constant in ξ, so they are already in C_f and covered by D48. They add nothing new.
    - The only rows that are new relative to D48 (intermittency-weighted ν_t or l, and N(ξ)M(f)) cite no published rule.
    - Görtler and Reichardt are not in reports/turbmom_ops/papers.md (I grepped it), and the references ("As D48") do not include them. This breaks the citation hard rule.
 2. §1 contradicts the table. Line 4607 says "No local rule in use has that form" (defect-only). Yet D48 §4 and this table list uniform ν_t = c U_s y_½ and l = β y_½, which are defect-only. As a result the "extends D48 to rules in use" framing is not supported by any cited position-dependent published rule.
 3. (W) is a valid hypothesis, but it is not checked for the members. It does not assume the conclusion: it concerns one jet's initial-value problem in S, not the ordering. However:
    - The table has no (W) column.
    - The sufficient condition given ("Φ locally Lipschitz in (q, s) for s > 0") does not by itself give uniqueness from the singular start at s = 0. For m > 1 (the mixing length), Φ ~ s^{1/m} is not Lipschitz at the axis.
    - For the listed separable forms a Gronwall argument with an integrable kernel probably works, but the entry does not give one.
    - Step (iii) also needs two things the entry does not state: (a) the plane solution at S̃ reaches f = ½ for small ε, so that X̃ exists on [0, ½]; (b) convergence in ξ carries over to uniform convergence of X and R in q.
    - The example is stated "uniformly in ξ on [0, 1]", but the plane jet at S̃ may need ξ slightly above 1. D51 extends T to ξ ∈ [0, ∞), whereas D45's class C defines it on [0, 1]. So "members of D45's class C" is not exact, and the entry does not say whether H2 is kept.
 4. The status line (4602) omits "second opinion pending". This is a class-impossibility statement; D48 carried that flag and CLAUDE.md requires it.
 5. Proof check (by hand; the script does not test the logic):
    - The q-form ODEs are correct. G is strictly decreasing in R, and (M) is equivalent to Φ non-decreasing in ξ, hence G non-increasing in X.
    - Step (i): F ≈ ξ and G/ξ ≈ ξ/2 give f R ≈ Sξ/2 in both jets. Then q = κ ξ^β, and R ∝ S^{m/(m+1)} q^{1/β} (verified). The strict leading-order ratio for S_r < S̃ gives D₁ > 0 and D₂ > 0 on (0, δ).
    - Step (ii): both cases are valid. The case D₂ = 0 uses θ_r > f, S_r > 0 and (M) with X_r ≥ X̃; it also covers D₁ = D₂ = 0. The case D₁ = 0, D₂ > 0 uses only monotonicity in R. At q* = ½ the left derivatives are used correctly. The quantifier order is correct: fix S_r ≤ S_p, then for each ε > 0 take δ(ε), extend to (0, ½], then take the limit.
    - Step (iv): the algebra is correct. At q = ½ both G are evaluated at (½, 1, R), so (M) is not needed there.
    - The step does not need existence or uniqueness of S, but the theorem and corollary (4660, 4695) drop D48's qualifier "whose similarity problems have solutions".
 6. (A) is consistent with the listed members: ν_t c U_s y_½ gives m = 1, N₀ = c; l = β y_½ gives T = β² p², m = 2, N₀ = β²; γ and M must be continuous at ξ = 0 and f = 1, which the entry states. The scorecard definitions match: sigma.py _shoot_f uses w = I f/2 (plane jet) and I f/ξ (round jet), and scorecard.py:944 forms S:round_jet/S:plane_jet. These are the same as §2 and the script.
 7. Check of measured ν_t (part 5):
    - The direction is conservative: excluding shapes from coverage cannot overstate the claim.
    - The method is crude: seven nearest-grid samples, np.gradient on digitised data, and no scatter estimate.
    - "At the level of the data scatter" (4720) is not supported. The plane-jet rise from 1.3 to 1.6 is 0.911 to 1.064 (17%).
    - Only ξ ≤ ~1 matters to the proof. On that range the plane-jet rises are 0.3% and 0.6%, so a smoothed plane shape might meet (M).
    - The round-jet rise (0.960 to 1.014, ξ 0.2-0.7) comes from HCG curve fits. ξ = 0.2 sits in the near-axis region that README:23-25 calls ill-conditioned.
 8. Check script:
    - Replay: `tools/verify_logs.py --jobs 2 validation/turbmom_d51_cmono.py` gave OK.
    - §9 says the part-1 ratios "tend to 1 as q → 0 for all five members". The mixing-length member does not: 0.9972 and 0.9958 at q = 1e-6 against 0.9996 at 1e-5 (interpolation).
    - The member labelled "l ~ 1 − 0.5 xi" is in fact l² ∝ 1 − 0.5ξ, since N multiplies p^m.
    - The ε = 0 margins in part 2 (1.4e-6 to 1.2e-5) are at the interpolation resolution, the same issue as D48 report 1, item 7.
    - All random members are separable or ξ-only.
    - The script illustrates the theorem; it tests neither (W) nor the logic of steps (ii)-(iv).
 9. SEEN: I re-ran the stated grep. No matching file is newer than validation/turbmom_d48_round_plane.log (40af011), and origin/main has no commits beyond b8d19ab. Nothing found contradicts the claim. SEEN is complete for the stated pattern.
 10. Limits carried over from D48 are kept: zero margin, the committed row edge only, the jet bands not excluded, and no infimum claim (4695-4698).

WHAT THE RESULT MAY CLAIM: Every member of C_mono, as defined, gives S_round > S_plane whenever both similarity solutions exist: T(ξ, f, −f′) continuous, strictly increasing and unbounded in p, non-increasing in ξ, with axis behaviour N₀ p^m, (W) holding, and S > 0. So every such member fails the committed upper edge of ratio:round_plane (0.82-1.0) for any constants.

WHAT IT MAY NOT CLAIM: That Prandtl (1942), Görtler, Reichardt or Schlichting's published rules are covered (they use b or x, not y_½). That C_mono contains C_f (C_f needs neither (A) nor (W)). That (W) holds for the listed members. Anything about every local similarity closure, about shapes that rise outward, or about measured ν_t shapes. A margin against the measured jet bands. Settled status before the second opinion.

NOT CHECKED: The primary sources for Prandtl, Görtler and Reichardt. Whether published intermittency-weighted jet rules exist. The a4/a5 sketch scripts (screen-grade, not re-run). Uniqueness under (W) for each listed member. The worktree at /tmp/claude-0/s/755704392552/scratchpad/wt_d51 has been removed.
```
