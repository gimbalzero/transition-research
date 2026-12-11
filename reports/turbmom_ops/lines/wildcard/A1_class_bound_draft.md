# Draft derivation (line `wildcard`, audition 1): no local similarity closure passes the plane wake and a jet together

Draft for the derivation log; the number is reserved through the coordinator. Status: DRAFT, not judged. It states
an impossibility result for a defined class ([goal.md](../../goal.md), backlog I3). It proposes no law.

## 1. Question and literature

Result 58 found numerically that "no local shape law" ν_t = Λ W √τ_R F(q̂) reaches the measured ratio of plane-wake
to plane-jet spreading (0.41–0.48 against 0.55–1.05), "of the forms examined". Is there an argument that covers a
class, with no reference to the members tried?

Literature (to be completed by the prior-art check, requested 2026-12-11): the constant-exchange solutions of
Schlichting, Görtler and Reichardt need a different constant in each free flow; Townsend's flow constant R_T differs
between the wake and the jet; Wilcox tabulates the same mismatch for transported models. No bound over a class of
shape laws is known to the author.

## 2. Governing equations

Thin shear layer, high Reynolds number (molecular stress dropped), constant pressure, self-similar far field. Shear
stress τ = −⟨u′v′⟩. Scales: the velocity difference U_s(x) between the axis and the outer stream, and the half-width
δ(x) = y_½. Profile f(ξ), ξ = y/δ, with f(0) = 1, f(1) = ½, and the scaled stress g(ξ) = |τ|/U_s².

- Plane jet in still fluid, U = U_s f: U ∂U/∂x + V ∂U/∂y = ∂τ/∂y with continuity and U_s² δ constant.
- Plane wake at small deficit, U = U_∞ − U_s f: U_∞ ∂U/∂x = ∂τ/∂y with U_s δ constant.
- Round jet, U = U_s f(r/r_½): the axisymmetric form with U_s r_½ constant.

These are the equations of `src/turbmom/sigma.py` (`similarity`), whose spreading rates the scorecard rows score:
S = dδ/dx for the jets and S = (U_∞/U_s) dδ/dx for the wake.

## 3. Exact consequences (no closure)

E1. Integrating the momentum equation once from the axis:

| Flow | g(ξ) | written as |
|---|---|---|
| plane wake | S_w ξ f | S_w ξ f |
| plane jet | S_j F f / 2, F = ∫₀^ξ f | (S_j θ_p(ξ)/2) ξ f, θ_p = F/ξ |
| round jet | S_r G f / ξ, G = ∫₀^ξ f ξ′ dξ′ | (S_r θ_r(ξ)/2) ξ f, θ_r = 2G/ξ² |

E2. θ_p(ξ) is the mean of f over [0, ξ] and θ_r(ξ) is its area-weighted mean over the disc of radius ξ. If f
decreases from 1 at the axis to ½ at ξ = 1, then for every 0 < ξ ≤ 1

    ½ < θ_p(ξ) < 1,   ½ < θ_r(ξ) < 1.

So each jet obeys the wake's equation with the constant S_w replaced by a variable coefficient σ(ξ) = S θ(ξ)/2 that
lies strictly between S/4 and S/2.

E3. Galilean invariance and dimensions (requirements R1, R3). In the far wake U_∞ can be removed by a change of
frame, so a rule that obeys R1 cannot use it. A rule with no transported field and no functional of the profile then
has only U_s, δ and the local profile to build a stress from.

## 4. The class (this replaces "closure assumptions": the result is about every member)

**Class C.** There is one function T(ξ, q, p), continuous, with T(ξ, q, 0) = 0 and T strictly increasing in p, such
that in each of the three flows the scaled stress is g(ξ) = T(ξ, f(ξ), |f′(ξ)|), and the resulting profile problem
is well posed (for a given coefficient the profile from f(0) = 1 is unique). Constants inside T are arbitrary but the
same in the three flows.

Members: every eddy viscosity ν_t = U_s δ N(ξ, f) with N > 0 (Prandtl's and Görtler's constant exchange coefficient
is N constant); every mixing length l = δ L(ξ, f) (T = L² p²); any power law in the gradient; any shape law in the
defect, in the position, or in both.

Not members (the theorem says nothing about them):

| Outside the class | Why | Where examined |
|---|---|---|
| a velocity or length scale that is a functional of the profile (√τ_R, the stress-weighted width W, a stress fraction) | T then differs between the flows by a shape-dependent factor | Result 58, numerically |
| a transported field (k, ω, a carried length or stress) | history | Results 53, 54, 62 |
| a non-local kernel | line `nonlocal` | |
| a rule that senses the jet's non-parallel motion (∂U/∂x, the inflow V, an entrainment velocity) | absent from the wake at small deficit | Result 61 is of this kind and passes both rows |
| dependence on f″ or higher derivatives | the comparison argument needs a first-order problem | |

## 5. Derived result

**Theorem.** For every member of class C,

    ¼ < S_w / S_j < ½   and   ¼ < S_w / S_r < ½.

Proof. Let Φ(ξ, q, s) be the inverse of T in its last argument, increasing in s. The wake profile solves
f′ = −Φ(ξ, f, S_w ξ f); by E1 the jet profile solves f′ = −Φ(ξ, f, σ(ξ) ξ f) with S_j/4 < σ(ξ) < S_j/2 on (0, 1]
(E2, which holds because T ≥ 0 makes f decrease). Suppose S_w ≥ S_j/2. Then S_w > σ(ξ) on (0, 1], so the jet
profile satisfies f_j′ > −Φ(ξ, f_j, S_w ξ f_j): it is a strict upper solution of the wake problem with the same
starting value, and by the comparison theorem for scalar first-order equations with a unique solution f_j ≥ f_w on
[0, 1]. Both equal ½ at ξ = 1, so d = f_w − f_j ≤ 0 has a maximum there and d′(1) ≥ 0. But at ξ = 1 the two
profiles have the same value, and the strict inequality of the coefficients gives f_w′(1) < f_j′(1), that is
d′(1) < 0. Contradiction; hence S_w < S_j/2. The same argument with the roles exchanged gives S_w > S_j/4. The round
jet has the same structure with θ_r. ∎

Both ends are approached and not attained: the upper end by a top-hat profile (θ → 1), the lower by a profile that
falls to ½ at once (θ → ½). Uniform ν_t gives 2 ln 2 / (4 artanh²(1/√2)) = 0.446 for the plane jet.

**Corollary (rows).** The benchmark needs the plane jet at 0.100–0.110 and the plane wake at 0.060–0.105, so a rule
passing both has S_w/S_j ≥ 0.545; the ratio row is 0.55–1.05. With the round jet at 0.086–0.102 it needs
S_w/S_r ≥ 0.588. No member of class C passes the plane wake together with either jet, for any constants.

The same argument applied to the two jets gives only ½ < S_r/S_j < 2, which does not exclude the row 0.82–1.0.

No constant is calibrated. Nothing is frozen and no solver test is reserved: the statement is a theorem about the
similarity equations plus two measured bands.

## 6. Prediction

None in the usual sense. What could prove the statement wrong: an error in the proof (a member of class C found
numerically outside (¼, ½)); or a revision of the measured bands that lets the ratio fall below ½ (the wake's lower
edge 0.060 is the unforced DNS of Moser, Rogers and Ewing; the margin between the bound and the band is 9%).

## 7. SEEN

Result 55 (the wake band), Result 56 (closed forms for uniform ν_t), Result 58 (numerical ratios 0.41–0.48),
the scorecard row definitions, `sigma.py`'s similarity equations.

## 8. Unresolved

- Scales that are functionals of the profile. For ν_t = c[f] U_s δ N(ξ, f) the same argument gives
  S_w/S_j ∈ (c_w/c_j)·(¼, ½), so such a rule needs c_w/c_j > 1.09. Whether a named functional can supply that is
  Result 58's question and stays numerical.
- A similarity coordinate built on another width (y at a fraction p of U_s). The bound (p/2, ½) then holds for the
  spreading of that width, not of the half-width.
- The mixing layer and the wall jet have a different similarity structure and are not treated.
- The band margin is 9%; the statement leans on the wake's lower edge.

## 9. Check script

To be written with the reserved number: closed forms by sympy; random members of class C solved by shooting at two
tolerances; the approach to both ends of the bound.
