# Prior art (BEFORE): APG outer mixing length from the momentum balance, commit 1aef370

Stored verbatim.

PRIOR ART, BEFORE: an outer (wake-region) APG mixing length derived from the mean momentum balance, with no fitted β function and no new constant (commit 1aef370, working-tree read)

**Already known?** Mostly. Premise (c) is published, and in mixing-length form it is equivalent to Mellor's 1966 effective-viscosity hypothesis. I read that hypothesis in Herring & Mellor 1968, NASA CR-1144, pp. 1–9:
- ν_e = U δ*_k·Φ(X), with X = κy√(τ/ρ)/(Uδ*_k), Φ = X in the overlap and Φ = K = 0.016 in the outer layer (eq. 11a, Fig. 2a). Other constants: κ = 0.41, σ = 6.9.
- All constants come from constant-pressure data. No β function is used.
- τ is the local total stress, so ν_e = min(κy√τ, K U_e δ*).
- Using ν = ℓ√τ, this is ℓ = min(κy, K U_e δ*/√τ). That rewrite is my own algebra; I did not find it printed.
- Claimed results: equilibrium layers over −0.5 < β < ∞ (Mellor & Gibson 1966, abstract: the Clauser profiles and Stratford's near-separating profile are "predicted quite well"), and separation points in decelerating non-equilibrium flows.

**Per premise:**
- **(a) Total-stress shape.**
  - Bi, Chen & She 2023 (arXiv:2311.15217, read via the fetch tool, first 100k of 120k characters). Stress length ℓ₁₂ = √(−uv)/S, with ℓ₁₂ = λδ(1−rⁿ).
  - In that paper λ₁₂ ≈ 0.1 − 0.026[3β/(2+3β)]^{2/3} and n is a PG-dependent integer between about 4 and 15; both are fitted.
  - Their τ⁺ model takes P₀⁺ from the data (P₀⁺ ≈ 1.5β, from Skåre–Krogstad). It is not derived from the momentum equation.
  - It reduces to ZPG at β = 0.
  - Sekimoto, Kitsios, Atkinson & Soria 2019 (arXiv:1912.05143, read in full) take u* = √(u_τ² + u_P*²·y/δ_s) from the integrated parallel-flow momentum balance. Their "shear thickness" δ_s is the peak of the premultiplied Corrsin parameter, with δ_s/δ₁ = 4.9, 3.3, 1.6 at β = 0, 1, 39. The Corrsin length L_c ≈ 0.1δ_s for 0.3 < y/δ_s < 1 at all β, slightly lower at strong APG. They give no closure.
  - Wei & Knopp 2023 (JFM 958 A9) use outer length δ_e − y_m, with y_m the location of maximum −uv. Abstract only.
  - Perry & Schofield 1973 use a velocity scale from τ_max. From secondary sources; the constants are unverified.
- **(b) δ* or the Rotta–Clauser Δ.** This is the Clauser, Mellor–Gibson and Cebeci–Smith outer scale (Cebeci–Smith α = 0.0168 is unverified here). Sekimoto 2019 state that δ₁ "cannot be used as a consistent characteristic length" across β, and that δ99 fails above β ≈ 7 (citing Vinuesa).
- **(c)** As above.
- **(d) Zagarola–Smits scaling.** Maciel et al. 2018 (abstract only): the ZS scales track the outer force balance under all defect conditions. Pozuelo 2022 (snippet only): the ZS defect profile collapses best. No ZS-scaled mixing length or eddy-viscosity closure was found.

**Known failures:**
- Herring & Mellor report a lower limit Uδ*/ν > 700, errors with streamwise curvature, and a constant Φ that is wrong near the outer edge.
- Johnson & King 1985 multiply the Clauser outer viscosity by σ(x) < 1 under a rising APG (read in an earlier check).
- In Coleman, Rumsey & Spalart 2018, Baldwin–Lomax separates too early, and freezing the DNS ν_t gives poor C_f (earlier check).
- Bi–Chen–She state that their form holds for equilibrium flows only. It fails for a sudden strong APG, and their β = 9 case at Re_τ ≈ 330 falls off the trend.

**Tested on the named datasets?**
- Bi–Chen–She: Bobke, Pozuelo, Lee, Lee–Sung, Skåre–Krogstad.
- Bi 2026: those datasets plus Kitsios β = 39.
- Sekimoto: Kitsios β = 0, 1, 39 (scaling only).
- Not found: any test of the Mellor or Clauser form on modern DNS (Coleman 2018, Rkein 2023, Gungor/Maciel). This is a shallow search; medium-low confidence.

**Untried (medium-low confidence):**
- an outer length with no fitted β function, scored against Bobke, Kitsios and Coleman stresses;
- (a), (b) or (d) inside a harmonic-mean wall-distance length with a τ^p factor;
- the Mellor form against non-equilibrium DNS.

Note for the caller: requirements.md line 57 lists "a geometric outer length in pressure gradient (D40, D41)" as ruled out. (b) and (d) are integral thicknesses, not geometric lengths; whether that exclusion covers them is for the judge.

**Sources**
- Herring & Mellor 1968, NASA CR-1144: https://ntrs.nasa.gov/citations/19680025624 (pp. 1–9 read)
- Mellor & Gibson 1966, JFM 24, 225 (abstract only); Mellor 1966, JFM 24, 255 (abstract only)
- Sekimoto et al. 2019: https://arxiv.org/abs/1912.05143 (full)
- Bi, Chen & She 2023: https://arxiv.org/abs/2311.15217
- Bi 2026: https://arxiv.org/pdf/2604.26225 (earlier check)
- Wei & Knopp 2023, JFM 958 A9: https://elib.dlr.de/194437 (abstract only; the Cambridge PDF host is outside the allowed network)
- Maciel et al. 2018, JFM 844 (abstract only); Perry & Schofield 1973 (secondary sources only)

**Papers to register**
| HerringMellor1968 | Herring, H. J. & Mellor, G. L. (1968). A method of calculating compressible turbulent boundary layers. NASA CR-1144 | https://ntrs.nasa.gov/citations/19680025624 | prior_art (outer APG length BEFORE): pp. 1–9 read, eq. 11a, K = 0.016 | open NTRS (upload) |
| MellorGibson1966 | Mellor, G. L. & Gibson, D. M. (1966). Equilibrium turbulent boundary layers. J. Fluid Mech. 24, 225 | doi? | prior_art (outer APG length BEFORE): abstract only | wanted |
| Mellor1966 | Mellor, G. L. (1966). The effects of pressure gradients on turbulent flow near a smooth wall. J. Fluid Mech. 24, 255 | doi? | same; abstract only | wanted |
| Sekimoto2019 | Sekimoto, A., Kitsios, V., Atkinson, C. & Soria, J. (2019). Outer scaling of self-similar APG TBLs. arXiv | arXiv:1912.05143 | same; read in full | open |
| BiChenShe2023 | Bi, W.-T., Chen, J. & She, Z.-S. (2023). Quantifying equilibrium pressure-gradient TBLs via a symmetry approach. arXiv | arXiv:2311.15217 | same; λ₁₂(β) eq. 22 | open |
| WeiKnopp2023 | Wei, T. & Knopp, T. (2023). Outer scaling of the mean momentum equation for TBLs under APG. JFM 958, A9 | https://elib.dlr.de/194437 | same; abstract only | ? |

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Mellor 1966 / Mellor & Gibson 1966 (via Herring & Mellor 1968): nu_e = min(kappa*y*sqrt(tau), 0.016*U_e*delta*), ZPG constants only, no beta function, applied -0.5<beta<inf
difference: rewritten as a mixing length inside the Principle's harmonic, tau^p and damping form; premises (a) and (d) as closures without fitted beta functions were not found (N2 for those parts)
would_change: a published mixing-length closure built on the total-stress shape or ZS scale with no fitted beta (toward N0); evidence that Mellor's Phi needs beta-dependent K (toward N2)
```

Central claim N1. Parts: (a) N2, (b) N1, (c) N1, (d) N2. No earlier BEFORE rating for this item exists in novelty.md.

**Coordinator note (2026-12-16, after this report; not part of the verbatim report).** The full Bi 2026 PDF (arXiv:2604.26225, 25 pages) is now in the owner's Drive and was read through the conclusion. In the wake region (eqs. 10–13) it uses ℓ_m = λδ, constant across the wall-normal direction, with λ = λ₀ − (λ₀ − λ∞)f(G). Here G = δ(∂P/∂x)/τ_max, rewritten as G = [¾β/(1+¾β)]·[(2+3β)/(3β)]^{2/3} using τ⁺_max = 1 + ¾β. The constants are λ₀ = κ/4 = 0.1125 (κ = 0.45) and λ∞ = 0.074, and f = √G is "determined by fitting empirical data". So a published outer mixing length already takes its pressure-gradient dependence from the maximum total stress, but through a fitted f. That moves part (a) toward N1 for "an outer length set by τ_max". An outer length derived with no fitted function of β is still not found. Bi reports that the model over-predicts λ at finite Re in the strongest case (K39, β = 39, Re_θ = 10⁴).
