## Prior-art report: nonlocal-C-SL (stage BEFORE, idea)

The idea is a relaxation of the peak stress ratio -uv_max/ΔU² toward the mixing-layer value c_ml, as one curve f(ζ) with ζ = ∫dx/δ_ω, for every separation geometry. I did not find it published. Its parts are published, and two of the cited sources report the stress approaching its peak in a way that does not match the item's monotone rise from below.

**Already known?**
- **Distance to self-preservation.** A free shear layer needs a long development distance and depends on its initial state. Bradshaw 1966 puts it at about 1000 θ₀ of the separating boundary layer (abstract, checked). Bell & Mehta 1990 found that peak Reynolds stresses "behave very differently in the near-field" for tripped and untripped layers, but reach about the same constant levels far downstream (abstract, secondhand). Plesniak et al. 1992 report near-field peak stresses that differ by up to 100% (snippet, unverified). So even in the plane layer, the approach to c_ml depends on the initial conditions.
- **Separated layers in mixing-layer variables (ΔU, δ_ω).** This is standard practice: Jovic 1996, Castro & Haque 1987, Dandois et al. 2007, Wu, Meneveau & Mittal 2019 (C_δω = 0.16) and Stella et al. 2017/2018.
- **Relaxation of the maximum stress toward an equilibrium value.** This is the Johnson-King 1985 half-equation model, written in Rumsey & Vatsa 1993, eqs. 13-15:
  - an ODE for -u'v'_m, driven by the difference (-u'v'_m,eq)^½ − (-u'v'_m)^½, with a1 = 0.25;
  - the length L_m = 0.4 y_m for y_m/δ ≤ 0.225, and 0.09δ above that;
  - a diffusion term D_m.
  
  It is a wall boundary-layer model, and its equilibrium value comes from an equilibrium eddy viscosity, not from a mixing-layer constant. Olsen & Coakley 2001 is a lag on the eddy viscosity (abstract only). Our ledger already rules out "a streamline lag of the stress" of the forms examined.

**In what form (values)**
- **Plane mixing layer:** |u'v'|max/ΔU² ≈ 0.011, citing Bell & Mehta 1990 and Rogers & Moser 1994. This is from a search snippet of Gupta et al. 2026, unverified.
- **Step DNS (Le & Moin 1995, Re_h = 5100):** -u'v'_max ≈ 0.011 U₀² at x/h ≈ 5, just before reattachment, then it decays (p. 134, read). My reading of their Fig. 5.64: near its plateau by x/h ≈ 1-2.
- **Stella et al. 2018 (two ramps):** δ_ω/h ≈ γ_S x* + β δ_e/h, with γ_S = 1.1 ± 0.07 and β ≈ 0.21. The footprint of the incoming layer persists over L_G ~ δ_e, and statistics of the turbulent/non-turbulent interface collapse against x/δ_e. Both points bear on how ζ is counted from separation.

**Known failures and counterexamples**
- **Jovic 1996** (step, Re_h = 37 000; profiles in ΔU and Λ similarity coordinates): "Initially, the normalized stresses decrease from the initial high values"; the stresses "fail to recover to those of the self-similar profiles of Bell and Mehta (1990)"; and there is an "overshoot of the stresses (for x > 6h)". The approach is non-monotone, from above and then overshooting, which is not a rise from below. Jovic flags hot-wire uncertainty of ±18% in -uv where turbulence intensity exceeds 30% (0 < x < 7h).
- **Castro & Haque 1987:** stresses "well above plane-layer values", and similarity "not a useful concept" (abstract; this concerns normal stresses mainly).
- **Chandrsuda & Bradshaw 1981:** a steep drop in -uv near reattachment.
- **Simpson 1996:** turbulence intensity 5-10% above the plane mixing layer.
- **Schatzman & Thomas 2017:** embedded-shear-layer scaling collapses the stress in adverse-pressure-gradient layers, but a later LES finds large deviations near the stress peaks (snippet).

**What is untried**
I found no plot or correlation of -uv_max/ΔU² against x/δ_ω or ∫dx/δ_ω across step, hump, crest and flat-plate bubbles, and no stated universal development curve for separated layers. Confidence is medium-low because the search was shallow. Not read: Dandois 2007, Mollicone et al., Eaton & Johnston 1981, the full text of Castro & Haque, and the hump LES papers.

**Sources** (read = read by me)
- Jovic, S. 1996, NASA TM-110384 — read pp. 1-12. https://ntrs.nasa.gov/citations/19960047497
- Simpson, R. L. 1996, Prog. Aerosp. Sci. 32, 457-521 — read pp. 470-480. https://archive.aoe.vt.edu/simpson/aoe6154/Prog%20AeroSci_%20AspectsOfTBLSeparation.pdf
- Le, H. & Moin, P. 1995, Stanford TF-58 — read pp. v, 122-134. https://web.stanford.edu/group/tfsa/TF_reports/TF-058_Le.pdf
- Stella, F., Mazellier, N. & Kourta, A. 2018, arXiv:1811.05025 — read pp. 1-16.
- Rumsey, C. L. & Vatsa, V. N. 1993, AIAA 93-0192 — read pp. 1-4; partly illegible. https://ntrs.nasa.gov/citations/20040129592
- Abstract or snippet only: Bradshaw 1966; Castro & Haque 1987; Chandrsuda & Bradshaw 1981; Bell & Mehta 1990; Wu, Meneveau & Mittal 2019; Schatzman & Thomas 2017; Morris & Foss 2003; Olsen & Coakley 2001; Gupta et al. 2026.

**Papers to register**
```
| Jovic1996 | Jovic, S. (1996). An experimental study of a separated/reattached flow behind a backward-facing step, Re_h = 37,000. NASA TM-110384 | https://ntrs.nasa.gov/citations/19960047497 | prior_art (nonlocal-C-SL): pp. 1-12 read | open NTRS (upload) |
| Simpson1996 | Simpson, R. L. (1996). Aspects of turbulent boundary-layer separation. Prog. Aerospace Sci. 32, 457-521 | https://archive.aoe.vt.edu/simpson/aoe6154/Prog%20AeroSci_%20AspectsOfTBLSeparation.pdf | prior_art (nonlocal-C-SL): pp. 470-480 read | author-hosted (check before upload) |
| LeMoin1995 | Le, H. & Moin, P. (1995). Direct numerical simulation of turbulent flow over a backward-facing step. Stanford Report TF-58 | https://web.stanford.edu/group/tfsa/TF_reports/TF-058_Le.pdf | prior_art (nonlocal-C-SL): pp. v, 122-134 read | open (upload) |
| Stella2018 | Stella, F., Mazellier, N. & Kourta, A. (2018). On scaling of mass entrainment in separated shear layers: the footprint of the incoming boundary layer. arXiv:1811.05025 | https://arxiv.org/abs/1811.05025 | prior_art (nonlocal-C-SL): pp. 1-16 read | open arXiv |
| Stella2017 | Stella, F., Mazellier, N. & Kourta, A. (2017). Scaling of separated shear layers: an investigation of mass entrainment. J. Fluid Mech. details? | PII S0022112017004554 | prior_art (nonlocal-C-SL): cited only | wanted |
| RumseyVatsa1993 | Rumsey, C. L. & Vatsa, V. N. (1993). A comparison of the predictive capabilities of several turbulence models using upwind and central-difference computer codes. AIAA 93-0192 | https://ntrs.nasa.gov/citations/20040129592 | prior_art (nonlocal-C-SL): Johnson-King eqs. 13-15, pp. 1-4 read | open NTRS (upload) |
| CastroHaque1987 | Castro, I. P. & Haque, A. (1987). The structure of a turbulent shear layer bounding a separation region. J. Fluid Mech. 179, 439-468 | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/structure-of-a-turbulent-shear-layer-bounding-a-separation-region/3CABDF4B7B3D2D624B5E1ECDD96668D1 | prior_art (nonlocal-C-SL): abstract only | wanted |
| Chandrsuda1981 | Chandrsuda, C. & Bradshaw, P. (1981). Turbulence structure of a reattaching mixing layer. J. Fluid Mech. 110, 171-194 | doi? | prior_art (nonlocal-C-SL): abstract only | wanted |
| BellMehta1990 | Bell, J. H. & Mehta, R. D. (1990). Development of a two-stream mixing layer from tripped and untripped boundary layers. AIAA J. 28(12), 2034- (pages unverified) | doi? | prior_art (nonlocal-C-SL): abstract only | wanted |
| Wu2019 | Wu, W., Meneveau, C. & Mittal, R. (2019). Spatio-temporal dynamics of turbulent separation bubbles. J. Fluid Mech. 883, A45 | https://arxiv.org/abs/1908.10473 | prior_art (nonlocal-C-SL): partial read via fetch | open arXiv |
| SchatzmanThomas2017 | Schatzman, D. M. & Thomas, F. O. (2017). An experimental investigation of an unsteady adverse pressure gradient turbulent boundary layer: embedded shear layer scaling. J. Fluid Mech. 815, 592-642 | doi? | prior_art (nonlocal-C-SL): abstract only | wanted |
| MorrisFoss2003 | Morris, S. C. & Foss, J. F. (2003). Turbulent boundary layer to single-stream shear layer: the transition region. J. Fluid Mech. 494, 187-221 | 10.1017/S0022112003006049 | prior_art (nonlocal-C-SL): abstract only | wanted |
| OlsenCoakley2001 | Olsen, M. E. & Coakley, T. J. (2001). The lag model, a turbulence model for non-equilibrium flows. AIAA 2001-2564 (title unverified) | doi? | prior_art (nonlocal-C-SL): abstract only | wanted |
| Gupta2026 | Gupta, D., Kumar, V., Larsson, J. & Bewley, G. P. (2026). Effects of mean flow skew on turbulent shear layers. Part II. arXiv:2606.13596 | https://arxiv.org/abs/2606.13596 | prior_art (nonlocal-C-SL): snippet only (c_ml ≈ 0.011) | open arXiv |
```
Update the existing Bradshaw1966 row: J. Fluid Mech. 26, 225-236; abstract read.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Jovic 1996 NASA TM-110384 (step layer in ΔU/δ_ω similarity coordinates, development and overshoot) with Bradshaw 1966 (development ~1000 θ0) and Johnson-King 1985 (max-stress relaxation ODE)
difference: one curve -uv_max/ΔU² = f(∫dx/δ_ω) claimed across step, hump, crest and flat-plate separations; nearest work not excluded
would_change: a source plotting -uv_max/ΔU² of several separated flows against x/δ_ω or ∫dx/δ_ω (check Dandois et al. 2007, Castro & Haque 1987 full text, Mollicone et al. 2018) would lower it to N1; a standard-depth search finding none would leave it at N2
```
The central claim is rated N2. By part:
- The relaxation toward an equilibrium maximum stress is N1 to Johnson-King.
- Normalising separated layers by ΔU and δ_ω is N0 (standard practice).
- On the shape the item expects (a monotone approach from below), the literature differs: Jovic 1996 reports high initial values and then an overshoot, and Castro & Haque 1987 report stresses above plane-layer levels. That difference should be tested, not assumed.