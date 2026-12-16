## Prior-art report: "the Principle" (Result 115), stage AFTER, main 2c0a897 (stored verbatim)

I read the rule text in `reports/Turbulent momentum transport findings.md` §"The principle", the two earlier R61 reports in `reports/turbmom_ops/prior_art_reports/` (`result61_rule.md` and `result61_wall_followup.md`), and novelty.md. I had no shell, so I did not confirm the commit hash.

**Has the rule, as a whole, been published?** I found no such publication. Every factor has a published counterpart, but I did not find them combined, with one constant set, scored across wall flows, boundary layers and free shear flows.

**Which parts are published, and in what form:**
- **κy·(1−e^(−y⁺/A)):** van Driest. I checked the form on Conley & Leonard 1994 (κ 0.4, A⁺ 26), which is a secondary source. The 1956 primary paper is unverified.
- **Damping with √τ inside it:** Cebeci–Smith pressure-gradient damping (earlier report). Its N form is evaluated at y⁺ 11.8, not at the local y.
- **τ^p on the length:**
  - Galbraith, Sjolander & Head 1977 use ℓ = κyD·√(τ/τ_w) with the local stress. I saw this only through Griffin & Fu 2020; the primary is paywalled and still unread.
  - Xu & Xu 2026 use (1−y/δ)^p with constants fitted per flow (read earlier).
  - The p = ½ attribution to Pirozzoli and Galbraith is still secondary only (Bi 2026, arXiv:2604.26225).
- **Harmonic two-surface distance d₁d₂/(d₁+d₂):** this is new to this pass. It is published in geophysical closures:
  - Mellor–Yamada (1982) / POM / HYCOM use the wall-proximity length L⁻¹ = (η−z)⁻¹ + (H−z)⁻¹, the harmonic sum of the distances to the surface and the bottom. I read this in the HYCOM MY-2.5 note in full.
  - Mellor (2002, JPO) gives the channel form 1/L = 1/z + 1/(2h−z) "following Wolfshtein (1970)". I saw this in a search snippet only (unverified).
  - The difference: there, L sits inside a wall-proximity function W of a q²l transport model. It is not the algebraic mixing length itself.
  - Blackadar 1962 combines κz harmonically with an asymptotic length (unverified, from memory).
  - Sun 2023 (Acta Mech. Sin. 39, 322066) gives a two-wall Prandtl–van Driest length for channel flow. I saw the abstract only, so its form is unknown.
  - Buleev 1963 (a directional-integral length for rod bundles): I found no open text, only a pointer to the Carajilescov 1975 MIT thesis.
- **Splitting the flow at the zero-stress surface:** this is classical annulus practice. Rehme 1974 (JFM 64; abstract) shows that zero stress and maximum velocity do not coincide.
- **Turbulent edge defined at a velocity-difference level, with one free-shear constant:** Rudy & Bushnell 1973 (read, pp. 67–87).
  - They use δ = 1.425(y.95−y.05) ≈ y.99−y.01 for shear layers, and 2·1.2(y.95−y_cl) for jets and wakes.
  - They use l/δ = 0.07 for all planar flows and 0.05 for all axisymmetric flows, with l constant across the layer.
  - This differs from the Principle, whose length goes to zero at the edges with the harmonic shape and has no planar/axisymmetric switch.
- **The laminar stress under the same forcing as the τ input:** not found. In parallel flows it equals the exact stress that Galbraith uses. For boundary layers I found no use of it.
- **The (r/R)^q curvature factor:** not found (also not found in the earlier passes).

**Known failures and criticisms:**
- Rudy & Bushnell: the mixing length fails for supersonic shear layers, and l/δ really runs from 0.07 to 0.05 along a jet core.
- Conley & Leonard: their APG mixing length needed a separate parameter set per pressure gradient, "essentially three separate models".
- Griffin & Fu: Galbraith's √τ raises the log intercept in adverse pressure gradient, which is the wrong direction.
- Nituch et al. 1978 criticise Cebeci–Smith in strong adverse pressure gradient.

**Untried, as far as found (medium confidence):**
- the harmonic two-surface length used directly as an algebraic mixing length, with turbulent edges counted as surfaces;
- laminar-stress forcing as the τ input;
- one algebraic constant set scored across walls, boundary layers and free shear.

**Gaps still open:**
- Galbraith 1977, Johnson & King 1985, Pirozzoli 2014 and Wolfshtein 1970 primaries: paywalled or not found.
- Nikuradse's mixing-length polynomial: still unverified. Nikuradse 1932 (VDI-Forschungsheft 356) was not opened.
- NTRS scans (Nallasamy TP-2474) had no text layer.

**Sources:**
- Rudy & Bushnell 1973, NASA SP-321, pp. 67–: https://ntrs.nasa.gov/citations/19730019426
- HYCOM MY-2.5 note: https://www.hycom.org/attachments/067_my.pdf
- Mellor & Yamada 1982, Rev. Geophys. Space Phys. 20, 851–875
- Conley & Leonard 1994, NASA TM-106772 (pp. 1–4 read): https://ntrs.nasa.gov/citations/19950008193
- Sun 2023, doi 10.1007/s10409-022-22066-x
- Rehme 1974, JFM 64
- Labarre et al. 2025: arXiv:2501.03706

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 4
nearest: Galbraith, Sjolander & Head 1977 (kappa*y*D*sqrt(tau/tau_w)) with Mellor-Yamada 1982 harmonic two-surface L and Rudy & Bushnell 1973 velocity-level edge widths
difference: harmonic two-surface distance used as the algebraic length with turbulent edges as surfaces, laminar-forcing tau, (r/R)^q, one constant set across walls, boundary layers and free shear; not found
would_change: an algebraic model using 1/l = 1/(kappa d1)+1/(kappa d2) with a stress-ratio power scored with one constant set on wall and free-shear flows (to N1); Galbraith 1977 full text with p near 0.64 (wall part toward N0)
```
read_in_full counts the earlier pass (Xu & Xu, Labarre, Luchini) plus Rudy & Bushnell. Their text pages 67–87 were read; the figures were not.

**Ratings by part:** wall part N1 (Galbraith, constants differ); two-surface distance N1 in form (Mellor–Yamada), different role; free-shear edge length N2; τ from the laminar forcing N2; cross-family scoring N2. The whole-rule rating is unchanged from the R61 AFTER rating (N2). There is no BEFORE rating to compare with.

**Coordinator note (2026-12-16, after this report; not part of the verbatim report).** Sun 2023 was read in full: the CC-BY preprint v3, doi 10.20944/preprints202201.0240.v3, supplied by the owner to Drive. For plane Poiseuille flow it uses ℓ = κy(1 − y/2h)·[1 − e^(−y/A)]·[1 − e^(−(2h−y)/A)], with κ = 0.4 and A⁺ = 26 (eqs. 3–12). Since d₁ + d₂ = 2h in a channel, κy(1 − y/2h) = κd₁d₂/(d₁+d₂) exactly. So in a channel the Principle's harmonic two-surface length is already published, as the "parabolic" mixing length.
- Sun credits it to Pomeau & Le Berre 2021 (EPJ Plus 136, 1114, plane Poiseuille).
- He also traces it to Prandtl 1925 (pipe, ℓ ∝ [(a−r)(a+r)]^{6/7}) and to Schlichting & Gersten eq. 17.71 (Couette limits).
- Sun applies van Driest damping from both walls as a product.
- He tests channel flow only, with no τ factor, no free shear and no boundary layer.

For walls the harmonic two-surface part therefore moves to N0–N1 in form. The parts still not found are: turbulent edges counted as surfaces, τ from the laminar forcing, (r/R)^q, and one constant set across families. Pomeau & Le Berre 2021 ("Turbulence in a wedge: the case of the mixing layer", Phys. Rev. Fluids 6, 074603) applies a geometric mixing length to a free mixing layer and must be checked before any novelty claim for the free-shear part. A prior-art AFTER re-check has been requested.

**Correction (2026-12-16).** The component audit ([novelty_audit_principle.md](novelty_audit_principle.md)) found that the scored channel and pipe rows do not use the two-wall harmonic distance; they use kappa D y tau^p (r/R)^q. The note above, that the Principle's channel length "is already published" as Sun's parabola, applies to the harmonic form only, not to the channel row.
