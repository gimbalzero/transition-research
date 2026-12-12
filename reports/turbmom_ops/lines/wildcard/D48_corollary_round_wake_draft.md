### 11. Corollary: the round wake (added after judge report 1; its own scope; a negative constraint only)

**Identity first (exact, no closure).** Small-deficit far wakes, u = U_∞ − U_s(x) f(η), η = y/y_½ (plane) or
r/r_½ (round), thin layer, high Reynolds number, τ = U_s² g(η). The momentum equation
U_∞ ∂u/∂x = r^{−j} ∂(r^j τ)/∂r (j = 0 plane, j = 1 round), with U_s ∝ x^{−1/2}, y_½ ∝ x^{1/2} (plane) and
U_s ∝ x^{−2/3}, r_½ ∝ x^{1/3} (round), integrates once (g = 0 on the axis by symmetry, r^j τ → 0) to

    g(η) = S η f(η),   S = (U_∞/U_s) dy_½/dx  (plane)  or  (U_∞/U_s) dr_½/dx  (round),

the same equation in both geometries (check script part 6, sympy: the residual of the PDE with this g is zero for
both). The definitions are those of `sigma.similarity` (`round_wake`: a = 3, b = ξ, momentum N f′ = −S ξ f, "the
plane wake's"; tests/test_scorecard.py checks the bit-for-bit identity).

**Statement.** For every closure that gives the scaled stress as a fixed functional of the similarity profile
computed without the axisymmetric metric — every member of D45's class C (local in ξ, f, f′), and every functional
of f on η ≥ 0 with the plane measure dη (for example a stress-weighted width ∫|g| dη / max|g|) — the round and plane
wake problems are the same problem, so S_round wake = S_plane wake exactly.

**Scope.** Covered: class C (D45 §4, with H1-H2) and any functional of the profile that uses dη only. Not covered:
functionals using the metric (r dr weights, areas, the round jet's G-type integrals applied to the wake); transported
fields (the advection terms differ: a = 3 vs 2 in sigma.py); non-local operators in physical space (they see the
metric); any closure using U_∞, which R1 excludes (D45 E4); finite deficit.

**Comparison (after the identity).** Public band of the round/plane wake ratio: 2.6-9.4 (Result 62, from the
measured round wake 0.27-0.68 and plane wake 0.072-0.103; also in RESTART.md). SEEN: Result 62, RESTART.md. Every
covered closure gives 1. This is a negative constraint on a class, not a held-out test or a prediction; nothing is
fitted. Result 62 found transported closures reach at most 1.4.

**Consequence with D48 §5 and the paper note in the wildcard STATE (2026-12-12).** The round/plane jet row needs
the round flow's eddy-viscosity level below the class-C value (D48), the round/plane wake row needs it 2.6-9.4 times
above it. A closure whose round/plane difference is a factor of the geometry alone (a dimension-dependent constant, a
hydraulic-radius length b/2 against b) multiplies the jet and the wake of the same geometry by the same factor and
cannot pass both ratio rows. A metric-weighted functional of the profile is not excluded by this remark, because the
jet and wake profiles differ; whether one can pass both rows is open.
