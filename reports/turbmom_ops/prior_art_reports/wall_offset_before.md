# Prior art BEFORE: the smooth-wall log-law intercept B with no fitted and no measured number

Stored verbatim from the prior-art checker, 2026-12-16, commit a033e89.

PRIOR-ART REPORT, stage BEFORE. Idea: smooth-wall log-law intercept B (or A⁺, or the sublayer thickness) with no fitted and no measured number. Commit a033e89. I had no shell, so I could not confirm the checkout. I read: requirements.md; backlog facts 56-58; sketches/baumert_closure.md; the Baumert log (B = 2.61); and prior_art_reports d79 and d78_after.

**Already known? Not as stated.** No source I found derives B with no fitted and no measured constant. Several sources try, and each either fits B, takes it from data, or gets it wrong.

**Question 1, by source**
- **Baumert** (2009; 2012 arXiv:1203.5042, Physica Scripta T155, 2013). The 2012 text was read in full through an HTML extraction. Both fluids are "inviscid", and he says the theory "applies exclusively to… high-Reynolds number flows". The wall enters only as an adiabatic flux condition at z = z₀, "the viscous sublayer". The log law is U = (u_f/κ) ln(z/z₀) with no additive constant. There is no treatment of smooth walls or viscosity and no announced follow-up. arXiv:1107.5305 (abstract only) also has none.
- **Gioia, Guttenberg, Goldenfeld & Chakraborty (PRL 105, 184501, 2010; arXiv:0909.2714)**, HTML read in full.
  - They derive the mean profile from the spectrum. κ = 0.42 is an input. β_d = 1 and β_e = 4 are chosen ("O(1)" from spectrum fits).
  - With no dissipative range (β_d = 0) they get B = (−1 + ln 4κ)/κ = −1.15 and no buffer layer.
  - With β_d = 1 the viscous layer is ỹ_v = 3.9, and B is given only as a figure against β_d.
  - **Flag:** this is exactly D78's closed form (e). The D78 AFTER report said it was "not found", so sub-rating (e) should drop to N0/N1.
- **Malkus 1956** (abstract, via D78): the intercept comes out smaller than observed.
- **Sublayer-instability and Stokes-layer models**
  - Sternberg 1962 (abstract): takes the mean flow from experiment.
  - Trinh 2010 (arXiv:1001.2353, abstract only): a Stokes-layer wall layer that claims to fix "the numerical coefficient" of the log law; its inputs are not verified.
  - 11.6 is only where u⁺ = y⁺ meets the log law (arXiv:1001.1582), not a derived critical Re.
- **RNG.** Yakhot & Orszag 1986 give κ = 0.372 (abstract). The wall interpolation of Yakhot, Khait & Orszag (1993) carries a constant C (formula seen through arXiv:2104.09054; value not found).
- **Symmetry methods.** Oberlack: from memory, B stays an integration constant (unverified). She, Chen & Hussain 2017: layer thicknesses identified from DNS (abstract; the 9.7/41 values are unverified).
- **RNL, from Bretheim et al. (arXiv:1412.2299, HTML read):**
  - Without band-limiting, Constantinou et al. get κ = 0.71, B = 11.1 at Re_τ 350, and κ = 0.77, B = 14.0 at Re_τ 950.
  - Band-limited RNL reaches κ 0.41, B 5.0, but the retained wavenumber "had to be determined empirically" against a C_f correlation.
- **L'vov et al.** (nlin/0506058; PRL 2008, arXiv:0705.4592; HTML read):
  - The intercept is "taken from [18]" (C ≈ 6.13).
  - The viscous parameters a = 1 and ã = 10.67 are fitted to the DNS profile.
  - ℓ_buf⁺ ≈ 49 is fitted, and ℓ_buf⁺ is what sets B.
- **Luchini 2017 and Monkewitz:** fit B (4.48 in Luchini's later work, secondary source).
- **Lundgren:** not obtained.
- **Exact coherent states and the minimal flow unit:** no source of B found (Jiménez-Moin box size empirical; from memory, unverified).
- **Garaud & Ogilvie 2005** (JFM 530; arXiv:astro-ph/0503223; §§2-3 read). A Reynolds-stress closure with L = y. B "cannot be deduced from the asymptotic analysis". B depends approximately linearly on √C_ν, and C_ν = 12.48 is fitted to B = 6.15.
- **Context only.** DNS gets B with no constants. Wall-resolved LES with the dynamic model (Germano et al. 1991, abstract) gives correct near-wall asymptotics with a coefficient set by the flow, but it resolves the buffer layer rather than closing it.

**Question 2: exact near-wall limit**
- **Wilcox 1992** (NTRS, read pp. 1-6 of about 7).
  - With no viscous terms, k ∝ yⁿ with n = ½[1 + (1 + 24β*/β)^½], which gives 3.23.
  - k ∝ y² and ε/k → 2ν/y² need β*/β → 1/3 as Re_T → 0. He imposes this through Re_T blending functions.
  - R_β = 8 and R_k = 6 are chosen from the DNS sublayer. "There is a unique value of R_ω that yields a constant in the law of the wall of 5.0", so R_ω = 2.7 is fitted to B.
- **Speziale, Abid & Anderson 1990/1992** (ICASE 90-46, pp. 4-12 read).
  - The exact ω equation contains a viscous cross-diffusion term (2ν/K)∇K·∇ω, and C_ω2 = C′_ω2 − 1. Exact balance gives K ∝ y², ω → 2ν/y².
  - The model still needs f₂ with A₂ = 4.9 (from DNS wall values), f_μ from Myong-Kasagi (3.45, 70; fitted), C_ε2 = 1.83, and σ = 1.36 from κ = 0.4.
  - No B value is stated. The u⁺ profile was judged "well within the range of the experimental data".
- **Durbin 1991** ("…without 'damping functions'", TCFD 3): C_L and C_η are calibrated (from memory, unverified).
- **Kalitzin et al. 2005; Peng, Davidson & Holmberg 1997:** not read.
- I found no two-equation model that imposes the exact limit with no damping function and no fitted number, and I found no B reported for one.

**Question 3: B as a function of the coefficients**
- I found no closed form.
- Published B values are numerical:
  - Yin 2026 (arXiv:2603.22737, HTML read): B = 5.122 for the 1988 constants with ω₀(0) = 0, and 5.252 with a stress-based wall condition.
  - Wilcox 1992: B is tuned through R_ω.
  - Garaud-Ogilvie: a contour map of B against (√C_ν, C₂/C₁).
- That a finite wall value of ω lowers B is Wilcox's roughness boundary condition (from memory, unverified).
- Wilcox 1988 and the 2006 book (the sublayer analysis, and whether σ* was chosen for B) were not read.

**Question 4: what is untried, as far as I found (medium confidence)**
- A closure whose viscous near-wall coefficients all come from the exact limits (the SAA cross-diffusion, β*/β → 1/3, molecular coefficients equal to 1), with no damping constant, solved for B.
- In particular, a viscous extension of Baumert's π-closure.
- Any Reynolds-stress-transport or spectral derivation of B with no chosen O(1) number.

**Known criticisms:** every attempt that sets the inner-layer number from theory alone misses badly: Malkus is too small, Gioia gives −1.15, full RNL gives 11-14.

**Not obtained; these would change the rating:**
- Malkus 1956, 10.1017/S0022112056000342
- Wilcox 1988, AIAA J 26(11) 1299, 10.2514/3.10041 (DOI unverified)
- Wilcox, Turbulence Modeling for CFD, ch. 4
- Yakhot & Orszag 1986, 10.1007/BF01061452
- Yakhot, Khait & Orszag 1993, JFE 115 (DOI not found)
- Kalitzin et al. 2005, 10.1016/j.jcp.2004.10.018
- Durbin 1991, 10.1007/BF00271513
- Lundgren 2007, Phys. Fluids 19 (DOI not found)

**Sources read** (direct = I read the pages; HTML = read in full through an HTML extraction tool):
- Direct: Wilcox 1992 NTRS 19930018243; SAA ICASE 90-46 NTRS 19900016954; Garaud & Ogilvie arXiv:astro-ph/0503223.
- HTML: Baumert arXiv:1203.5042; Gioia arXiv:0909.2714; Bretheim arXiv:1412.2299; L'vov et al. nlin/0506058 and 0705.4592; Yin arXiv:2603.22737.
- Abstracts or snippets only: everything else.

**Papers to register**
```
| Gioia2010 | Gioia, G., Guttenberg, N., Goldenfeld, N. & Chakraborty, P. (2010). Spectral theory of the turbulent mean-velocity profile. Phys. Rev. Lett. 105, 184501 | arXiv:0909.2714 | prior_art (B before): preprint read in full; B=(ln4κ-1)/κ at β_d=0 | open |
| Wilcox1992 | Wilcox, D. C. (1992). The remarkable ability of turbulence model equations to describe transition. 5th Symp. Num. Phys. Aspects Aerodyn. Flows | https://ntrs.nasa.gov/citations/19930018243 | prior_art (B before): read; R_ω fitted to B=5.0 | open NTRS (upload) |
| SpezialeAbidAnderson1992 | Speziale, C. G., Abid, R. & Anderson, E. C. (1992). Critical evaluation of two-equation models for near-wall turbulence. AIAA J. 30(2), 324-331; ICASE 90-46 | 10.2514/3.10922 ; https://ntrs.nasa.gov/citations/19900016954 | prior_art (B before): pp. 4-12 read | open NTRS (upload) |
| GaraudOgilvie2005 | Garaud, P. & Ogilvie, G. I. (2005). A model for the nonlinear dynamics of turbulent shear flows. J. Fluid Mech. 530 | 10.1017/S002211200500368X ; arXiv:astro-ph/0503223 | prior_art (B before): §§2-3 read; C_ν fitted to B | open |
| Bretheim2015 | (update) Bretheim, Meneveau & Gayme | arXiv:1412.2299 | prior_art (B before): read; full RNL κ 0.71-0.77, B 11-14 | open |
| LvovPomyalov2005 | L'vov, V. S., Pomyalov, A., Procaccia, I. & Zilitinkevich, S. S. (2005). Phenomenology of wall bounded Newtonian turbulence. arXiv:nlin/0506058 | arXiv:nlin/0506058 | prior_art (B before): read | open |
| LvovProcacciaRudenko2008 | L'vov, V. S., Procaccia, I. & Rudenko, O. (2008). Universal model of finite Reynolds number turbulent flow in channels and pipes. PRL 100, 054504 | arXiv:0705.4592 | prior_art (B before): read | open |
| Yin2026 | Yin, Z. (2026). Modification of the k-ω₀ model for roughness. arXiv:2603.22737 | arXiv:2603.22737 | prior_art (B before): read; B=5.122 | open |
| Trinh2010 | Trinh, K. T. (2010). A theoretical closure for turbulent flows near walls. arXiv:1001.2353 | arXiv:1001.2353 | prior_art (B before): abstract only | open |
| Sternberg1962 | Sternberg, J. (1962). A theory for the viscous sublayer of a turbulent flow. J. Fluid Mech. 13 | 10.1017/S002211206200066X | abstract only | wanted |
| Germano1991 | Germano, Piomelli, Moin & Cabot (1991). A dynamic subgrid-scale eddy viscosity model. Phys. Fluids A 3, 1760 | 10.1063/1.857955 | abstract only | wanted |
| Durbin1991TCFD | Durbin, P. A. (1991). Near-wall turbulence closure modeling without "damping functions". TCFD 3, 1-13 | 10.1007/BF00271513 | not read | wanted |
| Kalitzin2005 | Kalitzin, Medic, Iaccarino & Durbin (2005). Near-wall behavior of RANS turbulence models and implications for wall functions. JCP 204, 265-291 | 10.1016/j.jcp.2004.10.018 | not read | wanted |
| Baumert2012 | (update) read in full via HTML; Physica Scripta T155 (2013) | arXiv:1203.5042 | | open |
```

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Wilcox 1992 (exact k~y², β*/β→1/3, R_ω fitted to B=5.0) with Speziale-Abid-Anderson 1992 (exact viscous cross-diffusion, damping fitted); Gioia et al. 2010 (constant-light spectral B = −1.15)
difference: B from a closure whose every near-wall coefficient is an exact limit or set by the flow, with no damping constant; nearest work not excluded
would_change: Wilcox 2006 book ch. 4 / Wilcox 1988, or Kalitzin 2005, showing B from exact-limit coefficients with none fitted -> N1; Malkus 1956 full text -> N1 for the marginality variant
```
Rating by part:
- The aim and the exact limits are published: Wilcox 1992 and SAA give the limits, and both fit B.
- The Gioia closed form is N0 for D78(e).
- A viscous extension of Baumert's closure: none published (N2).
