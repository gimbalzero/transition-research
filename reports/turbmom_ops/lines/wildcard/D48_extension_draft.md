# Draft (line `wildcard`): extension of D48 to shapes that do not increase outward

Not judged; held until the D48 re-check returns. Placement (addendum to D48 or its own entry) is the coordinator's call.

## The class C_mono

Members of D45's class C (with H1; H2 replaced as below) whose stress is g = T(ξ, f, −f′) with
- (M) monotone outward: the inverse Φ(ξ, q, s) is non-decreasing in ξ for fixed (q, s). For an eddy viscosity
  ν_t = U_s y_½ N(ξ, f) this is "N(ξ, f) non-increasing in ξ at fixed defect"; for a mixing length, L(ξ, f)
  non-increasing in ξ. (Measured jets and boundary layers have ν_t falling toward the turbulent front, Result 58.)
- (A) regular axis: T(ξ, q, p) = N₀ pᵐ (1 + o(1)) as (ξ, q, p) → (0, 1, 0), with N₀ > 0, m > 0.
- (W) well posed: for each S > 0 the plane- and round-jet profiles are unique and depend continuously on S (for
  example Φ locally Lipschitz in (q, s) for s > 0).

C_f (D48 §4) satisfies (M) trivially; C_mono adds explicit position dependence at the price of (A) and (W).

## Theorem

For every member of C_mono, S_round > S_plane.

## Proof

Notation of D48 §5: q = 1 − f ∈ [0, ½]; X(q) the position; R = S F/2 (plane) or S G/ξ (round); the stress argument is
f R; G(q, X, R) := 1/Φ(X, f, f R) > 0, strictly decreasing in R and, by (M), non-increasing in X. Then

    X′ = G(q, X, R);   plane R′ = S (f/2) G(q, X, R);   round R′ = S (f − θ_r/2) G(q, X, R),  θ_r > f (D48 E3).

Suppose S_r ≤ S_p. Fix ε > 0 and let (X̃, R̃) be the plane jet at S̃ = S_p (1 + ε) > S_r.

(i) Axis. By (A), near ξ = 0 both jets have R = S ξ/2 (1 + o(1)) (F = ξ(1 + o(1)), G/ξ = ξ/2 (1 + o(1))) and
−f′ = (S ξ/(2N₀))^{1/m} (1 + o(1)), so q = κ(S) ξ^β (1 + o(1)) with β = 1 + 1/m and κ(S) = (S/(2N₀))^{1/m}/β. Hence
X(q) = (q/κ)^{1/β} (1 + o(1)) and R(q) = (S/2)(q/κ)^{1/β} (1 + o(1)) ∝ S^{m/(m+1)} q^{1/β}. Since S_r < S̃ strictly:
X_r > X̃ and R_r < R̃ on some (0, δ).

(ii) First violation. Let D₁ = X_r − X̃, D₂ = R̃ − R_r, and q* the supremum of δ ≤ ½ with D₁, D₂ > 0 on (0, δ).
If q* < ½ or one of them vanishes at q* = ½: at q* both are ≥ 0 and one is 0.
 - D₂(q*) = 0: R_r′ = S_r (f − θ_r/2) G(q, X_r, R) < S̃ (f/2) G(q, X_r, R) ≤ S̃ (f/2) G(q, X̃, R) = R̃′ (first step:
   S_r < S̃ and θ_r > f; second: (M) with X_r ≥ X̃). So D₂′(q*) > 0, impossible for a positive function reaching 0.
 - D₁(q*) = 0 and D₂(q*) > 0: X_r′ = G(q, X, R_r) > G(q, X, R̃) = X̃′, so D₁′(q*) > 0, impossible likewise.
Hence X_r > X̃ and R_r < R̃ on (0, ½].

(iii) Limit. By (W), as ε → 0 the plane solution at S̃ tends to the one at S_p, so X_r ≥ X_p and R_r ≤ R_p on [0, ½].

(iv) Endpoint. Both profiles reach f = ½ at ξ = 1, so X_r(½) = X_p(½) = 1 and D₁(½) = 0 with D₁ ≥ 0 before it:
D₁′(½) ≤ 0, i.e. G(½, 1, R_r) ≤ G(½, 1, R_p), so R_r(½) ≥ R_p(½); with (iii), R_r(½) = R_p(½). Then D₂ = R_p − R_r ≥ 0
vanishes at ½, so D₂′(½) ≤ 0: S_p (f/2) ≤ S_r (f − θ_r/2) at q = ½, i.e. (S_p − S_r) f/2 + S_r (θ_r − f)/2 ≤ 0, which
contradicts S_r ≤ S_p and θ_r(1) > f(1) = ½. Hence S_r > S_p. ∎

## Status of the evidence (screen-grade)

80 random members with N(ξ, f) non-increasing in ξ (sharp steps, power fall-off, two plateaus, arbitrary
f-dependence; m = 1, 2): S_round/S_plane 1.014-1.124, none ≤ 1 (`sketches/a4_monotone.log`). Members violating (M)
are not covered; the minimisers' extreme shapes (huge-tiny-huge in ξ) violate it and still stay above 1 (1.0018 at
best), so (M) may be stronger than needed.

## To do before it goes to the judge

- Check-script part: the ordering X_r ≥ X_p, R_r ≤ R_p along q for named members of C_mono with ξ-dependence, at
  the plane jet's S; the axis asymptotics (i) numerically.
- Say whether (A) is needed for the C_f case: it is not (D48 used a scalar argument); C_mono needs it only for (i).
