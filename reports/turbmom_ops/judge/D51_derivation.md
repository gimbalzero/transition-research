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

## Report 2 (DERIVATION re-check, revision 1 at 92d4f71, 2026-12-12)

```
JUDGE REPORT  mode=DERIVATION  item=D51  commit=92d4f71499d51389af17dcdff8e416772e21f699
VERDICT: SOUND WITH LIMITS
Report 1's findings are resolved or acceptably declared, and the proof is unchanged. Some wording is left over: the class is still called "members of D45's class C" although H2 is dropped; one step (i) sentence still claims what §9 now withdraws; and §1 attributes (M) to measured profiles that §7 says fail it.

Line numbers below refer to reports/turbmom_derivations.md at 92d4f71. I read `git diff b8d19ab 92d4f71` in full: derivations, script, log, STATE.md, lines.json and scoreboard.

RULING ON REPORT 1
 1. Coverage table credits published rules: RESOLVED. Görtler and Reichardt are gone. The table is now "Constructed members ... no published rule is claimed" (4651-4657), and §1 (4608-4611) puts Prandtl 1942 and Schlichting's l = β b outside class C. Prandtl1942 and Schlichting1949 are both in papers.md (lines 238 and 427). Residue: D51's References ("As D48", 4774) do not list them, and the papers.md "used in" columns do not name D51. This is minor.
 2. §1 contradiction: RESOLVED. The sentence "No local rule in use has that form" is removed.
 3. (W) unverified: RESOLVED AS DECLARED. Changes made:
    - (W) is now labelled a hypothesis "not verified member by member" (4639).
    - It adds that the solution reaches f = ½ (including the plane jet at S̃) and that the dependence on S is uniform in q (4640-4642).
    - The table carries a note on (W) (4658).
    - The domain is stated as ξ ∈ [0, 1], with H2 "not kept" (4644-4646).
    Residue, see new findings 1 and 3.
 4. Second-opinion flag: RESOLVED (4602).
 5. Theorem qualifier: RESOLVED (4666). Because (W) now includes existence, the unqualified corollary (4703) is consistent.
 6. and 7. Data wording: RESOLVED. "Data scatter" is replaced by the actual rises (0.3%, 0.6%, 17%) and a round-jet caveat (4727-4731). I checked 1.014/0.960 = 1.056, which matches the stated 5.6%.
 8. Script labels and the axis-limit claim: RESOLVED in §9 and the log ("l^2 ~ 1 - 0.5 xi"; four members, with the mixing-length value at q = 1e-6 attributed to interpolation). The attribution is plausible: on the 20001-point path grid, q = 1e-6 at m = 2 falls only a few cells from the axis. The script does not test it; it only prints the caveat.

NEW FINDINGS (most serious first)
 1. The class is misnamed. The status line (4602) defines C_mono as "members of D45's class C". D45 defines class C on ξ ∈ [0, 1] with H2 required (4024, 4034). D51 drops H2 (4645), so C_mono is not a subset of class C. D48 says exactly this about C_f ("with H2 dropped ... not a subset of C", 4449); D51 does not. The script docstring and the STATE.md D51 row repeat the misnaming.
 2. A stale claim in step (i). Line 4677 still reads "the ratios to the leading-order forms tend to 1 as q → 0 for five members". This contradicts the revised §9 (four members), and the log shows the mixing-length member at 0.9958-0.9972 for q = 1e-6.
 3. An unproved sufficient condition. Line 4642 says uniqueness at the axis for m > 1 "rests on (A)". (A) is a statement about values only (N₀pᵐ(1+o(1))). It controls neither the derivative of Φ near s = 0 nor any Lipschitz bound there, so the sentence is asserted, not shown. The proof does not depend on it, because (W) is a hypothesis, but it is stated as sufficient.
 4. A §1 overclaim. Line 4608 calls non-increase "the shape measured ν_t profiles have away from the axis". §7 (4727-4730) says neither measured profile meets (M), and that the round jet rises 5.6% over ξ 0.2-0.7, which is inside the range the theorem uses.
 5. Outside this derivation, on the branch's generated scoreboard: wildcard shows "Negatives in a row 0" after a third negative-type class statement. The line "wildcard: 2 of 3 attempts used" was removed, and no 3-of-3 turnover line replaced it. This is a tool or lines.json matter, recorded for the coordinator.

Replay: in a fresh detached worktree at 92d4f71 under the scratchpad, I ran `.venv/bin/python tools/verify_logs.py --jobs 2 validation/turbmom_d51_cmono.py`. Result: OK in 35 s (the docstring says about 10 minutes). The worktree was then removed and pruned.

WHAT THE RESULT MAY CLAIM: Take any T that is:
 - continuous, and strictly increasing and unbounded in p;
 - non-increasing in ξ;
 - of axis form N₀pᵐ;
 - well posed in the sense of (W), with S > 0.
For every such T, S_round > S_plane for any constants. Every such member therefore fails the committed upper edge of ratio:round_plane (0.82-1.0), with zero margin.

WHAT IT MAY NOT CLAIM:
 - That C_mono is a subclass of D45's class C.
 - That (W) holds for any listed member, or that (A) alone gives uniqueness at the axis.
 - Coverage of any published rule (Prandtl, Schlichting, Görtler, Reichardt).
 - That measured ν_t profiles have the (M) shape.
 - Anything about shapes that rise outward.
 - A margin against the individual jet bands.
 - Settled status before the second opinion.

NOT CHECKED:
 - The primary sources for Prandtl 1942 and Schlichting 1949.
 - Uniqueness under (A) at m > 1 in general.
 - Whether the q = 1e-6 deviation is purely interpolation (no finer-grid run; that would need editing or a new script).
 - The STATE.md close-out claims beyond D51's row (screen-grade and outside this item).
 - The proof steps were not changed between b8d19ab and 92d4f71 (confirmed from the diff), so I did not re-derive them a second time; report 1's check stands.
```
