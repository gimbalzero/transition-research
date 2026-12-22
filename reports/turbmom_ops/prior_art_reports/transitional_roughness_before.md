# Prior art, stage BEFORE: transitional roughness as a wall shift (version 2, rough walls), 2026-12-22

**Limits.** I had no shell. `rough_wall.md`, `D90_derivation.md` and `ks_uncertainty.md` are not in the checkout and I could not read commit 1169670, so this rates the idea as your prompt states it. I opened none of the excluded files. Some source pages showed DNS or experimental velocity shifts; none are repeated here.

**Already known?** The parts are.

**1. Afzal.** The friction form, as transcribed by Genic & Jacimovic 2019 (eq. 17, their ref. Afzal 2007):
`1/sqrt(lambda) = -2 log10[2.51/(Re sqrt(lambda)) + (ks/D)/3.7 * exp(-j*5.66/((ks/D) Re sqrt(lambda)))]`
- j = 11 fits the "inflectional" data; j = 0 is Colebrook.
- My rearrangement: `DeltaU+ = ln(1 + chi k+ exp(-2j/k+))/kappa`, chi = 0.305. **The transcribed exponent is -22/k+, not -11/k+.** Check Afzal's own variable before freezing j.
- chi depends on the smooth intercept B. For 8.5 asymptotically, chi = exp[kappa(B-8.5)].
- Not verified: what exactly j was fitted to (Nikuradse sand and honed pipe is my inference), and Afzal's j for other surfaces.

**2. Sand relations.** Ligrani & Moffat, as recited by Durbin & Yin 2026 (eq. 2, a fit to Nikuradse):
- `DeltaU+ = xi [ln(k+)/kappa + B - 8.5]`
- `xi = sin[(pi/2) ln(k+/ks) / ln(90/ks)]`, for ks < k+ < 90
- ks solves `ln(ks)/kappa + B - 8.5 = 0`; zero below it, fully rough above 90.
- A variant with fixed lower limit 2.25, `sin[0.4258(ln k+ - 0.811)]`, is from memory (unverified).
- The original was not read; its sphere-bed fit differs from the sand fit.
- Also in use: Colebrook/Grigson `ln(1+gamma k+)/kappa` and the Nikuradse data fit.

**3. k+ -> 0.**
- Virtual-origin theory (Luchini 1991, 1996; Jimenez 1994, as summarised by Ibrahim et al.) gives `DeltaU+` proportional to `lx+ - lz+` for small l+. For equal protrusion heights the linear term therefore vanishes. That last step is my inference; I found no explicit statement for random isotropic roughness.
- Bradshaw 2000 argues quadratic, from Oseen drag on sparse elements. It is an argument, not a proof.
- Colebrook is linear.
- Chung et al. 2021: irregular engineered surfaces mostly show Nikuradse-like sharp onset, and Bradshaw's argument is at odds with that used for riblets. They also report that low-slope surfaces approach Colebrook and high-slope ones Nikuradse.
- My observation: `exp(-j/k+)` has no power term of any order at zero. "No linear term" therefore does not select it over a k+^2 form.

**4. Wall-distance shift.**
- Rotta 1962 and Cebeci & Chang 1978: `l = kappa(y+Dy){1 - exp[-(y+ + Dy+)/A+]}`, `Dy+ = 0.9[sqrt(k+) - k+ exp(-k+/6)]` (lecture notes).
- That Dy+ turns negative below k+ = 4.535 (my arithmetic). The notes' stated validity limit looks garbled.
- Spalart-Allmaras rough (Aupoix & Spalart 2003): `d + 0.03 ks`, plus a chi term and wall condition.
- Aupoix (ETMM10) builds wall conditions from any chosen DeltaU+(ks+).

**Criticism of the idea's premise.** ks is defined by the fully rough limit. Jimenez 2004 and Chung 2021 state that transitional behaviour differs by surface and that ks alone does not fix it. "ks means equivalent sand, so use sand's j everywhere" conflicts with this.

**5. Simulations (set-up and size only)**

| Study | Set-up | Re_tau | Size | Data |
|---|---|---|---|---|
| Ma, Alame & Mahesh, arXiv:1907.10716 | channel, one wall, random near-Gaussian (Flack 2019 scans) | 400, 600 | ks+ = 6.4, 9.6 | none seen |
| Abderrahaman-Elena et al. 2019, arXiv:1808.10825 | channel, cube posts, four layouts | about 185 | k+ 6-36; collocated ks+ 9.6-57 | paper only; Table 1 shows results |
| Chan et al. 2015, 10.1017/jfm.2015.172 | pipe, 3-D sinusoid | 180, 360, 540 | semi-amplitude h+ 2-80, wavelength+ 18-565; no ks per case | [accepted copy](https://minerva-access.unimelb.edu.au/server/api/core/bitstreams/443cf17e-8e42-5fb5-9dab-d8ff6e128298/content) |
| Busse, Thakkar & Sandham 2017 | channel, grit-blasted (and graphite) | 90-720 | ks not seen | 10.5525/gla.researchdata.356 |
| Thakkar et al. 2017 | channel, 17 irregular surfaces | one value (180, unverified) | ks not seen | 10.5258/SOTON/392562 |
| Jelly & Busse 2018, 10.1017/jfm.2018.541 | channel, peaks-only and pits-only, skewness +-1.6 | 395 (unverified) | ks not seen | none listed |

Datasets were not downloaded or checked. `papers.md` suggests the project already uses some Thakkar and Busse data, so check which surfaces are still blind.

**Untried (low confidence).** I did not find Afzal's relation used as a wall-distance shift in a mixing-length model.

**Sources** (none of the primary papers read in full)
- Partly read:
  - [Jimenez 2004](https://torroja.dmt.upm.es/pubs/2004/Jimenez_ARFM04.pdf)
  - [Chung et al. 2021](https://www.usna.edu/NAOE/_files/documents/Faculty/schultz/papers_updated2025/Chung,_Hutchins,_Schultz___Flack_ARFM_2021.pdf)
  - [Genic & Jacimovic 2019](https://doi.org/10.1051/itmconf/20192902001)
  - [Durbin & Yin 2026](https://arxiv.org/pdf/2603.22737)
  - [Ibrahim et al.](https://arxiv.org/pdf/2006.16118)
  - [Aupoix](https://torroja.dmt.upm.es/congresos/ETMM10/1-Aupoix.pdf)
  - Ma, Abderrahaman-Elena and Chan, as above
- Lecture notes section read: [Tulapurkara](https://archive.nptel.ac.in/content/storage2/courses/101106060/mod05lec40.pdf)
- Page read: [NASA TMR Spalart-Allmaras](https://tmbwg.github.io/turbmodels/spalart.html)
- Abstract or record only: Busse 2017, Thakkar 2017, Jelly 2018
- Cited elsewhere only:
  - Afzal 2007, J. Fluids Eng. 129:1255 (also Afzal & Seena 2007, 129:80; Afzal et al. 2013, 10.1016/j.jher.2011.08.002)
  - Ligrani & Moffat 1986, JFM 162:69
  - Bradshaw 2000, Phys. Fluids 12:1611
  - Rotta 1962; Cebeci & Chang 1978; Luchini

**Add to papers.md**
- Jimenez2004, ARFM 36:173
- Chung2021, ARFM 53:439
- Genic2019, ITM Web Conf. 29:02001
- Afzal2007 (wanted)
- Ligrani1986 (wanted)
- Bradshaw2000 (wanted)
- Ibrahim2021, arXiv:2006.16118
- AbderrahamanElena2019, arXiv:1808.10825
- Ma2020, arXiv:1907.10716
- Aupoix (ETMM10)

Durbin & Yin is already listed as Yin2026.

NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Cebeci & Chang 1978 wall-distance shift in a mixing length, with Afzal 2007 transitional relation
difference: Afzal-type curve with one sand j for all surfaces, used as the shift; nearest work not excluded
would_change: an Afzal or later paper using this relation as a mixing-length origin shift would lower it to N1

Other parts: the fully rough 8.5 shift is N0; the Afzal functional form is N0 (its exponent constant needs checking); "no linear term" for isotropic surfaces is N1.
