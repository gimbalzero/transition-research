## Prior-art follow-up: R61 (stage AFTER), wall part. Johnson–King 1985, Galbraith–Sjolander–Head 1977, Granville 1989, Huang–Bradshaw 1995

I worked from the files at fcaa071: the earlier report `reports/turbmom_ops/prior_art_reports/result61_rule.md`, `reports/turbmom_results/R61.md`, papers.md, prior_art.md and novelty.md. I had no shell, so I did not check the commit hash itself.

The rule's wall part is ℓ = κ·D·min(τ̂,1)^p, with ν_t = ℓ²|∂U/∂y|, D = 1 − exp(−y⁺√min(τ̂,1)/A), κ 0.401, A 25.2 and p 0.639. In the pipe there is also (r/R)^q with q 0.352.

**Already known? Yes for the wall form; the wall part drops to N1.**

**Galbraith, Sjolander & Head 1977** (secondary source only; the Cambridge full text needs a login).
- Griffin & Fu (2020, App. A and C; I read those pages) give the model as ν_t⁺ = (ℓ_G⁺)²|dU⁺/dy⁺| with ℓ_G⁺ = ℓ_P⁺·√τ⁺.
  - ℓ_P is the van Driest length κyD, with the plain damping (n = 1, b = 1).
  - τ⁺ = τ/τ_w = 1 + αy⁺ is the local linear total stress.
- That is R61's wall form with p = ½ and no cap. The stress factor sits on the length, and the velocity scale is the local total stress, not the maximum stress.
- In equilibrium, ν_t = ℓ√τ. So Galbraith gives ν_t ∝ κyD·u_τ·τ̂, and R61 gives κyD·u_τ·τ̂^(p+½) for τ̂ ≤ 1.
- The abstract (Cambridge page) says an effective wall-region κ "varies between wide limits" and can be correlated with wall-region parameters.

**Term by term against R61's wall part:**

| Term | R61 | Galbraith 1977 | Johnson–King 1985 |
|---|---|---|---|
| Base length | κy | κy | 0.4y (ν_t = 0.4·D²·y·u_m) |
| Stress factor on the length | min(τ̂,1)^0.639 | (τ/τ_w)^½, uncapped | none |
| Velocity scale | local stress (implied) | local stress | √(−u′v′_max): one value per station |
| Damping argument | y⁺√min(τ̂,1)/25.2 | y⁺/A, plain | y·u_T/(A⁺ν) with u_T = u_m, A⁺ = 15 |

R61's damping is the Cebeci–Smith local-stress damping, as the earlier report found. Correction to that report: the Cebeci–Smith 1974 form in the Ahmadi lecture notes is A = A⁺ν/(N u*) with N = (1 − 11.8p⁺)^½ and A⁺ = 26. That is evaluated at y⁺ = 11.8, not at the local y. The local-y variant attributed to Smith & Cebeci 1967 remains unverified.

The differences from Galbraith are the exponent (0.639 against 0.5), the cap at 1 (which removes Galbraith's length growth under adverse pressure gradient) and the local-stress damping. A general exponent p on the stress ratio is published for channel flow by Xu & Xu 2026 (read earlier), so this is the same family with recalibrated constants.

**Johnson–King 1985** (secondary source; the AIAA text was not obtained).
- Rumsey & Vatsa 1993, eqs. 8–11, 13–15 (pp. 2–4 read) give:
  - μ_t,i = 0.4ρD²y·u_m;
  - D = 1 − exp(−ρ_w y u_T/(A⁺μ_w)), with A⁺ = 15;
  - u_m = u_T = √(−u′v′_m), the maximum stress along the wall normal;
  - Clauser outer eddy viscosity 0.0168·q_e·δ*·Γ·σ, exponential blending, and an ODE for −u′v′_m with a₁ = 0.25.
- Later versions:
  - J-K1990A (Abid et al.): u_T = max(u_m, √(τ_w/ρ_w)), A⁺ = 17.
  - J-K1990J (Johnson & Coakley 1990): the inner model blends with an equilibrium model. Its blending formula (eq. 22) is illegible in the scan (unverified).
- Griffin & Fu confirm that J–K uses √(peak −u′v′), not u_τ.
- So J–K does **not** lower the rating. It has no profile of local stress, no power on the length, and no stress in the damping argument beyond the per-station u_m.

**Granville 1989** (J. Fluids Eng. 111, 94; secondary source only): Griffin & Fu say it keeps Galbraith's √τ⁺ length and makes A⁺ depend on α = (ν/τ_w)dP/dx. I found no constants. I did not find "Granville 1990".

**Huang & Bradshaw 1995** (AIAA J. 33(4), 624–632): abstract only, via a database listing. Pressure gradient strongly affects the temperature law of the wall but has comparatively little effect on the velocity law. What the paper says about local-stress scaling is unread.

**Known criticisms**
- Griffin & Fu: Galbraith's √τ⁺ raises the log intercept in adverse pressure gradient, which is opposite to wall-resolved LES. They give the same criticism of the van Driest, Galbraith and Granville near-wall exponent (n = 1 gives ν_t ~ y⁺⁴, not y⁺³). R61's damping has the same n = 1 form.
- Rumsey & Vatsa: J-K1985 puts shocks too far forward in transonic attached flows.

**Untried:** unchanged from the earlier report. These parts stay N2, medium confidence: the free-shear part (entrainment-edge λ_E), the radius factor at the production site, and one constant set across wall and free-shear flows.

**Read in this pass**
- Read in full: Ahmadi lecture notes (5 pp., secondary).
- Read in part:
  - Rumsey & Vatsa 1993, pp. 1–4 of 16;
  - Griffin & Fu 2020, pp. 1–6 and 14–17 of 17;
  - Johnson 1989, pp. 193–198 (slides, no equations).
- Abstract or record only: Galbraith 1977, Huang & Bradshaw 1995, Granville 1989, Johnson & Coakley 1990, Conley & Leonard 1994.
- Not obtainable:
  - The primary texts of Johnson–King 1985 and Galbraith 1977 (paywalled; the only route found needed a login).
  - Johnstone, Coleman & Spalart 2010: eprint returned 403.
  - core.ac.uk and DTIC: 403.

**Still unread:**
- Galbraith 1977 itself (its constants and whether τ⁺ is capped);
- Galbraith PhD thesis (Cambridge 1976);
- Patel 1973 (Aero. Q. 24);
- Glowacki & Chi 1972;
- Granville 1989;
- Huang & Bradshaw 1995;
- Johnson & Coakley 1990;
- Johnstone et al. 2010.

**Sources**
- Rumsey, C. L. & Vatsa, V. N. 1993, AIAA 93-0192: https://ntrs.nasa.gov/citations/20040129592
- Griffin, K. P. & Fu, L. 2020, arXiv:2010.04097: https://arxiv.org/abs/2010.04097 (later published in Phys. Rev. Fluids 6, 064608, 2021; unverified)
- Galbraith, Sjolander & Head 1977, Aero. Q. 28, 97–110: doi 10.1017/S0001925900008003
- Johnson & King 1985, AIAA J. 23, 1684–1692: doi 10.2514/3.9152 (doi unverified)
- Johnson & Coakley 1990, AIAA J. 28(11), 2000–2003: doi 10.2514/3.10513
- Johnson 1989, NASA CP-10038: https://ntrs.nasa.gov/citations/19910001537
- Granville 1989, J. Fluids Eng. 111, 94 (doi 10.1115/1.3243605, unverified)
- Huang & Bradshaw 1995, AIAA J. 33, 624: doi 10.2514/3.12624
- Ahmadi, G., ME639 lecture notes "Eddy Viscosity Models", Clarkson University (no year): https://sites.clarkson.edu/gahmadi/wp-content/uploads/sites/28/2019/12/31_EddyViscosityModels.pdf
- Conley & Leonard 1994, NASA TM-106772: https://ntrs.nasa.gov/citations/19950008193

**Papers to register**
```
| Griffin2020 | Griffin, K. P. & Fu, L. (2020). A new ODE-based turbulence wall model accounting for pressure gradient and Reynolds number effects. arXiv:2010.04097 (PRF 6, 064608, 2021; unverified) | https://arxiv.org/abs/2010.04097 | prior_art (R61 wall): pp. 1-6, 14-17 read | open arXiv (upload) |
| Granville1989 | Granville, P. S. (1989). A modified van Driest formula for the mixing length of turbulent boundary layers in pressure gradients. J. Fluids Eng. 111, 94 | doi? (10.1115/1.3243605 unverified) | prior_art (R61 wall): secondary only (Griffin & Fu) | wanted |
| HuangBradshaw1995 | Huang, P. G. & Bradshaw, P. (1995). Law of the wall for turbulent flows in pressure gradients. AIAA J. 33(4), 624-632 | 10.2514/3.12624 | prior_art (R61 wall): abstract only | wanted |
| JohnsonCoakley1990 | Johnson, D. A. & Coakley, T. J. (1990). Improvements to a nonequilibrium algebraic turbulence model. AIAA J. 28(11), 2000-2003 | 10.2514/3.10513 | prior_art (R61 wall): secondary (Rumsey & Vatsa) | wanted |
| Ahmadi_EVM | Ahmadi, G. Eddy viscosity models, ME639 lecture notes, Clarkson University | https://sites.clarkson.edu/gahmadi/wp-content/uploads/sites/28/2019/12/31_EddyViscosityModels.pdf | prior_art (R61): read (Cebeci-Smith N form) | open |
| Nallasamy1985 | Nallasamy, M. (1985). A critical evaluation of various turbulence models as applied to internal fluid flows. NASA TP-2474 | https://ntrs.nasa.gov/citations/19850017446 | prior_art (R61): cover pages only | open NTRS |
| Conley1994 | Conley, J. M. & Leonard, B. P. (1994). A modified mixing length turbulence model for zero and adverse pressure gradients. NASA TM-106772 | https://ntrs.nasa.gov/citations/19950008193 | prior_art (R61 wall): record only | open NTRS |
```
- Update Johnson1985: secondary via RumseyVatsa1993 eqs. 8–15 (u_m = √τ_max, A⁺ = 15).
- Update Galbraith1977: secondary via Griffin2020 App. A (ℓ = ℓ_P√(τ/τ_w)).
- Update RumseyVatsa1993: add "(R61 wall)" to its use column.

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Galbraith, Sjolander & Head 1977 Aero. Q. 28 (l = kappa*y*D*sqrt(tau/tau_w), local linear stress; via Griffin & Fu 2020) with Xu & Xu 2026 (general stress-ratio power, per-flow constants) and Cebeci-Smith local-stress damping
difference: wall part none beyond constants (p 0.639 not 0.5, cap at 1, local-stress damping, radius factor); whole rule adds the entrainment-edge free-shear length and one constant set across wall and free shear, not found
would_change: Galbraith 1977 full text showing a fitted exponent near 0.64 or a cap (wall part toward N0); an algebraic model with one constant set scored on wall and free-shear flows (whole rule to N1)
```

**Ratings**
- **Whole rule:** N2, medium confidence. This is the same as the earlier AFTER rating; there is no BEFORE rating to compare with.
  - Depth "standard" and read_in_full 3 are cumulative with the earlier pass (Xu & Xu, Labarre, Luchini). This pass read no primary source in full.
- **Wall part:** N1, published in another form, medium confidence.
  - The earlier report rated only the damping at N1 and named Galbraith 1977 as the source that would lower the wall part.
  - The overlap is equivalent after rearrangement. The constants differ, so it is not N0.
  - Confidence is medium because Galbraith was seen only through a secondary source.
- **Johnson–King:** no change to the rating. Its velocity scale is the per-station maximum stress, not the local stress.