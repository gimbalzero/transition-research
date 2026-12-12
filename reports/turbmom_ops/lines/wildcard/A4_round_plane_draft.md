## DXX (2026-12-12). Does every local similarity closure spread the round jet faster than the plane jet? Status: DRAFT (line `wildcard`, audition 4), candidate class statement, not judged. For the defect-only subclass C_f of D45's class C (scaled stress a function of the defect and its gradient only), S_round/S_plane > 1 for any constants (proof); for the full class C, numerically no member found at or below 1. Every member of C_f fails the round/plane row (0.82-1.0). Nothing frozen; no law proposed.

### 1. Question and literature

The round-jet/plane-jet anomaly (Pope 1978): standard closures spread the round jet faster than the plane jet,
while experiments show it slower (benchmark: plane 0.100-0.110, round 0.086-0.102, ratio row 0.82-1.0; uniform
ν_t gives 1.066, D45 E3). Pope's vortex-stretching correction is the published fix and acts only through a
transported dissipation equation. Is the anomaly a property of a whole class of local closures?
Prior-art check requested 2026-12-12.

### 2. Governing equations

As D45 §2: thin layer, high Reynolds number, self-similar far field; plane jet U_s² y_½ constant, round jet
U_s r_½ constant; S = dy_½/dx. Integrated once (D45 E1): plane g = S F f/2, F = ∫₀^ξ f; round g = S G f/ξ,
G = ∫₀^ξ f ξ′ dξ′; f(0) = 1, f(1) = ½; g = |τ|/U_s².

### 3. Exact consequences

E1. With Q_p = F/2 and Q_r = G/ξ, both read g = S f Q.
E2. dQ_p/dξ = f/2; dQ_r/dξ = f − G/ξ² = f − θ_r/2, θ_r = 2G/ξ² the disc mean of f (D45 E2).
E3. For f strictly decreasing, θ_r(ξ) > f(ξ) on (0, 1], hence dQ_r/dξ < f/2 = dQ_p/dξ wherever both profiles take
the same value at the same ξ. (Equality only on the axis.)

### 4. The class

**C_f** (a subclass of D45's class C, same hypotheses H1-H2): the scaled stress is g = T(f, −f′), with T
continuous, T(q, 0) = 0, strictly increasing and unbounded in its second argument, and the inverse Φ(q, s) locally
Lipschitz in s for s > 0. No explicit dependence on ξ. Members: uniform ν_t = c U_s y_½; ν_t = U_s y_½ N(f) for any
positive Lipschitz N; mixing length l = β y_½ (and l = y_½ L(f)); power laws in the gradient.

Not covered: everything D45 §4 lists as outside C; and members of C with explicit position dependence N(ξ, f)
(numerical evidence only, §8).

### 5. Derived result

**Theorem.** For every member of C_f, S_round > S_plane.

Proof. Each profile is strictly decreasing (D45 §5), so it can be described by its inverse. Take q = 1 − f ∈ [0, ½]
as the independent variable and X(q) the position where the profile takes the value 1 − q. Then, for either jet,

    X′(q) = 1/Φ(f, S f Q),

with Q′ = X′ f/2 (plane) or Q′ = X′ (f − θ_r/2) (round), by E2. Write P = −Q. The plane system
(X′, P′) = (1/Φ(f, −S f P), −f/(2Φ(f, −S f P))) is cooperative: X′ is non-decreasing in P (Φ increases with its
second argument), and P′ does not depend on X. Suppose S_r ≤ S_p. The round jet's state (X_r, P_r) satisfies
X_r′ = 1/Φ(f, S_r f Q_r) ≥ 1/Φ(f, S_p f Q_r) (the plane field at the round jet's state) and
P_r′ = −X_r′(f − θ_r/2) > −X_r′ f/2 (E3), and both systems start from X = 0, Q = 0. By the comparison theorem for
cooperative systems (Kamke), X_r(q) ≥ X_p(q) and Q_r(q) ≤ Q_p(q) for all q, with strict inequality for q > 0.
At q = ½ this gives X_r(½) > X_p(½); but both equal 1 (f(1) = ½). Contradiction: S_r > S_p. ∎

Technical point for the judge: at q = 0 (the axis) X′ is unbounded (Φ(1, 0) = 0). The comparison is started at a
small q₀ from the axis expansions of the two profiles, f ≈ 1 − S ξ²/(4 N(1)) (m = 1, both jets, to leading order),
where the ordering holds by E3 at second order; to be written out in full.

The infimum is 1, approached by top-hat-like members (θ_r, θ_p → 1).

**Corollary (rows).** Every member of C_f gives round/plane > 1, outside the row 0.82-1.0, for any constants. The
two individual jet rows are not excluded by this result (round 0.101 with plane 0.1005 is inside both bands).

### 6. Prediction (what would prove it wrong)

A converged member of C_f with S_round ≤ S_plane. For the full class C: a member at or below 1 would show that the
restriction to C_f is essential (it would not contradict the theorem).

### 7. SEEN

D45 (statement, check script, part 4 top-hat family: round/plane → 1.0016); the wildcard sketches a4_* (screen-grade).

### 8. Unresolved

- Explicit position dependence. The plane system's P′ then depends on X with no fixed sign and the comparison
  fails. Numerically (screen-grade): minimisers over N(ξ) reach 1.0059-1.0166, over N(f) 1.0038-1.0053; a designed
  member built on the system's negative feedback 1.0027; joint N(ξ, f) search: pending.
- The margin is zero at the row's edge: the theorem excludes the ratio row but not the two jet rows.

### 9. Check script

To be written with the reserved number: the ordering X_round ≥ X_plane at equal S for defect-only members (sketch
`a4_ordering.py`), the axis expansions, the minimisers and the designed member.
