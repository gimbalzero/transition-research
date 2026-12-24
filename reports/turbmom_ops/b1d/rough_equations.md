# Rough walls: the equations of the option, for two independent codes

Status: draft, not judged. **The transition law of section 2 (between k₁ and k₂) failed its screen** ([S-ROUGH-B](screen_rough.md)); it stays here so that
the two codes solve the same equations. Derivation: [rough_wall_v2.md](../ideas/rough_wall_v2.md). This page is complete by itself, so that a
second code can be written from it alone. Nothing here is a benchmark row.

## 1. The rule on a smooth wall (version 1, parallel flows)

(ν + l²|S|) S = τ, with S the mean shear (dU/dy or dU/dr), τ the total stress. Each point belongs to one wall, with wall stress
τ_w, u_τ = √|τ_w| (density 1), d the distance to that wall, τ̂ = |τ|/|τ_w|, d⁺ = d u_τ/ν, r_w that wall's radius (ratio 1 in plane flow):

    l = D κ d (r/r_w)^q min(τ̂^p, 1),   D = 1 − exp(−d⁺ √τ̂ / A)
    κ 0.401, A 25.2, p 0.639, q 0.352

## 2. The option: sand-grain height k_s on a wall

k_s = 0 is the smooth wall: the smooth code path, bit for bit. Otherwise, for points of that wall only:

    d is replaced by d + δ in both places of l (in d and in d⁺).  τ, τ̂, r and the split are those of the true position.
    U at y = 0 is the wall's own speed, as on a smooth wall.
    k⁺ = k_s u_τ/ν with that wall's u_τ;   δ = δ⁺ ν/u_τ;   U₀(δ⁺) = ΔU(k⁺)

- U₀(y⁺): the rule's smooth constant-stress layer: (1 + l⁺² U₀′) U₀′ = 1, U₀(0) = 0, l⁺ = κ y⁺ (1 − exp(−y⁺/A)).
- B₀ = lim [U₀ − ln(y⁺)/κ] for y⁺ → ∞ (about 5.06; compute it).
- ΔU(k⁺) = ξ b, with b = ln(k⁺)/κ + B₀ − B_s, B_s = 8.5.
  - k₁ = exp(κ (B_s − B₀)), where b = 0; k₂ = 90.
  - k⁺ ≤ k₁: ΔU = 0, so δ = 0.   k⁺ ≥ k₂: ξ = 1.
  - between: ξ = sin[ (π/2) ln(k⁺/k₁) / ln(k₂/k₁) ].

**The fully rough law, the one that goes to the judge:** ξ = 1 whenever b > 0. It is a form only for walls declared fully rough.

## 3. Flows

| Flow | Inputs | Equations | Outputs |
|---|---|---|---|
| channel, both walls alike | Re_τ = u_τ h/ν; k_s/h | τ = u_τ² (1 − y/h) on 0 ≤ y ≤ h | U_b⁺ (mean over h), U_c⁺ (y = h), U_band⁺ (mean over 0.2 ≤ y/h ≤ 0.3) |
| pipe | Re_b = 2 U_b R/ν; k_s/R | τ = τ_w (1 − y/R), r/r_w = 1 − y/R; U_b = area mean | λ = 8 τ_w/U_b² |
| channel, two different walls | Re_* = h √(G h)/ν, h the half gap; k_s/h of each wall | τ = τ₁ − G y on 0 ≤ y ≤ 2h; U = 0 at both walls; split at τ = 0 | τ₁/\|τ₂\|; U_b/√(G h) |
| plane Couette, walls may differ | Re_c = U_w h/ν, walls at −U_w and +U_w, gap 2h; k_s/h of each | τ constant; split at mid-gap; U continuous there | C_f = 2 τ/U_w² |
| annulus | α = r_i/r_o; R_b = U_b (r_o − r_i)/ν; k_s/(r_o − r_i) of each wall | τ = a r + b/r, τ(r_i) = τ_i, τ(r_o) = −τ_o; U = 0 at both; split at τ = 0; r_w = own wall's radius; U_b = area mean | C_f,i = 2τ_i/U_b², C_f,o = 2τ_o/U_b² |

## 4. Agreement test (none of these is a benchmark row)

A pair of k_s values is (inner, outer) for the annulus and (wall at y = 0, wall at y = 2h) for plane flow; in Couette flow the first moves at −U_w.
Two codes agree if every output is within 0.02%, each code grid-converged to 0.005%.

| # | Flow | Inputs |
|---|---|---|
| 1-3 | channel | Re_τ 500, k_s/h 0.03 ; Re_τ 2500, k_s/h 0.01 ; Re_τ 300, k_s/h 0.4 |
| 4-6 | pipe | Re_b 50000, k_s/R 0.01 ; Re_b 3×10⁵, k_s/R 0.05 ; Re_b 2×10⁶, k_s/R 0.02 |
| 7-9 | two walls | Re_* 1000, k_s/h (0.05, 0) ; Re_* 5000, (0.04, 0) ; Re_* 600, (0.02, 0.1) |
| 10-12 | Couette | Re_c 12000, k_s/h (0.05, 0.05) ; Re_c 20000, (0.1, 0) ; Re_c 5000, (0.03, 0) |
| 13-15 | annulus | α 0.5, R_b 40000, (0.03, 0) ; α 0.2, R_b 10⁵, (0.05, 0.05) ; α 0.8, R_b 25000, (0, 0.04) |
| 16 | channel, k_s = 0 | Re_τ 500: the smooth code, bit for bit |

## 5. Revision 2 of the form: the length is left alone, the velocity starts at y = δ

Same flows, inputs, outputs and cases as sections 3 and 4. δ is found exactly as in section 2, with the fully rough law: ΔU(k⁺) = max(b, 0). What changes is where δ is used, for the
points of a rough wall only:

    d < δ:   U = the wall's own speed, S = 0
    d > δ:   (ν + l²|S|) S = τ with the smooth-wall l of section 1, d and d⁺ not shifted

- τ, τ̂, r, the split and the wall stress τ_w (the total stress carried to d = 0) are those of the true position, as before.
- U is continuous, so at d = δ it equals the wall's speed.
- Mean velocities are still taken over the whole channel, pipe, gap or annulus. The layer d < δ carries only the wall's own speed (zero for a wall at rest).
- δ = 0 gives the smooth wall through the same formula.
