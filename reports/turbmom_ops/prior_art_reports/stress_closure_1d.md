**Prior-art check, stage BEFORE: a carried or algebraic Reynolds-stress closure for the B1D set**
I had no shell, so the commit was not verified; I read the working tree. I edited nothing in the repository.

Tags: **[R]** read in the source; **[P]** read in part of the source; **[S]** search summary or abstract only; **[M]** memory, unverified; **[own]** my own arithmetic.

## Already known?
The idea is standard second-moment closure (Launder, Reece & Rodi 1975) and its algebraic form (Pope 1975; Rodi 1976; Gatski & Speziale 1993; Wallin & Johansson 2000) [M for the history; Wallin's own summary is P]. "Exactly" covers only the production terms. Pressure-strain, dissipation and the scale equation stay modelled. Algebraic models also drop advection of anisotropy, so curvature needs a further correction [M].

## 1. Constants, calibration, friction errors
**Constants**
- **Wallin-Johansson EARSM** [P, thesis paper 1]: five constants, C_tau 6.0, c1 1.8, B2 1.8, C'y1 2.4/26, C'y2 0.003/26. In addition c2 = 5/9 is chosen, and a k-omega or k-epsilon platform brings its own set. The near-wall part was set against channel DNS. The platform had to be retuned (Wilcox R_beta from 8 to 10) because the log intercept came out too high. An optional diffusion term adds C_D = 2.2.
- **Elliptic blending, as listed in Yin 2026** [P]: 18 listed constants in the omega0 version, of which only A = 0.02 is newly fitted (channel, Re_tau 395). The others are inherited. His epsilon version (Manceau 2015 form) has about 15 [own count].
- **Elliptic blending used by Ashton et al.** [R]: a different set (for example C_L 0.13 and C_eta 10, against 0.133 and 80).
- **SSG** [P, Eisfeld 2020 Table 4]: seven pressure-strain constants. I did not count the full SSG/LRR-omega set.
- **phi-f / v2-f** [S]: C_mu 0.22, C_L 0.25, C_eta 110, calibrated on channel Re_tau 395. C_L ranges 0.23-0.3 and C_eta 70-110 between versions.

**Errors** (table)

| Flow | Published numbers found |
|---|---|
| Channel, C_f against DNS at Re_tau 180 / 395 / 590 / 2000 [P, Yin Table 1] | omega0-EB: -0.2 / -0.8 / +0.3 / -0.5 %. epsilon-EB: -2.0 / -2.5 / -0.9 / -0.5 %. SSG/LRR-omega: +8.1 / +2.9 / +3.1 / +3.1 % |
| Spanwise-rotating channel, Re_b 31 600 [P, Yin] | No rotation: EB within 0.5% in u_tau, SSG/LRR +1.2%. Unstable wall, Ro 0.45: u_tau/u_tau0 is 0.988 or 0.961 (EB), 0.86 (SSG/LRR), DNS 0.96. SSG/LRR at Ro 1.2: 0.28 against 0.45. Stable wall, Ro 0.45: both EB models 0.41 against 0.61 (abrupt relaminarisation) |
| Axially rotating pipe [R, Ashton 2019] | EB over-suppresses: laminar profile at N = 3 (Re 19 000) and already at N = 1 (Re 5300), unlike DNS. No friction errors tabulated |
| Plane jet, d y_half/dx, measured 0.102-0.11 [R, Younis et al. 1994] | LRR full 0.116-0.123; LRR-IP 0.108-0.116; SSG 0.092 |
| Round jet, measured 0.086-0.094 [R, same] | LRR full 0.135-0.148; LRR-IP 0.121; SSG 0.112 |
| Plane wake, mixing-layer rates | No Reynolds-stress or EARSM numbers found. Eisfeld: changing SSG coefficients changes the mixing-layer stresses a lot and the mean velocity hardly at all [P] |
| Plane Couette | No second-moment C_f error found. See item 3 |
| Couette-Poiseuille, curved channel, transpiration, sink flow, Superpipe | No quantitative friction error found for these families at this search depth |
| Zero-pressure-gradient layer (not a B1D row), Re_theta 2000-4000 [P, Yin] | SSG/LRR-omega within 2%; EB +3 to +6% |

## 2. Any one frozen closure on most of these flows together?
**Not found.** The nearest are:
- Jakirlic, Hanjalic & Tropea 2002: one low-Re second-moment model on rotating channel, rotating pipe and swirl, with "acceptable agreement" and premature relaminarisation at high rotation [S].
- Wallin & Johansson 2000: channel, rotating pipe, pressure-gradient and shock flows [P].
- Yin 2026: eight wall, secondary, separated and high-speed cases; no free shear; single-author preprint [P].

What is still missed, with the causes given by the authors:
- **Jets:** none of LRR or SSG gets both. Younis et al. say the anomaly is unlikely to be curable through pressure-strain alone [R]. Eisfeld finds the plateau anisotropies differ between plane jet, round jet and mixing layer. He conjectures that coefficients must switch with flow type [P], which your R4 forbids.
- **Rotating channel:** Yin traces EB's late relaminarisation at high rotation to the quasi-linear SSG term. He traces SSG/LRR's early collapse to its near-wall anisotropy [P].
- **Rotating pipe:** Ashton et al. call the root cause not understood; u'w' is the worst-predicted stress [R].
- **Couette:** see item 3.
- **Taylor-Gortler cells in the curved channel:** I found no closure study of them.

## 3. Plane Couette flow
Spalart, Garbaruk & Strelets 2013 [R]:
- Many RANS models that are adequate in channel flow under-predict the core shear stress in Couette flow.
- With streamwise-uniform vortices solved in (y,z), SA with the quadratic relation (QCR) raises C_f by about 13% at Re 1e5. The vortices carry about half the core shear stress.
- Linear eddy-viscosity models damp the vortices. So did the one EARSM tried (BSL Wallin-Johansson).
- The normalised centreline shear is about 3 in DNS and about 5 for SA without vortices. With vortices it is 2.4-3.4.
- Experiments scatter from 2.6 to 5.8. C_f with and without vortices both fall inside the experimental scatter.
- The attribution to rolls is their **conjecture**. The result depends on the imposed spanwise period.
- Full Reynolds-stress transport was left as future work.

A 1-D mean closure therefore cannot contain these rolls. The paper does not show that no 1-D closure can match the drag.

## 4. Axially rotating pipe: the ingredient
- **[own, exact]** In fully developed flow the azimuthal flux balance is nu r d(W/r)/dr = <v'w'>. A non-solid-body W therefore needs a v'w' that is not proportional to d(W/r)/dr. A linear eddy viscosity gives solid-body rotation.
- **Wallin & Johansson** [P, pp. 82-83]: the full linear rapid pressure-strain (LRR) is sufficient to capture the main features. The isotropisation-of-production form lacks the needed ingredients.
- **The scale equation decides the drag trend** [P, p. 73]: the same EARSM on k-omega gives falling friction with rotation, and on k-epsilon gives the opposite trend.
- **Full second-moment closure** gives a curved swirl profile but too much drag reduction (Ashton [R]).
- **Swirling jet, a related flow** [R]: linear LRR gets the sign of u'w' wrong, and SSG's quadratic slow term largely fixes it.

## 5. What is untried
- One frozen published Reynolds-stress or EARSM set scored on all B1D rows: not found (moderate confidence).
- One constant set passing both jets together with rotation and the wall rows: not found for stress closures.
- A closure with fewer constants than these that covers the set: not found. Low confidence, because the jet/wake/mixing literature for stress models was thinly covered.

**Criticisms to carry into any test:**
- Results depend on the scale equation and wall treatment as much as on the stress model.
- SSG/LRR-omega friction drifts more than 10% with first-cell height between y+ 0.01 and 1 (Yin [P]).

**Not accessed:**
- Blocked: Manceau 2015 (HAL), Sporschill et al. 2022 (403).
- Not obtained: Speziale, Younis & Berger 2000; Wallin & Johansson 2002; Jakirlic et al. 2002; Andersson & Pettersson 1994; Durbin 1991/1993; Billard & Laurence 2012.
- Not opened: Pope, Wilcox and the other standard texts; the TMR model pages.

## Novelty
(a) Adopting such a closure: **N0**. Test it as published, with its authors' constants.
(b) Deriving one with fewer constants that covers this set: **N2**, nearest work not excluded. No concrete form exists yet, so this rates the aim only.

```
NOVELTY
stage: before
rating: N0
confidence: high
depth: standard
read_in_full: 3 (Spalart et al. 2013; Ashton et al. 2019; Younis et al. 1994, text pages, figures not viewed)
nearest: Wallin & Johansson 2000 (EARSM) and Manceau & Hanjalic 2002 (elliptic-blending Reynolds-stress model)
difference: none for the replacement itself; its pass on every B1D row with one frozen set has not been shown
would_change: nothing for (a); for (b), a published frozen second-moment or EARSM set scored on rotation, Couette, both jets and wall flows together would move it to N1
```

## Sources
- Wallin 2000, KTH thesis (contains Wallin & Johansson, JFM 403, 89): https://www.mech.kth.se/thesis/2000/phd/phd_2000_stefan_wallin.pdf
- Yin 2026, arXiv:2612.09393 (preprint): https://arxiv.org/pdf/2612.09393
- Ashton, Davis & Brehm 2019, AIAA 2019-2966: https://par.nsf.gov/servlets/purl/10317510
- Younis, Gatski & Speziale 1994, ICASE 94-70: https://ntrs.nasa.gov/api/citations/19950009656/downloads/19950009656.pdf
- Eisfeld 2020, AIAA J. / AIAA 2019-2962: https://elib.dlr.de/143459/1/Eisfeld.Anisotropie.AIAA-Journal.2020.pdf
- Spalart, Garbaruk & Strelets 2013, TSFP-8: https://torroja.dmt.upm.es/congresos/TSFP_8_2013/papers/TSFE.pdf
- Yoder, DeBonis & Georgiadis 2013, NASA/TM-2013-218072 (eddy-viscosity jet and wake rates, for reference) [P]: https://ntrs.nasa.gov/api/citations/20140002507/downloads/20140002507.pdf
- Jakirlic, Hanjalic & Tropea 2002, AIAA J. 40, 1984 [S]: https://repository.tudelft.nl/record/uuid:50eb43e0-48de-433f-bc7e-a867965ccf9d
- OpenFOAM phi-f documentation [S]: https://doc.openfoam.com/2606/tools/processing/models/turbulence/ras/linear-evm/rtm/kEpsilonPhitF

## Papers to register (`papers.md`; none filed in Drive yet)
```
| Wallin2000 | Wallin, S. (2000). PhD thesis, KTH; incl. Wallin & Johansson, J. Fluid Mech. 403, 89 | https://www.mech.kth.se/thesis/2000/phd/phd_2000_stefan_wallin.pdf | prior_art (stress closure): EARSM constants, rotating pipe; read in part | open |
| Yin2026 | Yin, Z. (2026). Elliptic-blending Reynolds-stress model with a regular wall-vanishing scale variable. arXiv:2612.09393 | https://arxiv.org/abs/2612.09393 | prior_art (stress closure): channel, rotating channel C_f; read in part; preprint | open |
| Ashton2019 | Ashton, N., Davis, J. & Brehm, C. (2019). AIAA 2019-2966 | https://par.nsf.gov/servlets/purl/10317510 | prior_art (stress closure): rotating pipe; read | open |
| Younis1994 | Younis, B. A., Gatski, T. B. & Speziale, C. G. (1994). ICASE 94-70 / NASA CR-194964 | NTRS 19950009656 | prior_art (stress closure): jet spreading rates; read | open |
| Spalart2013 | Spalart, P. R., Garbaruk, A. & Strelets, M. (2013). RANS solutions in Couette flow with streamwise vortices. TSFP-8 | https://torroja.dmt.upm.es/congresos/TSFP_8_2013/papers/TSFE.pdf | prior_art (stress closure): Couette rolls; read | open |
| Eisfeld2020 | Eisfeld, B. (2020). Characteristics of incompressible free shear flows. AIAA J. (AIAA 2019-2962) | https://elib.dlr.de/143459/ | prior_art (stress closure): anisotropies, SSG constants; read in part (check for an existing row) | open |
```
Yoder et al. 2013 is already cited in `prior_art.md`; check whether it has a row.
