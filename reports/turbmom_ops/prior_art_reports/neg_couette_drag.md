# Literature leads: neg_couette_drag (2026-12-11, at d86fbba)

**Status: shallow search, leads only.** Produced by a fast, cheaper agent in about a minute; no paper was read in full and most numbers are from memory or search snippets. Nothing here may be cited as what a paper says until the paper has been read. The papers it names are not yet in the register for that reason.

Binary PDFs would not extract, so I am reporting on what the abstracts and snippets support. Nothing below was read in full.

**Already known?**
- **The mismatch itself.** I found no paper that states the claim in the form "models calibrated on channel and pipe under-predict plane Couette drag". I did not search NASA TMR or ERCOFTAC for Couette model comparisons, so this is not a confirmed absence.
- **Closest published relatives.**
  - Spalart, Garbaruk & Strelets (2014, IJHFF, pp. 128–134) solve Couette flow with conventional RANS. Linear eddy-viscosity models damp the streamwise vortices, and an explicit algebraic Reynolds-stress model also fails to produce them. Only quadratic-constitutive-relation (QCR) variants, and per a secondary summary SST k-ω, produce them. This is abstract and snippet level.
  - Garbaruk, Coleman & Spalart (2015, FTC 95:261) report on Couette-Poiseuille flow. RANS models with nonlinear constitutive relations give streamwise vortices that fill the channel and improve agreement with DNS and experiment, "especially for mixing in the core". The vortices raise Cf on the adverse-gradient side by up to about 30%. Abstract only.
- **Unresolved by my searches.** I did not find a tabulated percentage drag deficit for named standard models (mixing length, k-ε, SST) against Couette DNS. The 2020 JMES paper (DOI 10.15282/jmes.14.2.2020.10.0522) compares three two-equation models for Couette flow, but the PDF would not extract. I do not know its numbers.

**Measured and DNS friction laws.**
- **Robertson.** √(Cf/2) = G/log Re, with Re based on the wall velocity difference. I did not retrieve G. The formula is secondhand, via arXiv:1904.09160.
- **El Telbany & Reynolds (1980).** Cf-type fit 0.0331/(log Re)², via Zhang 2019. I did not check which Re and which Cf definition it uses.
- **Reichardt and Robertson.** Per Zhang 2019, Robertson's data lie above Reichardt's and El Telbany & Reynolds's, and below the computations. An APS DFD 2015 abstract ties the two camps to the presence or absence of an overshooting wake in the mean profile.
- **Pirozzoli, Bernardini & Orlandi 2014.**
  - Re_τ up to about 986, in an 18πh × 8πh domain.
  - The abstract says a log-law mean profile fits reasonably well, skin friction included, but the deviations look systematic and may grow with Re.
  - They report a secondary outer peak in streamwise intensity (via a later paper).
  - Abstract only.
- **Orlandi, Bernardini & Pirozzoli 2015.** JFM 770:424. At equal bulk velocity, Couette Cf is about 23% below Poiseuille (from Smits's commentary). Scaled on centreline velocity, the two collapse and agree with pipe data. Production exceeds dissipation in the outer region of both flows, which gives non-local energy transfer.
- **Avsarkisov et al. 2014.** JFM 751 R1, doi 10.1017/jfm.2014.323. DNS at Re_τ = 125, 180, 250 and 550 in a (20πh, 2h, 6πh) box. Lee & Moser state that their centreline velocity gradients disagree with Avsarkisov's, for unknown reasons. Abstract only.
- **Lee & Moser 2018.** JFM 842:128, arXiv:1706.09800. DNS at Re_τ = 220 and 500 with very long structures. The abstract does not mention friction or centreline shear. I have not seen their Cf table.

**Published explanations**
- Large-scale streamwise rolls and very-large-scale structures (Spalart et al. 2014; Garbaruk et al. 2015; Pirozzoli et al. 2014).
- Non-zero central shear and a core with production exceeding dissipation (Orlandi et al. 2015).
- Spalart et al. also say the vortices may partly explain scatter in the experiments, and that DNS depends on the lateral domain period unless it is very large.
- A flow-dependent κ in the log region, steepening near y+ ≈ 400 (arXiv:2005.02016, Couette DNS). I did not check it.

**Published fixes and their limits**
- QCR (quadratic constitutive relation) models with SST or Spalart-Allmaras. Constants are unverified: I recall C_cr1 = 0.3 from memory, so check it. They produce vortices, but the result depends on vortex spacing. Per Sabnis & Babinsky, QCR's gains elsewhere are modest.
- No published core eddy-viscosity fix with constants was found.

**Untried, as far as I can tell.** I found no single-law test of a calibrated-on-channel rule across Couette, Couette-Poiseuille and pipe that reports the deficit by model. The 2D-RANS-versus-roll-cell split is named by Spalart et al. but not apportioned. I am moderately unsure, because the searches were shallow.

**Papers to register**
| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Spalart2014 | Spalart, P. R., Garbaruk, A. & Strelets, M. (2014). RANS solutions in Couette flow with streamwise vortices. Int. J. Heat Fluid Flow, 49, 128–134 | doi? | prior_art (Couette drag deficit); abstract only | ? |
| Garbaruk2015 | Garbaruk, A., Coleman, G. N. & Spalart, P. R. (2015). Direct numerical simulation, theories and modelling of wall turbulence with a range of pressure gradients. Flow Turbul. Combust. 95, 261–276 | 10.1007/s10494-015-9621-5 | prior_art (Couette drag deficit); abstract only | ? |
| Orlandi2015 | Orlandi, P., Bernardini, M. & Pirozzoli, S. (2015). Poiseuille and Couette flows in the transitional and fully turbulent regime. J. Fluid Mech. 770, 424–441 | 10.1017/jfm.2015.138 | prior_art (Couette Cf 23% below Poiseuille at equal bulk velocity, via commentary) | ? |
| Avsarkisov2014 | Avsarkisov, V., Hoyas, S., Oberlack, M. & García-Galache, J. P. (2014). Turbulent plane Couette flow at moderately high Reynolds number. J. Fluid Mech. 751, R1 | 10.1017/jfm.2014.323 ; https://riunet.upv.es/handle/10251/60325 | prior_art (Couette DNS; centreline-gradient disagreement with Lee & Moser) | ? |
| Zhang2019 | Zhang, Fluid Dyn. Res. (2019): friction-law comparison, Robertson versus Reichardt and El Telbany & Reynolds. Authors and title unverified | https://oist.repo.nii.ac.jp/record/1446/files/ZHANG_2019_Fluid_Dyn._Res..pdf | prior_art (friction laws, snippet only) | ? |
| Sherikar2020 | RANS study of very high Reynolds-number plane turbulent Couette flow. J. Mech. Eng. Sci. 14(2). Authors unverified | 10.15282/jmes.14.2.2020.10.0522 ; https://journal.ump.edu.my/index.php/jmes/article/view/2672 | prior_art (three two-equation models for Couette; not read) | ? |

The papers.md register already has Pirozzoli2014, Lee2018 and Hoyas2024. Robertson & Johnson 1970 and El Telbany & Reynolds 1980 were not found as primary sources, so I did not draft register lines for them.

Sources:
- https://arxiv.org/abs/1706.09800
- https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/turbulent-plane-couette-flow-at-moderately-high-reynolds-number/83EA4FC2028E534781D9182C4DE47A82
- https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........7b3ab920fe4f1405da0db82e35d96371
- https://iris.uniroma1.it/handle/11573/844917
- https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/EFA9C972852C23E3738D45731819ADAE/S0001924021000427a.pdf/analysis-and-extension-of-the-quadratic-constitutive-relation-for-rans-methods.pdf
