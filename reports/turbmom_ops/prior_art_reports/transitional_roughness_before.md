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

**Follow-up: set-up facts only**

**1. Abderrahaman-Elena et al. (arXiv:1808.10825 v1), collocated cubes**

| Case | k+ | ks+ | Re_tau |
|---|---|---|---|
| C06 | 6.0 | 9.6 | 183.9 |
| C09 | 8.8 | 14.1 | 180.8 |
| C12 | 11.7 | 18.7 | 180.0 |
| C15 | 14.4 | 23.1 | 178.7 |
| C18 | 17.4 | 27.8 | 179.0 |
| C24 | 22.5 | 36.0 | 174.5 |
| C36 | 35.7 | 57.2 | 186.7 |

- **ks:** the preprint does not say how it was found or from which cases. All rows have ks/k = 1.60 (my arithmetic).
- **Walls:** both rough.
- **Zero plane:** the virtual origin of the mean profile, a depth lU below the crests, where the profile extrapolates to zero. Re_tau = u_tau(delta + lU)/nu, with delta measured from the crests and u_tau from the total stress extrapolated to that height.
- **DeltaU+:** rough minus smooth U+ at the same height H+ from that origin, far enough out to be logarithmic. H+ is not specified.
- **Mean profiles of the cases:** neither figure nor table.
- Table 1 and Figs. 1, 17-19 show results.

**2. Ma, Alame & Mahesh (arXiv:1907.10716 v2)**

- **ks:** "obtained from experiment" (Flack et al. 2019). The fitting procedure is not given in pages 1-15.
- **u_tau:** Re_tau uses the average, from the imposed pressure gradient (both walls). The wall for ks+ is not stated. My inference is the average, since 6.4/400 = 9.6/600.
- **Walls:** bottom rough, top smooth.
- **Zero plane:** arithmetic mean roughness height y0; delta = (Ly - y0)/2.
- **DeltaU+:** smooth minus rough mean velocity in wall units in the log layer. The rough-wall u_tau scaling is my reading of the profile section.
- **Surface:** scanned tiles from Flack et al. 2019, made with the power-law-spectrum, random-phase method discussed by Barros et al. 2017. I saw no statement that it is one of Barros's specimens.
- **Friction or bulk velocity reported:** yes.

**3. Durbin & Yin 2026, eq. 2** (natural log, r+ is sand roughness)
```
DeltaU+ = 0                                  r+ < r_smooth
DeltaU+ = xi (8.5 - B - log(r+)/kappa)       90 > r+ > r_smooth
DeltaU+ = 8.5 - B - log(r+)/kappa            r+ > 90
xi = sin[ (pi/2) log(r+/r_smooth) / log(90/r_smooth) ]
(eq. 3)  8.5 - B - log(r_smooth)/kappa = 0
```
- Words: "were suggested by Ligrani and Moffat as a fit to the Nikuradse data".
- They add that eq. (3) "is for uniform, sand grains", and that the transitional correlation can depend on geometry.
- No Ligrani & Moffat equation number is cited.

**Rating:** unchanged (N2, shallow). `read_in_full` becomes 1 (the Abderrahaman-Elena preprint).


**Transitional width (stage: before).** Flack 2019/2020 contains the third source's surface (matched by its statistics). Keep those papers, and the wind-shade figures that use them, closed if it stays blind.

**1. What sets the width.** I found no closed width law.
- **Uniformity:** mixed sizes lengthen it; 2.5% larger grains sufficed (Colebrook & White, via Jimenez).
- **Slope (ES):** low ES tends to Colebrook-like gradual, high ES to Nikuradse-like (Chung).
- **Skewness:** strong positive skew delays onset and makes it abrupt (Flack 2020).
- **Height:** onset follows peak-to-trough kt+, about 9-10 on painted and sanded surfaces, not across all classes (Flack 2012).
- **Aspect ratio:** it changes the upper critical Reynolds number (Bandyopadhyay, abstract via search).
- **Viscous share:** in the wind-shade model, gradual surfaces lose viscous drag share more slowly.

**2. Geometry-only drag balance.** Yes: Meneveau, Hutchins & Chung 2024.
- `Uk+ = [W_L + 0.5 cf(Re_k) Fv]^(-1/2)`
- `cf = 0.0288 Re_k^(-1/5) (1 + 577 Re_k^(-6/5))^(2/3)`
- `Fv = <Fsh> + (1-<Fsh>)[1 + (zk+/10)^2]^(-1/2)`
- W_L is a sheltered potential-flow pressure integral. zk = 3 kp' (kp' is the 8th-moment positive height); shading angle 10 degrees.
- DeltaU+ follows from a smooth-profile fit at zk+ (their eq. 6.30).
- On 104 surfaces, ks correlation is 0.77 and mean log10 error 0.16. The set includes Flack 2020 and cube surfaces, so it is not blind.
- The transitional curves are illustrations; the authors say consistency with data is undetermined.

**3. Nikuradse's sand.**
- 0.8 +- 0.02 mm (Genic); a search snippet says 0.78 and 0.82 mm sieves. I did not read the primary text or check other grain sizes.
- Colebrook's explanation: equal grains become active together.
- Gioia & Chakraborty: the dip comes from the dissipative range of the eddy spectrum acting on one roughness scale. Qualitative agreement only.
- Thakkar et al. 2018 (abstract via search) obtain inflectional behaviour with an irregular surface, so one size may not be necessary.

**4. Irregular surfaces.**

| Method | Inputs | Claimed accuracy |
|---|---|---|
| Thakkar 2017 | frontal solidity, Sk, krms, streamwise correlation length; one Re_tau only | figure not retrieved |
| Shi et al. 2024 (Re_tau 500, 1018 surfaces) | krms, ESx, ESz, Sk (SVR and others) | negative skew, transitional: linear about 25% error, neural network about 11% |
| Flack fits (fully rough ks only) | Sk>0: 2.48 krms(1+Sk)^2.24; Sk=0: 2.11 krms; Sk<0: 2.73 krms(2+Sk)^-0.45 | ES also needed for wavy surfaces |

I found no validated method for the whole transitional curve from statistics.

**Sources**

| Source | How read |
|---|---|
| [Flack, Schultz & Rose 2012](https://www.usna.edu/NAOE/_files/documents/Faculty/schultz/Flack,%20Schultz,%20Rose%20-%20Onset%20of%20Roughness,%202012.pdf) | full |
| [Gioia & Chakraborty 2006](https://www.oist.jp/sites/default/files/img/pages/units/fm/chakraborty-pinaki-pubs/gioia_Chakraborty_pipes_prl06.pdf) | full |
| [Flack, Schultz & Barros 2020](https://oist.repo.nii.ac.jp/record/1571) | body |
| [Meneveau et al.](https://arxiv.org/abs/2406.05062) | most |
| [Shi et al.](https://arxiv.org/html/2405.09256) | tool summary |
| Jimenez 2004, Chung 2021, Genic 2019 | parts |
| Thakkar 2017/2018, Bandyopadhyay 1987 | search summaries |

**papers.md rows** (Thakkar, Flack 2020 and Shi already listed)
- `| Flack2012 | Flack, K. A., Schultz, M. P. & Rose, W. B. (2012). The onset of roughness effects in the transitionally rough regime. Int. J. Heat Fluid Flow 35, 160-167 | 10.1016/j.ijheatfluidflow.2012.02.003 | prior_art (rough width) | open |`
- `| Gioia2006 | Gioia, G. & Chakraborty, P. (2006). Turbulent friction in rough pipes and the energy spectrum of the phenomenological theory. Phys. Rev. Lett. 96, 044502 | 10.1103/PhysRevLett.96.044502 | prior_art (rough width) | open |`
- `| Meneveau2024 | Meneveau, C., Hutchins, N. & Chung, D. (2024). The wind-shade roughness model for turbulent wall-bounded flows. J. Fluid Mech. 1001, A3 | arXiv:2406.05062 | prior_art (rough width) | open |`
- `| Bandyopadhyay1987 | Bandyopadhyay, P. R. (1987). Rough-wall turbulent boundary layers in the transition regime. J. Fluid Mech. 180, 231-266 | doi? | prior_art (not read) | wanted |`

NOVELTY
stage: before
rating: N0
confidence: high
depth: standard
read_in_full: 3
nearest: Jimenez 2004 and Chung et al. 2021, ks alone does not fix transitional behaviour across surfaces
difference: none (the particular cube-array instance was not found stated)
would_change: nothing likely for the general claim; a narrower claim tying cube width to a named geometric law would need its own rating



---

**Rough/smooth search: no source confirmed to meet every requirement.** "Not found" means not found at shallow depth. Rows seen in the F5 benchmark: Nikuradse, Forooghi/Yang 2022, Thakkar, Busse, MacDonald, Chan. No candidate below is among them by name.

| Source | Set-up, k_s, stresses | Access; read | Verdict |
|---|---|---|---|
| Flack, Schultz & Rose 2012 | Water channel, H=10 mm, AR 8, one 220-grit sandpaper wall; Re_H 5800-64000. k_s=206 um from Schultz & Myers 2003 boundary layer (k_s/h=0.041, h=H/2). k_s+ ≥60 at top Re (my smooth-wall-scale arithmetic); above 90 unconfirmed. Pressure drop only; smooth-wall stress assumed from smooth runs | [author copy](https://www.usna.edu/NAOE/_files/documents/Faculty/schultz/Flack,%20Schultz,%20Rose%20-%20Onset%20of%20Roughness,%202012.pdf); pp.1-4 | Independent k_s, but no two-wall split |
| Hanjalić & Launder 1972 | One rough, one smooth; element size, AR, Re, method, k_s origin not read | Paywalled; landing page | Get the paper |
| Burattini et al. 2008 | Experiment+DNS, square bars k/h=0.1, pitch 4k; rough-side Re_tau 300-1100. k_s, AR, stress method not found | Paywalled (repository returned 403); abstract page | k_s independence unshown |
| Orlandi, Antonia & Leonardi 2010 | DNS, one rough wall, k/h=0.2, low Re; no independent k_s | [open](https://people.eng.unimelb.edu.au/imarusic/proceedings/17/058_Paper.pdf); pp.1-2 | Fails |
| Kjellström & Hedberg 1966 | Annulus, rough inner, smooth outer | Not read | Unchecked |
| Flack & Schultz 2023 | Both walls rough | Open; set-up pages | Excluded |
| Zhang & Che 2010 | Grooves; no independent k_s | Open; pp.1-2 | Excluded |

Warburton & Pirie and Kays & Leung: not found (I recall Kays & Leung being smooth; unverified).

**Blindness:** a search summary showed me a stress-ratio figure for Hanjalić & Launder, and pages I opened showed friction/roughness-function plots. None is repeated here.

**papers.md rows**

| Flack2012 | Flack, K.A., Schultz, M.P. & Rose, W.B. (2012). The onset of roughness effects in the transitionally rough regime. Int. J. Heat Fluid Flow 35, 160-167 | 10.1016/j.ijheatfluidflow.2012.02.003 | rough/smooth search | wanted |
| SchultzMyers2003 | Schultz, M.P. & Myers, A. (2003). Comparison of three roughness function determination methods. Exp. Fluids 35, 372-379 | 10.1007/s00348-003-0686-x | k_s source; not read | wanted |
| Burattini2008 | Burattini, P., Leonardi, S., Orlandi, P. & Antonia, R.A. (2008). Comparison between experiments and direct numerical simulations in a channel flow with roughness on one wall. J. Fluid Mech. 600, 403-426 | 10.1017/S0022112008000657 | search | wanted |
| Kjellstrom1966 | Kjellström, B. & Hedberg, S. (1966). On shear stress distributions for flow in smooth or partially rough annuli. AB Atomenergi AE-243 | no URL | search; not read | wanted |

Hanjalic1972 is already registered; add title "Fully developed asymmetric flow in a plane channel", pages 301-335.



---

**Best lead: KfK 2885. No k_s independent of the run was confirmed for any source.**

| Source | Set-up | Stress on each wall | k_s / h+ | Verdict |
|---|---|---|---|---|
| [KfK 2885, Meyer & Vogel 1979](https://publikationen.bibliothek.kit.edu/270013991/3812013) (open; setup pages) | Air, flat channel, one ribbed wall (rectangular or trapezoidal), other smooth; p=90 mm, p/h=10.71, h/(wall spacing) 0.04-0.14; Re 1e5-5e5 | Smooth: Preston tube. Rough: dp/dx balance and direct rib force | R from this run; no outside source found. h+ above 300 (my estimate) | Both walls measured |
| [AE-243, 1966](https://www.osti.gov/etdeweb/servlets/purl/20949487) (open; setup pages) | Annulus, smooth tube 130.05 mm; rod root 29.0 mm, smooth and two finned; Re about 1.6e5-4e5 | dp/dx plus hot-wire zero-shear radius; authors caution on hot-wire accuracy | None independent; h+ not found | Weaker |
| [AE-271, 1967](https://www.osti.gov/etdeweb/servlets/purl/20949452) (open; setup pages) | Same tube diameter, 55/58 mm rods, 24 roughnesses | Pressure drop, Hall split | Annulus-derived; rods differ from AE-243 | Not a match |
| TRG 539(W), Cowin, Wilkie et al. 1963 | Rectangular channel, rectangular fins on one **or both** walls (per AE-271's table) | Not read | Symmetric run could give independent k_s | **Get this** |
| [KfK 3026, Meyer 1980](https://publikationen.bibliothek.kit.edu/270014944/3812122) | Rectangular channel, 3-D roughness | Not read | Not read | Check |

Not found online: Wilkie 1967, Lawn & Hamlin, TRG 539(W). Maubach and Dalle Donne reports were not opened. I found no register row for Wilkie or Meyer; "Meyer 1979" may be KfK 2885 (unverified).

**Blindness:** AE-243's summary, conclusions and a results table, and KfK 2885's abstract and results pages, show values. I saw some; none is repeated.

**papers.md**
- | Meyer1979 | Meyer, L. & Vogel, L. (1979). The velocity distribution and pressure loss at artificial roughnesses with sharp and rounded edges. KfK 2885 | KIT link | rough/smooth search | open |
- | KjellstromLarsson1967 | Kjellström, B. & Larsson, A.E. (1967). Improvement of reactor fuel element heat transfer by surface roughness. AE-271 | OSTI link | search | open |
- | Cowin1963 | Cowin, M., Wilkie, D. et al. (1963). Friction factor measurements in a rectangular channel with artificially roughened walls. TRG 539(W) | no URL | search | wanted |
- Kjellstrom1966: add the OSTI link, status open.



---

PRIOR-ART REPORT  stage=BEFORE  item=rough wall at the zero plane, and balance inside the element layer

**(1) The wall is Rotta's length shift with the origin relabelled** (my algebra, not a quoted statement). With Y = distance from the zero plane, U(δ)=0 and unchanged l_s(Y), set Y = y+δ. This is a no-slip wall at y with length l_s(y+δ), apart from O(δ/h) in total stress. Hence ΔU+ = U+_smooth(δ+), with δ+ = k_s+/30 (κ=0.41: δ=k_s/32.6). Rotta, and Cebeci & Chang (1978), differ only in choosing δ+(k_s+) from rough data (unverified: Δy+ = 0.9[√k+ − k+ exp(−k+/6)]). The fully rough form is the classical z0 = k_s/30.

Failure, from my rough arithmetic rather than a source or solver: B_s=8.5 returns only asymptotically. ΔU+ is about 2 against Nikuradse's 7 at k_s+=70, about 8.5 against 10.5 at 300, and they meet near 1000.

Nearest read (pp.1-6): Jia, Andreotti & Claudin 2023, l = κ(z+d/30){1−exp[−u*(z+d/3)/(25ν)]}. Their damping shift d/3, unlike d/30, was calibrated on rough-wall profiles.

**(2) This is the discrete element method** (Finson; Christoph & Pletcher; Taylor, Coleman & Hodge 1985: unread).
- Altland et al. 2023 (pp.1-5 read), rough channels: C0=1, sheltering a0=0.4, damped mixing length tapered inside the layer, k-ε above 1.3k_max, dispersive stress from a network trained on DNS. They say curve-fitted C_D limits earlier models to similar morphologies, and mixing length breaks down deep in the layer.
- Kuwata, Suga & Kawaguchi 2018 (pp.2-6 read), second-moment: drag constants 71 and 0.79, calibrated on rough cases, including transitional hemispheres.
- Sand, grit or cubes through the whole transitional range with nothing fitted to roughness data: **not found**.

```
NOVELTY (1) zero-plane wall
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 0
nearest: Rotta 1962 length shift (unread); Jia et al. 2023
difference: constant shift k_s/30 with damping shifted equally
would_change: that exact shift printed for this use -> N0
```
```
NOVELTY (2) balance inside the layer
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 0
nearest: discrete element method (Taylor et al. 1985; Altland et al. 2023)
difference: none in form; a no-roughness-fit version is at most N2, nearest work not excluded
would_change: a transitional-range sand or cube prediction with no rough-data constant -> that version N0
```

**Also read** (pp.1-6): Aupoix, ETMM10, on k-ω SST roughness corrections, https://torroja.dmt.upm.es/congresos/ETMM10/1-Aupoix.pdf

**papers.md lines** (first three URLs):
- Jia, Andreotti, Claudin 2023, arXiv:2311.01746, https://arxiv.org/pdf/2311.01746
- Altland et al. 2023, J. Turbomach. 145:101004, https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/92759/files/2023/11/Altland-S.-2023-Applications-of-a-Distribution-Element-Roughness-Model-to-Additively-Manufactured-Internal-Cooling-Channels-Journal-of-Turbomachinery-vol.14510-pp.-101004.pdf
- Kuwata, Suga, Kawaguchi 2018, THMT-9, https://omu.repo.nii.ac.jp/record/12010/files/2020000236.pdf
- Taylor, Coleman, Hodge 1985, J. Fluids Eng. 107:251 (not read)

No repository files changed.


Note (coordinator): the "Failure" sentence above describes a fixed shift k_s/30, not D90 revision 2, which solves for the shift at each k_s+ ([judge](../judge/D90r1_derivation.md), last part). Not to be quoted against it.


---

PRIOR-ART REPORT  stage=BEFORE  item=Nikuradse's pipe diameter

**The text does not say.** TM 1292 p.6 (read at first hand): "The diameters of the pipe were determined from the weight of the water which could be contained in the pipe with closed ends and from the length of the pipe." This precedes the roughening section. p.7 ("After the treatment just described the pipes were ready to be measured") does not mention diameter. German original: not found openly.

**Listed d (Tables 2-7) imply after sanding** (my inference):
- k = 0.1, 0.2, 0.4, 0.8, 1.6 mm: d = 9.94, 9.94, 9.92, 9.80, 9.64 cm
- k = 0.1, 0.8, 1.6 mm: d = 4.94, 4.87, 4.82 cm
- k = 0.1, 0.2, 0.4, 0.8 mm: d = 2.474, 2.434, 2.434, 2.412 cm

d falls as grains coarsen, by about 0.8-2 times the change in k. Bare-tube tolerances could contribute.

**Secondary:** Kandlikar 2005 (Bull. Pol. Acad. Sci. 53(4), p.344, https://journals.pan.pl/Content/111787) says "the base diameter of the pipe before the lacquer or the sand grains were applied", citing no passage; the tables argue against it. Schlichting, Jiménez, Zagarola/Allen/Shockling: not checked.

Scan read: https://boulderschool.yale.edu/sites/default/files/files/Nikuradse%20Laws%20of%20Flow%20in%20Rough%20Pipes%201933.pdf


Note (coordinator): no row, target or limit is changed. The question is open in print: the text is silent, the tables point to a diameter measured after sanding, one secondary source says before without a passage. It goes into the paper as an uncertainty of the sand-roughened pipe rows for every model; the German original (VDI-Forschungsheft 361) is wanted.
