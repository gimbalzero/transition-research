# Literature leads: neg_apg_outer_length (2026-12-11, at d86fbba)

**Status: shallow search, leads only.** Produced by a fast, cheaper agent in about a minute; no paper was read in full and most numbers are from memory or search snippets. Nothing here may be cited as what a paper says until the paper has been read. The papers it names are not yet in the register for that reason.

Prior-art report: outer mixing length / eddy viscosity vs adverse pressure gradient (APG). Commit d86fbba. Search depth: shallow (5 web calls). No paper was read in full. Items marked "unverified" are from memory.

**Already known?**
- Partly. Several groups report that APG changes the outer length and eddy-viscosity scaling. I did not find a published number for l/δ99 versus pressure gradient. Your 0.062–0.073 against 0.074–0.090 appears to be new as a number, but my search was shallow (see "What is untried").
- Shu & Xu (arXiv:2508.07663v2, preprint; read via WebFetch, first 100k of 111k characters) fit a five-parameter mixing-length model (k, a, m, b, n) with Van Driest damping, adapted from Cantwell (2019). They report that the outer λ*/Re*_τ levels off at about 0.08, linked to k·b ≈ 0.08. This is scaled with a new APG-adjusted friction velocity, not with δ99. Their optimal k is 0.451.
- Bi (2026, Phys. Rev. Fluids, doi 10.1103/89yz-2l6f; arXiv:2604.26225) proposes a multilayer mixing-length profile for equilibrium APG layers. Abstract-level only, via a search summary: it gives a critical Clauser β_c ≈ 6.2, above which the log layer contracts into a half-power (Stratford/Townsend) layer. The data span Reθ = 1250–50980 and β = 0–39, with the Kármán constant kept invariant.

**Published form and constants**
- Clauser–Cebeci–Smith outer eddy viscosity: ν_t = α·U_e·δ*, with α ≈ 0.0168 (unverified, from memory). It is tied to δ*, not δ99. It is a zero-pressure-gradient calibration with an intermittency factor.
- Zagarola–Smits scale: U_ZS = U_e·δ*/δ99. Maciel et al. (2018, JFM 844, 535; abstract level) compare four outer velocity scales. They report that the outer force balance in APG layers is tracked by three parameters when expressed in ZS scales, and that other scales do not achieve this. The validity of each scale is stated in terms of the shape factor.
- Shu & Xu take u_β = u_τ√(1+β) from the von Kármán momentum integral, with δ_β = ν/u_β. They report that outer profiles collapse better under it. They also add a history term γ = (ν/u_β)(dβ/dx). The Maciel parameter β_ZS is mentioned in the text, but they cite Maciel as 2006, which is probably an error (unverified).
- Bradshaw (1967), a1 = τ/(ρk) ≈ 0.15 (unverified), underlies the Johnson–King model. Johnson & King (1985, AIAA J.) is a non-equilibrium eddy-viscosity model built to handle history in APG and separation. I could not confirm its constants by search.
- Stratford and Townsend give the half-power law (y^½) near separation, from a linear total shear stress with Prandtl mixing length. Bi's summary says the half-power region replaces the log layer at strong APG.

**Known failures and criticisms**
- Algebraic models cannot represent history, so they do not predict separation reliably (Georgia Tech algebraic-models page, secondary). Johnson–King does well on 2-D separated airfoil cases but puts shocks too far forward in transonic attached flows (NASA comparison, secondary).
- Shu & Xu report that the Subrahmanyam et al. (2022) channel-based velocity model fails in APG, because its fitted parameters must be refitted at each station.
- Competing view (arXiv:2601.18087, search summary only): the classical log law does not fit moderate APG. The authors derive a log–linear law from total-shear balance with a rescaled eddy viscosity.
- History (Bobke et al. 2017): an APG layer with the same local β but a different upstream history has different profiles, so local β alone does not order cases. Content from memory and register entry, unverified.

**What is untried (medium confidence)**
- No source found that tabulates l/δ99 against pressure gradient. Authors who looked at the outer length used other length scales: the position of maximum stress (Wei & Knopp 2023, shear-layer scaling, summary only), δ*, or the δ_β = ν/u_β length of Shu & Xu. Your finding that a δ99-only cap fails is consistent with Maciel's finding that ZS scaling orders cases. It is also consistent with Shu & Xu's finding that the outer constant (≈0.08) is ordered by a modified Re_τ, not by δ99 alone.
- I did not find, and did not search for, East & Sawyer, Galbraith & Head, Skåre & Krogstad or Bradshaw 1967 mixing-length values. All their numbers are unverified.

**Sources**
- Maciel, Wei, Gungor & Simens (2018), JFM 844, 535: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/outer-scales-and-parameters-of-adversepressuregradient-turbulent-boundary-layers/5939D4BA31F19DB3FACD775B301737EF (abstract only)
- Shu & Xu (2025), arXiv:2508.07663: https://arxiv.org/html/2508.07663v2 (mostly read)
- Bi (2026), Phys. Rev. Fluids: https://journals.aps.org/prfluids/abstract/10.1103/89yz-2l6f and https://arxiv.org/pdf/2604.26225 (summary only)
- https://arxiv.org/pdf/2601.18087 (summary only)
- https://arxiv.org/pdf/2210.06813 (fetch failed; not read)

**Papers to register** (5-column format; PDFs "?")
| Maciel2018 (update) | Maciel, Y., Wei, T., Gungor, A. G. & Simens, M. P. (2018). Outer scales and parameters of adverse-pressure-gradient turbulent boundary layers. J. Fluid Mech. 844, 535–585 | 10.1017/jfm.2018.216 (unverified) | R82; D40/D41 prior art (ZS outer scales) | ? |
| Shu2025 | Shu, Z. & Xu, C. (2025). Mean velocity profiles and total shear stress profiles in adverse-pressure-gradient turbulent boundary layers considering history effect. arXiv preprint | arXiv:2508.07663 | D40/D41 prior art (outer λ/Re*_τ ≈ 0.08; u_β scaling) | ? |
| Bi2026 | Bi (2026). Multilayer mixing-length scaling for equilibrium APG turbulent boundary layers. Phys. Rev. Fluids (author initials not checked) | 10.1103/89yz-2l6f ; arXiv:2604.26225 | D40/D41 prior art (β_c ≈ 6.2, half-power layer) | ? |
| JohnsonKing1985 | Johnson, D. A. & King, L. S. (1985). A mathematically simple turbulence closure model for attached and separated turbulent boundary layers. AIAA J. 23 | doi? | D40/D41 prior art (non-equilibrium eddy viscosity) | ? |
| Bradshaw1967 | Bradshaw, P., Ferriss, D. H. & Atwell, N. P. (1967). Calculation of boundary-layer development using the turbulent energy equation. J. Fluid Mech. 28, 593 (unverified) | doi? | D40/D41 prior art (a1 ≈ 0.15, unverified) | ? |
