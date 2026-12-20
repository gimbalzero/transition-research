# Prior art (before): I27 self-excited young layer

Item: `reports/turbmom_ops/ideas/scout_2026-12-19.md` (backlog I27), commit 969ba0a. Search depth is shallow: I read abstracts, secondary sources, and pages 1–6 of 15 of Rist & Maucher 2002. No source was read in full.

**Already known?** Not as one closure. Each part is published:
- **Carried coherent energy.** A coherent amplitude carried along the flow, with stress shape from the linear eigenfunction and a sink into fine-grained turbulence, is the Liu–Merkine energy-integral method (Liu & Merkine 1976; Alper & Liu 1978; Mankbadi & Liu 1981; review Liu 1989). Its growth is convective (spatial) and its domain is free shear layers. Abstracts only.
- **Eigenmode stress fed back to the mean.** A mean flow coupled to its most unstable eigenmode through that mode's Reynolds stress, with the amplitude set by neutral stability, is Mantič-Lugo, Arratia & Gallaire 2014. That work is laminar (cylinder). Their backward-facing-step (BFS) version covers forced and stochastic response, not self-excitation.
- **Stability of turbulent separated mean flows with an eddy viscosity.** Published as global analyses, not as a closure: Kitsios et al. 2011 (aerofoil with turbulent recirculation), Klopsch et al. 2026, Rukes et al. 2016.
- **Carried variable with a stability-derived source in RANS.** Published for convective transition only: Wang 2026 SA-AI, which does not mention absolute instability (abstract read).
- **Production switched on only in separated shear layers.** Published with a von Kármán-length sensor, not a pinch point: Jakirlić & Maduta 2012/2015.
- **Two-way RANS plus linear-stability wave model.** Cheung et al. 2025 (wind-turbine wakes). The wave amplitude there is exponential, with no energy equation and no absolute criterion.
- **Not found:** a RANS or URANS source gated by the local pinch-point growth rate ω₀ᵢ, for turbulent separated layers or anywhere else.

**In what form (thresholds; verifies the charter's memory citations).**
- **Huerre & Monkewitz 1985:** absolute instability for R > 1.315, verified via the abstract and secondary sources. The 13.6% counterflow follows from R = 1.315 by arithmetic. Strykowski & Niccum 1991 measured R ≈ 1.32 in thin laminar layers (secondary).
- **Forliti, Tang & Strykowski 2005:** verified (abstract). Peak turbulence per unit applied shear rises above 13% counterflow, consistent with the convective-to-absolute transition. Growth roughly doubles at 30% counterflow and follows simple theory.
- **Bubble thresholds:** the charter's "Hammond & Redekopp about 15–20%" is wrong. Secondary sources give 30% for H&R 1998.
  - Alam & Sandham 2000: 15–20%, and their bubbles (<8% backflow) are convective (abstract verified).
  - Gaster: 14.5% at the edge of absolute instability.
  - Rist & Maucher 2002 (read pp. 1–6): the review range is 15–20%. Moving the shear layer away from the wall makes the absolute mode more likely. At U_R = 0.2, only h_R/δ₁ ≥ 0.65 gave time growth.
  - Rodríguez et al. 2013: no absolute instability below 12% (secondary).
  - Avanci, Rodríguez & Alves 2019: peak-backflow criteria are generally not valid. The flow is absolute when the inflection point lies inside the recirculation, with cases as low as 10% (abstract).
- **Juniper 2006** (JFM 565, 171–195): confinement lowers the shear needed for absolute instability. The abstract covers wakes and jets only, so its use for wall-bounded mixing layers is unverified. Rist & Maucher find the opposite sign for wall proximity in bubble profiles.
- **Gaussian bump** (Klopsch et al., JFM 1036 A67, 2026): verified. The separated case has a stationary 3-D eigenmode, "likely" caused by the spanwise-uniform mean and the eddy-viscosity model. It is not a 2-D Kelvin–Helmholtz absolute mode.

**Known failures and criticisms.**
- Linear theory on a turbulent mean flow gets the shapes but not the amplitudes (Gaster, Kit & Wygnanski 1985, already registered).
- Results depend on the eddy viscosity: k-ε ν_t gave poor stability results, and only a least-squares fit to the anisotropic RSM ν_t worked (Rukes et al. 2016).
- Spurious instability can come from eddy-viscosity modelling (Klopsch et al.).
- A local pinch point is not the global-mode criterion (Chomaz, Huerre & Redekopp 1988, unverified). Wee et al. 2004 needed a global-mode construction for the BFS. That flow was 2-D at Re 3700, transitional rather than turbulent.

**Turbulent bubbles.**
- Local absolute instability in recirculation-zone mean profiles is reported for the BFS (Wee et al. 2004; Yi et al. 2003, about 20% backflow per Niew 1993, secondary).
- Pauley, Moin & Reynolds 1990 tie shedding to absolute instability (secondary).
- I found no source classifying thin flat-plate turbulent bubbles (TSBs) as convectively unstable, or smooth-body TSBs as absolutely unstable. Not found.

**What is untried (low-medium confidence).**
- An ω₀ᵢ-gated source in a carried coherent energy, seeded by k_b, with an eigenfunction stress that is not an eddy viscosity, used in RANS for turbulent separation.
- A classification of measured turbulent bubble profiles across sharp, thin and smooth flows by absolute or convective state.

**Sources**
- Huerre & Monkewitz 1985, JFM 159, 151–168, https://doi.org/10.1017/S0022112085003147 (abstract; doi unverified)
- Alam & Sandham 2000, JFM 410, 1–28, https://eprints.soton.ac.uk/21333/01/AlamSandhamJFM2000.pdf
- Rist & Maucher 2002, Eur. J. Mech. B 21, https://www.iag.uni-stuttgart.de/dateien/pdf/rist_papers/EJBarticle.pdf
- Avanci et al. 2019, Phys. Fluids 31, https://its.berkeley.edu/node/3794
- Forliti et al. 2005, JFM 530, 241–264, https://researchonline.stthomas.edu/esploro/outputs/journalArticle/An-experimental-investigation-of-planar-countercurrent/991015164051203691
- Mantič-Lugo et al. 2014, PRL 113, 084501, https://infoscience.epfl.ch/record/203698
- Klopsch et al. 2026, https://arxiv.org/abs/2512.13582
- Rukes et al. 2016, https://arxiv.org/abs/1605.00602
- Wang 2026, https://arxiv.org/abs/2611.36113
- Cheung et al. 2025, WES 10, 1403, https://wes.copernicus.org/articles/10/1403/2025/
- Kitsios et al. 2011, JFM 683, 395–416, doi 10.1017/jfm.2011.285
- Hammond & Redekopp 1998, Eur. J. Mech. B 17, 145–164 (secondary only)
- Juniper 2006 (abstract only)
- Liu & Merkine 1976, Proc. R. Soc. A 352, 213–247 (reference lists only)

**Papers to register**
```
| HuerreMonkewitz1985 | Huerre, P. & Monkewitz, P. A. (1985). Absolute and convective instabilities in free shear layers. J. Fluid Mech. 159, 151–168 | 10.1017/S0022112085003147 (unverified) | prior_art (I27 before): abstract | wanted |
| AlamSandham2000 | Alam, M. & Sandham, N. D. (2000). Direct numerical simulation of 'short' laminar separation bubbles with turbulent reattachment. J. Fluid Mech. 410, 1–28 | https://eprints.soton.ac.uk/21333/01/AlamSandhamJFM2000.pdf | prior_art (I27 before): abstract | open |
| RistMaucher2002 | Rist, U. & Maucher, U. (2002). Investigations of time-growing instabilities in laminar separation bubbles. Eur. J. Mech. B/Fluids 21 | https://www.iag.uni-stuttgart.de/dateien/pdf/rist_papers/EJBarticle.pdf | prior_art (I27 before): pp. 1–6 read | open |
| HammondRedekopp1998 | Hammond, D. A. & Redekopp, L. G. (1998). Local and global instability properties of separation bubbles. Eur. J. Mech. B/Fluids 17, 145–164 | 10.1016/S0997-7546(98)80056-3 | prior_art (I27 before): secondary only | wanted |
| Avanci2019 | Avanci, M. P., Rodríguez, D. & Alves, L. S. de B. (2019). A geometrical criterion for absolute instability in separated boundary layers. Phys. Fluids 31 | https://its.berkeley.edu/node/3794 | prior_art (I27 before): abstract | wanted |
| Juniper2006 | Juniper, M. P. (2006). The effect of confinement on the stability of two-dimensional shear flows. J. Fluid Mech. 565, 171–195 | doi? | prior_art (I27 before): abstract | wanted |
| Forliti2005 | Forliti, D. J., Tang, B. A. & Strykowski, P. J. (2005). An experimental investigation of planar countercurrent turbulent shear layers. J. Fluid Mech. 530, 241–264 | https://researchonline.stthomas.edu/esploro/outputs/journalArticle/An-experimental-investigation-of-planar-countercurrent/991015164051203691 | prior_art (I27 before): abstract | wanted |
| StrykowskiNiccum1991 | Strykowski, P. J. & Niccum, D. L. (1991). The stability of countercurrent mixing layers in circular jets. J. Fluid Mech. 227 | doi? | prior_art (I27 before): secondary | wanted |
| ManticLugo2014 | Mantič-Lugo, V., Arratia, C. & Gallaire, F. (2014). Self-consistent mean flow description of the nonlinear saturation of the vortex shedding in the cylinder wake. Phys. Rev. Lett. 113, 084501 | https://infoscience.epfl.ch/record/203698 | prior_art (I27 before): abstract | open |
| LiuMerkine1976 | Liu, J. T. C. & Merkine, L. (1976). On the interactions between large-scale structure and fine-grained turbulence in a free shear flow. Proc. R. Soc. Lond. A 352, 213–247 | doi? | prior_art (I27 before): reference only | wanted |
| AlperLiu1978 | Alper, A. & Liu, J. T. C. (1978). Proc. R. Soc. Lond. A 359, 497 (Part II, mixing layer) | https://ui.adsabs.harvard.edu/abs/1978RSPSA.359..497A/abstract | prior_art (I27 before): abstract | wanted |
| Kitsios2011 | Kitsios, V., Cordier, L., Bonnet, J.-P., Ooi, A. & Soria, J. (2011). On the coherent structures and stability properties of a leading-edge separated aerofoil with turbulent recirculation. J. Fluid Mech. 683, 395–416 | 10.1017/jfm.2011.285 | prior_art (I27 before): abstract | wanted |
| Klopsch2026 | Klopsch, R., Fuchs, L. M., Rigas, G., Oberleithner, K. & von Saldern, J. G. R. (2026). Spectral analysis of attached and separated turbulent flows over a Gaussian-shaped bump. J. Fluid Mech. 1036, A67 | https://arxiv.org/abs/2512.13582 | prior_art (I27 before): abstract + html part | open |
| Rukes2016 | Rukes, L., Paschereit, C. O. & Oberleithner, K. (2016). An assessment of turbulence models for linear hydrodynamic stability analysis of strongly swirling jets. Eur. J. Mech. B/Fluids | https://arxiv.org/abs/1605.00602 | prior_art (I27 before): abstract | open |
| WangSAAI2026 | Wang, Q. (2026). Two regimes, one equation: the Spalart-Allmaras with Autogenous Inception (SA-AI) transition-aware RANS model | https://arxiv.org/abs/2611.36113 | prior_art (I27 before): abstract | open |
| Wee2004 | Wee, D., Yi, T., Annaswamy, A. & Ghoniem, A. F. (2004). Self-sustained oscillations and vortex shedding in backward-facing step flows: simulation and linear instability analysis. Phys. Fluids 16 | https://dspace.mit.edu/handle/1721.1/119499 (unverified match) | prior_art (I27 before): secondary | wanted |
| Cheung2025 | Cheung, L. et al. (2025). Modeling the effects of active wake mixing on wake behavior through large-scale coherent structures. Wind Energ. Sci. 10, 1403–1420 | https://wes.copernicus.org/articles/10/1403/2025/ | prior_art (I27 before): abstract + summary | open |
```

**Novelty: N2.** It is stage BEFORE, so there is no earlier rating to compare with. Other parts rated separately:
- The carried coherent energy with eigenfunction stress and a turbulence sink is N1 (Liu–Merkine).
- An absolute/convective classification of turbulent bubbles is N2, nearest work not excluded.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Liu & Merkine 1976 / Alper & Liu 1978 carried coherent-amplitude energy method with eigenfunction stress (convective, free shear); Mantič-Lugo et al. 2014 self-consistent eigenmode stress (laminar)
difference: source gated by local pinch-point absolute growth rate with wall boundary condition, seeded by RANS k, for turbulent separated layers; nearest work not excluded
would_change: a RANS/URANS closure or amplitude model with an absolute-instability-gated coherent source (e.g. in the Ghoniem, Oberleithner or Jakirlić groups) would move it to N1
```
