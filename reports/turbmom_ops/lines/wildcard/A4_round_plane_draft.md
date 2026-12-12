## D48 (2026-12-12). Does every local similarity closure spread the round jet faster than the plane jet? Status: DRAFT for judge DERIVATION (line `wildcard`, audition 4; number reserved by the coordinator 2026-12-12); candidate class statement, not judged. For the defect-only subclass C_f of D45's class C (scaled stress a function of the defect and its gradient only), S_round/S_plane > 1 for any constants (proof); for the full class C, numerically no member found at or below 1. Every member of C_f fails the round/plane row (0.82-1.0). Nothing frozen; no law proposed.

### 1. Question and literature

The round-jet/plane-jet anomaly: "The discrepancy between calculated and measured values is found with both
mean-flow and Reynolds-stress closures" (Pope 1978, p. 279, as quoted in the prior-art report
`reports/turbmom_ops/prior_art_reports/round_plane_class_statement.md`). Measured: plane jet 0.100-0.110, round jet
0.086-0.102 (benchmark), ratio row 0.82-1.0. Known so far (prior-art report, sources opened by the agent):
- local mixing-length closures are calibrated per flow: Launder, Morse, Rodi & Spalding (1973, NASA SP-321, Table 1,
  p. 408) give l_m = λ y_G with λ = 0.11 (axisymmetric) and 0.125 (plane), y_G the 10-90% width;
- every published fix leaves the local class: centreline dU/dx corrections (Launder et al.; McGuirk & Rodi; Morse;
  "action at a distance", Pope 1978), retuning C_ε1, and Pope's vortex-stretching term in the ε equation, which is
  identically zero in plane flows;
- uniform ν_t at equal R_T: round/plane = 3.314/3.107 = 1.067 (Pope 2000, eq. 5.104, seen as a snippet); this entry's
  closed form (E4 below) reproduces it;
- no published proof of an ordering for a class of local closures was found (moderate confidence; Wilcox, Rodi 1975
  and Pope 2000 §5.4 not opened).
Launder et al.'s λ y_G is a width other than y_½, hence a profile functional and outside the class treated here
(§4); its calibration points the same way as the theorem.

The proof uses an elementary scalar comparison (§5 iv). A first version used Kamke's comparison theorem for
cooperative systems (Kamke 1932) in the variables (X, −Q); its ordering fails near the axis when S_r < S_p, and the
scalar form in R = S Q replaced it. Kamke is cited for the record only.

### 2. Governing equations

As D45 §2: thin layer, high Reynolds number, self-similar far field; plane jet U_s² y_½ constant, round jet
U_s r_½ constant; S = dy_½/dx. Integrated once (D45 E1): plane g = S F f/2, F = ∫₀^ξ f; round g = S G f/ξ,
G = ∫₀^ξ f ξ′ dξ′; f(0) = 1, f(1) = ½; g = |τ|/U_s².

### 3. Exact consequences (no closure)

E1. Write R_p = S_p F/2 and R_r = S_r G/ξ. Then the integrated momentum equations read g = f R in both jets.
E2. dR_p/dξ = S_p f/2; dR_r/dξ = S_r (f − G/ξ²) = S_r (f − θ_r/2), with θ_r = 2G/ξ² the disc mean of f
(D45 E2).
E3. For f strictly decreasing, θ_r(ξ) > f(ξ) on (0, 1], so f − θ_r/2 < f/2 there.
E4. Uniform ν_t (sympy, check script part 1): S_p = 4 artanh²(1/√2) N = 3.1073 N, S_r = 8(√2 − 1) N = 3.3137 N,
ratio 1.0664.
E5. Definitions match the scored rows: `src/turbmom/scorecard.py:944` forms the ratio row from the self-similar S of
`sigma.similarity`, S = dy_½/dx for both jets, with f(1) = ½. The proof uses the same S and the same y_½.

### 4. The class (in place of closure assumptions: the result is about every member)

**C_f** (a subclass of D45's class C; same notation and hypotheses H1-H2): the scaled stress magnitude is
g = T(f, −f′), with T continuous on [½, 1] × [0, ∞), T(q, 0) = 0, T strictly increasing in its second argument and
unbounded. **No explicit dependence on ξ.** The inverse Φ(q, s), defined by T(q, Φ) = s, is then continuous and
strictly increasing in s with Φ(q, 0) = 0. No Lipschitz condition is needed for this result.

Members: uniform ν_t = c U_s y_½; ν_t = U_s y_½ N(f) for any continuous N > 0 on [½, 1]; mixing length l = β y_½
and l = y_½ L(f) with L > 0; T = N(f) pᵐ, m > 0. Membership check: write the stress in |U − U_ext|/U_s and the
gradient in units of U_s/y_½; it is a member if y/y_½ does not appear.

Not covered: everything outside D45's class C (D45 §4: functionals of the profile such as √τ_R, W or an edge
width; transported fields; non-local kernels; rules that sense dU/dx, V or entrainment); and members of C with
explicit position dependence N(ξ, f) or L(ξ, f) (screen-grade numerical evidence only, §8, not part of the claim).

Calibrated constants: none. The statement holds for any constants inside T.

### 5. Derived result

**Theorem.** For every member of C_f whose plane-jet and round-jet similarity problems have solutions,
S_round > S_plane.

Proof.
(i) Each solution is C¹ and strictly decreasing on (0, 1]: g = f R > 0 for ξ > 0 and T(f, ·) is strictly
increasing with T(f, 0) = 0, so −f′ = Φ(f, f R) > 0 (D45 §5). Hence on q = 1 − f ∈ [0, ½] each profile has an
inverse X(q) (the position at which f = 1 − q), continuous on [0, ½], X(0) = 0, X(½) = 1, differentiable on (0, ½]
with X′(q) = 1/Φ(f, f R) > 0. R(q) is continuous on [0, ½] with R(0) = 0 and differentiable on (0, ½].
(ii) By E2 and the chain rule, on (0, ½]:

    plane:  R_p′(q) = S_p f / (2 Φ(f, f R_p)) =: h(q, R_p),
    round:  R_r′(q) = S_r (f − θ_r/2) / Φ(f, f R_r).

h is strictly decreasing in its second argument (Φ strictly increasing). **The plane jet's R obeys a scalar
equation in which X does not appear**; this is where "no explicit ξ" is used.
(iii) Suppose S_r ≤ S_p. By E3, S_r (f − θ_r/2) < S_p f/2 on (0, ½], so R_r′(q) < h(q, R_r(q)): R_r is a strict
subsolution of the plane equation.
(iv) Scalar comparison from the singular start. Let D = R_r − R_p: continuous on [0, ½], D(0) = 0,
differentiable on (0, ½]. At any q ∈ (0, ½] with D(q) ≥ 0, (iii) and the monotonicity of h give
R_r′ < h(q, R_r) ≤ h(q, R_p) = R_p′, i.e. D′(q) < 0. Suppose D(q₁) ≥ 0 for some q₁ ∈ (0, ½], and let
A = {q ∈ (0, q₁] : D(q) ≥ 0}. A is closed in (0, q₁] and contains q₁. Every q ∈ A has D′(q) < 0, so D > D(q) ≥ 0
on a left neighbourhood of q: A is open to the left. Hence A = (0, q₁] (if c = sup{q < q₁ : q ∉ A} existed, then
c ∈ A by closedness, and a left neighbourhood of c would lie in A, contradicting the supremum). So D′ < 0 on
(0, q₁], D is strictly decreasing there, and D(q₁) < lim_{q→0⁺} D(q) = D(0) = 0, contradicting D(q₁) ≥ 0. Hence
R_r < R_p on (0, ½]. Only continuity at q = 0 is used; the right-hand sides may be unbounded there (both are,
since Φ(1, 0) = 0).
(v) Since 1/Φ(f, f R) is strictly decreasing in R, X_r′(q) > X_p′(q) on (0, ½]. Both X′ are positive and their
integrals are finite (X(½) = 1), so X_r(½) − X_p(½) = ∫₀^½ (X_r′ − X_p′) dq > 0. But X_r(½) = X_p(½) = 1.
Contradiction. Hence S_r > S_p. ∎

Edge: the proof uses q ∈ [0, ½] only (f from 1 to ½, ξ from 0 to 1); the behaviour as f → 0 (q → 1) and beyond
ξ = 1 does not enter.

The infimum of S_r/S_p over C_f is 1, approached by top-hat-like members (check script part 5: 1.0017 at the last step).

**Corollary (rows).** Every member of C_f gives round/plane > 1, outside the row 0.82-1.0, for any constants. The
two individual jet rows are not excluded (round 0.101 with plane 0.1005 lies inside both bands); the result is about
the ratio row.

### 6. Prediction (what would prove it wrong)

A converged member of C_f with S_round ≤ S_plane. For the full class C: a member at or below 1 would show that the
restriction to C_f is essential (it would not contradict the theorem).

### 7. SEEN

Searched on 2026-12-12 (lessons.md, 4b31a3a): `grep -i "round/plane|round_plane|S:round_jet"` over validation/*.log,
reports/turbmom_results/*.md, data/*/README* and reports/turbmom_derivations.md. Every committed round/plane value
found, and why it does not bear on the theorem:

| Source | Closure | round/plane | In C_f? |
|---|---|---|---|
| D45 check log (`validation/turbmom_d45_class_bound.log`), Result 56 closed forms | uniform ν_t = c U_s y_½; l = β y_½; ν_t ∝ f | 1.066, 1.061, 1.055 | yes; consistent (> 1) |
| Results 56, 58, 59 (`turbmom_unify_region.log`, `turbmom_shape_apriori.log`, `turbmom_region_apriori.log`) | ν_t = Λ W √τ_R F(q̂): W and τ_R are functionals of the profile | 0.29-0.90 (0.44 uniform F; 0.70 measured shapes; 0.90 sfrac^0.75) | no (functional prefactor; these also give wake/jet up to 1.07, which D45 excludes for class C, consistent with their being outside it) |
| the principle and Results 52-54, 57, 60-63 (`turbmom_unify_*.log`, `turbmom_finite_eddy.log`, `turbmom_freeshear_*.log`, `turbmom_entrain_apriori.log`, `turbmom_heldout_r61.log`) | stress fraction τ/τ_R, distance to the region front, axis factor (r/R)^q, entrainment front, carried history | 0.41-0.97 (R61 0.81-0.82) | no (functionals of the profile and explicit position) |
| Results 36, 41, 53, 54, 62, 65, 74, 90, 96, 97 and the scorecards (`turbmom_scorecard_k.log`, `turbmom_r62_wakes.log`, `turbmom_r65_cmu_state.log`, `turbmom_r74_kwidth.log`, `turbmom_r90_*.log`, `turbmom_r96_freeshear.log`, `turbmom_r97_freeshear.log`) | transported fields: k-ω 2006, SA, k-L, H-σ, the K series | k-ω 0.85; others as logged | no (transported fields) |

Also seen: D45 (statement, check part 4: the top-hat family's round/plane → 1.0016), the prior-art report
`round_plane_class_statement.md`, and the wildcard sketches a4_* (screen-grade). No committed member of C_f gives
round/plane ≤ 1.

### 8. Unresolved

- **Explicit position dependence (full class C).** With N(ξ, f) the plane jet's R equation depends on X and the
  scalar comparison is not available. Screen-grade evidence only, not part of the claim (wildcard sketches a4_*):
  minimisers over N(ξ) reach 1.0059-1.0166, over N(f) 1.0028-1.0053, all on top-hat-like shapes; a member designed
  to exploit the non-monotone feedback reaches 1.0027. Whether some N(ξ, f) gives ≤ 1 is open.
- **Margin.** The bound is the row's upper edge (1.0); the theorem excludes the ratio row, not the two jet rows.
- **Which way out.** A local rule passing the ratio row must leave C_f: explicit position dependence (open above),
  a profile functional (Launder et al.'s y_G, Result 61's front: R61 reaches 0.81-0.82), a transported field
  (k-ω 2006: 0.85), or a non-local operator.

### 9. Check script

`validation/turbmom_d48_round_plane.py` (+ `.log`): (1) uniform-ν_t closed forms (sympy) and the ratio 1.0664;
(2) E3 on test profiles; (3) for defect-only members at the plane jet's S: R_round < R_plane and X_round > X_plane
along q, and X_round(½) > 1; (4) S_round/S_plane > 1 for seeded random members of C_f at two tolerances; (5) the
top-hat approach to 1. The full-class searches are screen-grade sketches (`reports/turbmom_ops/lines/wildcard/
sketches/a4_*`), not part of the check.
Results (log): uniform ν_t 3.107278 / 3.313708, ratio 1.06643 (= Pope's 3.314/3.107); E3 positive on four test
profiles; at the plane jet's S, R_round < R_plane and X_round > X_plane along q for seven named members
(uniform, ν_t ∝ f³, ∝ exp(8(f − 1)), constant mixing length, steps up and down at f = 0.8, gradient power 3),
X_round(½) = 1.010-1.033; 60 random members 1.0117-1.1263, none ≤ 1, tolerance change ≤ 2.2·10⁻⁵; the top-hat
family 1.0255, 1.0097, 1.0044, 1.0017.

### References

Pope, S. B. (1978), AIAA J. 16(3), 279-281 (Pope1978). Pope, S. B. (2000), Turbulent Flows, CUP, §5.4 (Pope2000).
Launder, B. E., Morse, A., Rodi, W. & Spalding, D. B. (1973), NASA SP-321, 361-422 (Launder1973). Kamke, E. (1932),
Acta Math. 58, 57-85 (Kamke1932; wanted, not used in the final proof). D45 (class C), D46 (temporal reduction).
