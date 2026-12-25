# F3 from its derivation (Folke, 2026-12-25; by hand, unjudged, no number computed)

**The derivation fixes Λ (reading C) but no time for a driven, steady trio. F3 is not derived; don't test it.** "Loss never negative" was wrong.

## Reading C, and why
Box, real modes x_a: dx_a/dt = ½ Σ B_ade x_d x_e, B symmetric in de, B_abc + B_bca + B_cab = 0; <x_a x_b> = r_a δ_ab. Trial: ln ρ = ln ρ_G + Σ_t λ_t x_a x_b x_c, so T_t = λ_t r_a r_b r_c.
The residual applies the exact Liouville operator N·∇ to each member. N_g holds every pair d, e; nothing names a stirrer. So a four-set f collects **all six merges**, each with the full symmetric B (both legs):
- A_f = Σ_(six pairs de in f) Σ_g B_gde λ_(g, f minus de)
- ‖Λλ‖² = Σ_f A_f² r_f (r_f: product of its four r)

A and B drop parts.
Source: σ_t = r_a r_b r_c s_t, with s_t = B_abc/r_a + B_bca/r_b + B_cab/r_c.

The per-trio quotient (an **added step**), t summed over the polarisations and phases of one wave trio τ, f = (t minus g) plus d, e, and A_f taken at λ = s:

**c²(τ) = [ Σ_t s_t Σ_(g in t) Σ_(d<e) B_gde r_f A_f ] / [ Σ_t s_t² r_a r_b r_c ]**

## Why the time is not fixed
[Turkington](https://arxiv.org/abs/1207.2692) (eqs. 26-52) assumes an equilibrium base: no source. Ours has one. Taken literally, with λ' = s + Jλ - ∂V/∂λ and V = ½λMλ + gλ (C = 1):
M' + M² - J†M - MJ = W,  g' + (M - J†)g = Ms.
For J = 0 the steady g equals s, so λ' = -Mλ: **the source is cancelled and no trio correlation is built.** With viscosity only a part ν/(M+ν) of it survives. So the literal principle gives no inviscid transfer.
My page mixed two added assumptions: superposing free relaxations by age (F1, time π/(2c)) and applying the steady rate to the present state (F2, time 1/c). They differ by π/2. A non-stationary base is a further assumption.

## (1) Sign at the equal trio
The quotient is <σ, Wσ> at one trio: a trio's own action against everybody's. It is not a square, and nothing guarantees its sign. **Time per trio does not follow from the principle.** The sure square, one trio acting alone, loses the cancelling of carrying. Only the operator W = Λ†Λ and its root are non-negative. It is finite there by symmetry, but shares F2's missing derivation.

## (2) Convergence, k^(-5/3), trio size k (scaling estimate, not a proof)
- Small stirrers m: carrying cancels among the merges, A is of order m, A² r(m) d³m goes as m^(1/3) dm. **Converges.**
- Large M: neighbouring trios have λ of order k/r(M). The two merges in which a trio member advects the small pair cancel at leading order. What is left in the numerator goes as M^(-5/3) dM. **Converges.** Without that cancellation it would go as M^(-2/3) and diverge, so a program must keep all six merges together. Pressure projector not followed term by term.

## (3) The weight
**A choice.** The source leaves it free. One has a reason (the mean-square residual measures information lost), but nothing forces it; the rate is proportional to it.

## To make it testable
It needs a least-residual principle that holds with a source; I have none. The claim is untouched; this equation is not established. **Free decay** of an imposed trio correlation could test F1 with C, with no transfer constant.
