## D51 (2026-12-12). Does the round jet spread faster than the plane jet for every local similarity closure whose eddy viscosity (or mixing length) does not increase outward? Status: CLASS STATEMENT, DRAFT for judge DERIVATION (line `wildcard`, attempt 3; number reserved by the coordinator 2026-12-12). For C_mono (members of D45's class C whose stress at fixed defect and gradient does not increase with y/y_½, with a regular axis), S_round/S_plane > 1 for any constants (proof), so every member fails the round/plane ratio row (0.82-1.0) at its committed upper edge. Extends D48 from defect-only shapes to position-dependent ones. Measured ν_t profiles used as position shapes are not covered (they rise locally, §7). Nothing frozen; no law proposed.

### 1. Question and what this adds to D48

D48 proved S_round > S_plane for C_f, the defect-only closures (stress a function of the defect f and its gradient,
with no y/y_½ dependence). No local rule in use has that form: published algebraic shapes and the measured jet and
boundary-layer ν_t depend on position and fall toward the turbulent front (Result 58). This entry covers those whose
stress does not increase outward at fixed defect and gradient. Literature and the round-jet/plane-jet anomaly: as
D48 §1 (Pope 1978; Launder et al. 1973; Pope 2000, §5.4; prior-art report
`reports/turbmom_ops/prior_art_reports/round_plane_class_statement.md`). No published ordering theorem for a class
of local closures was found there.

### 2. Governing equations

As D48 §2: thin layer, high Reynolds number, self-similar far field; plane jet U_s² y_½ constant, round jet U_s r_½
constant; S = dy_½/dx; integrated once, g = f R with R = S F/2 (plane, F = ∫₀^ξ f) or R = S G/ξ (round,
G = ∫₀^ξ f ξ′ dξ′); f(0) = 1, f(1) = ½. Definitions are those of the scored rows (`scorecard.py:944`, D48 E5).

### 3. Exact consequences (no closure)

E1-E3 of D48: dR_p/dξ = S f/2, dR_r/dξ = S (f − θ_r/2), θ_r = 2G/ξ² > f on (0, 1] for strictly decreasing f.
E4. Homogeneity: replacing T by kT replaces S by kS (g = kT₀ = S w ⇔ T₀ = (S/k) w), so the ratio S_r/S_p does not
depend on an overall constant.

### 4. The class (in place of closure assumptions)

**C_mono.** One function T(ξ, q, p) on [0, ∞) × [½, 1] × [0, ∞), continuous, with T(ξ, q, 0) = 0, strictly increasing
and unbounded in p; the scaled stress magnitude is g = T(ξ, f, −f′) in both jets (H1 of D45: the magnitude of the
excess, sign down-gradient), with the same constants. Let Φ(ξ, q, s) be the inverse in p (T(ξ, q, Φ) = s); it is
continuous, strictly increasing in s, Φ(ξ, q, 0) = 0. Hypotheses:

- **(M) non-increasing outward:** for every (q, p), T(ξ, q, p) is non-increasing in ξ (equivalently Φ(ξ, q, s) is
  non-decreasing in ξ for every (q, s)). For an eddy viscosity ν_t = U_s y_½ N(ξ, f), T = N p and (M) reads
  "N(ξ, q) non-increasing in ξ for each q"; for a mixing length l = y_½ L(ξ, f), T = L² p², "L(ξ, q) non-increasing in ξ".
- **(A) regular axis:** T(ξ, q, p) = N₀ pᵐ (1 + o(1)) as (ξ, q, p) → (0, 1, 0), for some N₀ > 0 and m > 0.
- **(W) well posed:** for each S > 0 each jet's profile from f(0) = 1 is unique and depends continuously on S (for
  example Φ locally Lipschitz in (q, s) for s > 0, uniformly in ξ on [0, 1]).
- S > 0 (as D48).

C_f satisfies (M) trivially; C_mono adds explicit position dependence at the price of (A) and (W).

**Rules covered, with the reason** (each written in y/y_½ and the defect, constants arbitrary):
| Rule | Form | (M) | (A) |
|---|---|---|---|
| Prandtl (1942) constant exchange on y_½, Görtler, Reichardt | ν_t = c U_s y_½ | constant in ξ | N₀ = c, m = 1 |
| Prandtl mixing length on y_½ | l = β y_½ | constant | N₀ = β², m = 2 |
| intermittency-weighted eddy viscosity | ν_t = c U_s y_½ γ(ξ), γ non-increasing (e.g. an erf or Gaussian fall-off) | γ non-increasing | γ(0) > 0 |
| intermittency-weighted mixing length | l = β y_½ γ(ξ)^a, a > 0 | as above | as above |
| any of the above times a defect factor | N(ξ) M(f), N non-increasing, M > 0 continuous | yes | M(1) N(0) > 0 |

**Not covered:** everything outside D45's class C (D45 §4 table: profile functionals such as √τ_R, W, an edge
width, Launder et al.'s y_G; transported fields; non-local operators; rules sensing ∂U/∂x, V or entrainment);
members of C that rise outward anywhere; members with ν_t → 0 on the axis (fail (A)); and **measured ν_t profiles
used as functions of position**: on the committed data they rise locally (§7, check part 5). The same measured
profile used as a function of the defect is in C_f and covered by D48.

### 5. Derived result

**Theorem.** For every member of C_mono, S_round > S_plane.

Proof. Notation of D48 §5: q = 1 − f ∈ [0, ½] (each profile is strictly decreasing, D48 §5 (i)); X(q) the
position at which f = 1 − q; R(q) as in §2. With G(q, X, R) := 1/Φ(X, 1 − q, (1 − q) R) > 0,

    X′ = G(q, X, R),   R_plane′ = S (f/2) G,   R_round′ = S (f − θ_r/2) G,

G strictly decreasing in R (Φ strictly increasing in s) and, by (M), non-increasing in X. Suppose S_r ≤ S_p. Fix
ε > 0 and let (X̃, R̃) be the plane jet at S̃ = S_p (1 + ε) > S_r.

(i) Axis. By (A), near ξ = 0: F = ξ (1 + o(1)) and G/ξ = (ξ/2)(1 + o(1)), so in both jets the stress argument is
f R = (S ξ/2)(1 + o(1)) and −f′ = (S ξ/(2N₀))^{1/m} (1 + o(1)). Hence q = κ(S) ξ^β (1 + o(1)) with β = 1 + 1/m and
κ(S) = (S/(2N₀))^{1/m}/β, X(q) = (q/κ)^{1/β} (1 + o(1)), and R(q) = (S/2)(q/κ)^{1/β} (1 + o(1)) ∝ S^{m/(m+1)} q^{1/β}.
κ increases with S, so S_r < S̃ gives X_r > X̃ and R_r < R̃ on some (0, δ). (Check part 1: the ratios to the
leading-order forms tend to 1 as q → 0 for five members.)

(ii) First violation. Let D₁ = X_r − X̃, D₂ = R̃ − R_r and q* the supremum of δ ≤ ½ with D₁ > 0 and D₂ > 0 on
(0, δ). Suppose one of them vanishes at q* (q* < ½, or q* = ½ with a zero there); both are ≥ 0 at q*.
 - If D₂(q*) = 0: R_r′ = S_r (f − θ_r/2) G(q, X_r, R) < S̃ (f/2) G(q, X_r, R) ≤ S̃ (f/2) G(q, X̃, R) = R̃′, using
   S_r < S̃, θ_r > f and G > 0, then (M) with X_r ≥ X̃. So D₂′(q*) > 0, impossible for a function positive on
   (0, q*) that vanishes at q*.
 - If D₁(q*) = 0 and D₂(q*) > 0: X_r′ = G(q, X, R_r) > G(q, X, R̃) = X̃′, so D₁′(q*) > 0, impossible likewise.
Hence X_r > X̃ and R_r < R̃ on (0, ½].

(iii) Limit. By (W), as ε → 0 the plane jet at S̃ tends to the plane jet at S_p uniformly on [0, ½]; so
X_r ≥ X_p and R_r ≤ R_p on [0, ½].

(iv) Endpoint. Both profiles reach f = ½ at ξ = 1: X_r(½) = X_p(½) = 1, so D₁ = X_r − X_p ≥ 0 vanishes at ½ and
D₁′(½) ≤ 0, i.e. G(½, 1, R_r(½)) ≤ G(½, 1, R_p(½)), hence R_r(½) ≥ R_p(½); with (iii) R_r(½) = R_p(½). Then
D₂ = R_p − R_r ≥ 0 vanishes at ½, so D₂′(½) ≤ 0: S_p (f/2) ≤ S_r (f − θ_r/2) at q = ½, i.e.
(S_p − S_r) f/2 + S_r (θ_r − f)/2 ≤ 0, impossible since S_r ≤ S_p and θ_r(1) > f(1) = ½. Hence S_r > S_p. ∎

The proof uses q ∈ [0, ½] only; the edge (f → 0) does not enter. (M) is used once, in (ii); (A) once, in (i); (W)
once, in (iii).

**Corollary (rows).** Every member of C_mono gives round/plane > 1, outside the committed ratio row 0.82-1.0, for any
constants. **Zero margin**, as D48: the bound is the row's upper edge; the two individual jet rows are not excluded
(round 0.101 with plane 0.1005 lies inside both bands). Support for the edge: measured round/plane 0.85-0.94
(`R18.md:26`).

Calibrated constants: none.

### 6. Prediction (what would prove it wrong)

A converged member of C_mono with S_round ≤ S_plane. Members violating (M) are not covered and do not falsify it.

### 7. SEEN

Searched on 2026-12-12 with the grep of `lessons.md` (`round/plane|round_plane|S:round_jet` over validation/*.log,
reports/turbmom_results/*.md, data/*/README*, reports/turbmom_derivations.md); the files and their classification
are D48 §7's table, unchanged: no committed rule in C_mono gives round/plane ≤ 1 (the committed values below 1 come
from profile functionals, explicit front/axis-factor rules, entrainment rules and transported fields, all outside
class C). Also seen: D48 (statement, proof, check script and log); `validation/turbmom_scorecard_unified.log`,
`validation/turbmom_r61_free_converged.log`; the prior-art reports `round_plane_class_statement.md` and
`neg_plane_round_jet.md`; Result 58 (measured ν_t shapes); `data/round_jet_hcg1994/` and
`data/free_shear_agard/SHL31_planejet.dat` (check part 5); the wildcard sketches a4_* and `cmono_check_draft.*`
(screen-grade).

**Measured ν_t as position shapes (check part 5).** Round jet (HCG 1994): ν_t/ν_t(ξ = 1) rises from 0.960 at ξ 0.2
to 1.014 at 0.7, then falls. Plane jet (Gutmark & Wygnanski 1976): falls overall from 1.49 at ξ 0.2 to 1.0 at ξ 1,
with local rises (0.5 → 0.7, 1.3 → 1.6) at the level of the data scatter. Neither meets (M) strictly; they are not
claimed as members.

### 8. Unresolved

- Members of class C that rise outward somewhere. Screen-grade only (D48 §8): minimisers over position shapes
  reach 1.0059-1.0166, all with extreme rise-and-fall shapes; whether some gives ≤ 1 is open.
- Whether (A) can be weakened (axis behaviours other than a power of the gradient).
- The zero margin, as D48.

### 9. Check script

`validation/turbmom_d51_cmono.py` (+ `.log`): (1) the axis asymptotics of step (i); (2) the ordering of steps
(ii)-(iii) at S̃ = S_p(1 + ε), ε = 10⁻² and 0, for five named members; (3) 60 seeded random members of C_mono at
two tolerances; (4) a member violating (M), reported only; (5) the measured ν_t profiles against (M).
RESULTS_PLACEHOLDER

### References

As D48. D45 (class C), D48 (C_f).
