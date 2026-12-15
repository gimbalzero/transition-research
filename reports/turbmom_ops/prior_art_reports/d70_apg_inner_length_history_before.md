# Prior art, D70 (BEFORE): the Principle under APG lacks (i) a longer inner length, (ii) history/lag

Stored verbatim from the turbmom-prior-art agent (stage BEFORE, 2026-12-15). The agent had no shell and did not check
the commit. It read the existing reports `neg_apg_outer_length`, `result61_wall_followup`, `principle_after_r115` and
papers.md, and does not repeat them.

**Already known? Yes, both parts, under other names.**

(i) **A longer inner length under APG**
- Galbraith, Sjolander & Head 1977 give l = κyD√τ⁺. Seen only through Griffin & Fu 2020, App. A.
- Granville 1989 adds an APG-dependent A⁺. Through Bi, its τ⁺ ≈ 1 + αp⁺y⁺ with α = 0.9.
- Conley & Leonard 1994 (pp. 3–5 read) multiply the inner slope by G₃ = 1 + 0.307β − 0.0391β² for 0 ≤ β ≤ 5.34,
  with G₃ = 1 for β < 0 and 1.52 above 5.34. They cite Bradshaw's data: "the slope of the curves near the wall
  increases with the strength of the pressure gradient." The agent's arithmetic: 1/G₃ ≈ 0.79, 0.69 and 0.62 at
  β = 1, 2 and 4.
- Bi 2026 (arXiv:2604.26225, pp. 1–10 of 25 read) uses l = κy√(1 + (1.5β/0.491)·((2+3β)/3β)^{2/3}·y*), with κ = 0.45
  held fixed and β_c ≈ 6.2. At β = 0 it reverts to the ZPG form, and it is validated on Bobke B1 and B2.
- The Principle's cap min(τ̂^p, …) is what removes this √τ̂ growth. The earlier R61 report already said so.

(ii) **History/lag: Johnson & King 1985** (NASA TM-86826, pp. 1–5 read)
- The model is ν_t = ν_to(1 − exp(−ν_ti/ν_to)), with ν_ti = D²·0.4y·√τ_m and ν_to = σ(x)·0.0168·U_e·δ*/[1 + 5.5(y/δ)⁶].
- The lag ODE is Ū_m dτ_m/dx = (a₁/L_m)·τ_m·[√τ_eq,m − √τ_m] − a₁𝒟_m, where τ_eq is evaluated with σ = 1.
- The model's motivation (quote): "Eddy-viscosity models tend to predict too rapid a change in the Reynolds shear
  stress."
- Constants, from Rumsey & Vatsa 1993 pp. 3–4 (scan partly garbled):
  - a₁ = 0.25 and A⁺ = 15;
  - L_m = 0.4y_m for y_m/δ ≤ 0.225, otherwise 0.09δ;
  - 𝒟_m = 0.5·τ_m^{3/2}·(σ^{1/2} − 1)/[0.25·L_m·(0.7δ − y_m)] (the 0.7 is unverified);
  - σ is limited to 0.1–4.
- **Equilibrium form.** When Ū_m dτ_m/dx → 0, σ → 1 and τ_m → τ_eq (TM, p. 3), so in parallel flow it is exactly
  algebraic. That algebraic model uses u_m = √τ_m, not u_τ, so it is not bit-identical to a u_τ model. J-K1990A uses
  max(u_m, u_τ) with A⁺ = 17.
- The agent's arithmetic, not from a source: linearising gives a relaxation length 2L_m·Ū_m/(a₁√τ_m) ≈ 8L_m·Ū_m/u_m.
  With L_m = 0.09δ and Ū_m/u_m ≈ 10, that is about 7δ.

(iii) **Coleman, Rumsey & Spalart 2018** (JFM 847; §3.5 pp. 53–56 read)
- Their length scales:
  - ℓ_U = u_τ/(dU/dy);
  - ℓ_νt = ν_t/u_τ;
  - ℓ_t = √(−u′v′)/(dU/dy), which is the Principle's l;
  - ℓ_P = u_τ³/(−u′v′·dU/dy).
- In a constant-stress layer all four equal κy. They "differ by various powers of" −u′v′/u_τ².
- Their ordering: ℓ_P < ℓ_U < ℓ_t < ℓ_νt in APG, and ℓ_P > ℓ_U > ℓ_t > ℓ_νt in FPG.
- On which is most resilient: "the log-law and mixing-length scales are more resilient to pressure gradients than the
  other two options". In Couette–Poiseuille flow ℓ_U is least sensitive.
- On hysteresis: lengths depart from κy at higher y⁺ under APG than under an FPG of comparable (slightly weaker)
  magnitude. At x/Y = 5, long after reattachment, the deviations are "still strong".
- Their κ band is 0.38–0.41, and they use 0.15δ̃₉₉₅ as the limit of the classical inertial sublayer.
- An identity from their definitions: ℓ_U = κy implies ℓ_t = κy·√(−u′v′/u_τ²). That is Galbraith's form.
- "Coleman, Rumsey & Spalart 2015" was not found. The 2015 paper they cite is Coleman, Garbaruk & Spalart, FTC 95, 261
  (abstract only).

(iv) **Other corrections, and which leave ZPG and channel unchanged**
- Nickels 2004 (JFM 521, 217; through Bi): p⁺y_c³ + y_c² − Re_c² = 0 with Re_c = 12. At p⁺ = 0 it reduces to
  y_c⁺ = 12. It changes the sublayer and the intercept, not κ.
- Cebeci–Smith N = (1 − 11.8p⁺)^{1/2} and Kays–Crawford A⁺(p⁺) (constants unverified) both reduce to A⁺ = 26 at
  p⁺ = 0. They act on damping only.
- Galbraith, Granville, Bi and Conley's G₃ all reduce to κy when τ⁺ ≡ 1 or β = 0.
- The u_p = (ν·dp/dx/ρ)^{1/3} blends of Perry, Szablewski or Mellor were not found as formulas. Bi uses u_p only for
  the half-power limit. Knopp 2022 (FTC 109, 571; search summary only) gives an APG wall law in which the log layer
  thins and a half-power law sits above it.

**Known failures and criticisms**
- Griffin & Fu: √τ⁺ raises the log intercept in APG, which is opposite to wall-resolved LES (Bobke). They also say the
  n = 1 damping gives the wrong near-wall scaling.
- Bi: √τ⁺ gives imaginary lengths in FPG.
- Conley & Leonard: their model amounts to "essentially three separate models", one per pressure gradient.
- Rumsey & Vatsa: Johnson–King 1985 puts shocks too far forward in attached transonic flow.
- **Possible conflict with D70(i).** In Coleman 2018 Fig. 14(c) (Case C, x/Y = −5, p⁺ = 0.017, low Re), ℓ_t lies
  *below* κy above y⁺ ≈ 60. D70 needs a *longer* length. The caller should check this.

**Untried, as far as the agent could tell (medium confidence).** No published statement was found of the specific
shortfall numbers (0.56–0.72 and 15–27%) for this rule.

**Sources**
- Johnson & King, NASA TM-86826, 1985: https://ntrs.nasa.gov/citations/19860004207 (pp. 1–5).
- Rumsey & Vatsa, AIAA 93-0192: https://ntrs.nasa.gov/citations/20040129592 (pp. 3–4).
- Coleman, Rumsey & Spalart, JFM 847 (2018), doi 10.1017/jfm.2018.257: https://ntrs.nasa.gov/citations/20190026476
  (pp. 47–57).
- Conley & Leonard, NASA TM-106772, 1994: https://ntrs.nasa.gov/citations/19950008193 (pp. 1–5).
- Bi, arXiv:2604.26225 (2026) (pp. 1–10).
- Griffin & Fu, arXiv:2010.04097 (pp. 14–17).
- Nickels, JFM 521, 217–239 (2004), doi 10.1017/S0022112004001788 (abstract).
- Coleman, Garbaruk & Spalart, FTC 95, 261 (2015), doi 10.1007/s10494-015-9621-5 (abstract).
- Knopp, FTC 109, 571 (2022), doi 10.1007/s10494-022-00367-1 (summary).
- Foucaut, Dupont & Stanislas (authors uncertain), AIAA J. 41 (2003), doi 10.2514/2.1937 (title only).
- Johnstone, Coleman & Spalart, JFM 643, 163 (2010): eprint returned 403.

**Papers to register (for the coordinator)**
```
| ColemanGarbarukSpalart2015 | Coleman, G. N., Garbaruk, A. & Spalart, P. R. (2015). Direct numerical simulation, theories and modelling of wall turbulence with a range of pressure gradients. Flow Turbul. Combust. 95, 261-276 | 10.1007/s10494-015-9621-5 | prior_art (D70): abstract only | wanted |
| Johnstone2010 | Johnstone, R., Coleman, G. N. & Spalart, P. R. (2010). The resilience of the logarithmic law to pressure gradients: evidence from DNS. J. Fluid Mech. 643, 163 | https://eprints.soton.ac.uk/71722/ (403) | prior_art (D70): not read | wanted |
| Knopp2022 | Knopp, T. (2022). An empirical wall law for the mean velocity in an adverse pressure gradient for RANS turbulence modelling. Flow Turbul. Combust. 109, 571-601 | 10.1007/s10494-022-00367-1 | prior_art (D70): search summary only | wanted |
| Foucaut2003 | (Foucaut, J.-M., Dupont, P. & Stanislas, M.; authors unverified) (2003). Decelerating boundary layer: a new scaling and mixing length model. AIAA J. 41 | 10.2514/2.1937 ; hal-00139388 | prior_art (D70): title only | wanted |
```
Updates to existing rows:
- Nickels2004: JFM 521, 217–239, doi 10.1017/S0022112004001788; Re_c = 12 (through Bi).
- Bi2026: pp. 1–10 read (eqs. 7–9 and 15–26).
- Conley1994: pp. 1–5 read (G₃ formula).
- Coleman2018: §3.5 quoted (D70).
- JohnsonKing1985TM: eq. 4, add D70.
- Granville1989: J. Fluids Eng. 111, 94; α = 0.9 (through Bi).

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 0
nearest: Galbraith, Sjolander & Head 1977 (l = kappa*y*sqrt(tau+), APG inner growth) plus Johnson & King 1985 (lag ODE for tau_max, a1 = 0.25)
difference: the diagnosis that the cap removes Galbraith's growth, and the lag deficit, measured for this rule (0.56-0.72; Cf 15-27% low); these are the rule's own numbers, not a new mechanism
would_change: reading Galbraith 1977 / J-K 1985 primaries confirming the forms (toward N0); evidence that ell_t < kappa*y in APG, as in Coleman 2018 Fig. 14c, would make (i) conflict with that observation (toward N4 for part i)
```
Depth is shallow: sections of five primaries were read, none in full. Both parts rate N1: (i) Galbraith, Granville,
Conley G₃ and Bi; (ii) Johnson–King.
