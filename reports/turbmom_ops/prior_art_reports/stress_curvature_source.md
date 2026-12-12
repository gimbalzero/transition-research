## Prior art: the stress-curvature ω source (wildcard L_c / L_lc), 2026-12-12

Scope note: I could not run `git show`, so I worked from your description of 8949d4b, not from the branch file. "Read" means I read the source pages myself. "Checker's arithmetic" means my own calculation, not a published claim.

**1. Is it already known?**
- Partly. It is Rotta's original third-derivative term in a new form.
- Rotta (1968) wrote a kL equation with the source −ρuv(ζ L U′ + ζ3 L³ U‴). That equation has a "natural length" L² = ((c_l − c)/ζ3)·|U′/U‴|.
- Menter dropped the term (ζ3 = 0) and gave two reasons: it is "non-intuitive" and "numerically problematic" (Menter 2013 slides, read). Davidson 2006 (read) gives the derivation: Rotta set the U″ term to zero because R12 is antisymmetric in homogeneous shear, and kept the U‴ term. Menter & Egorov replaced it with U″, which gives the von Kármán length L_vK = κ|U′/U″|.
- Your note is right in one case. If ν_t is uniform, τ″/τ = U‴/U′, so L_c equals Rotta's length up to a constant (checker's arithmetic). Where ν_t varies, the two differ.
- I found no published model built on ∇²τ_tot/τ_tot, on ∇² ln τ, or on any source that vanishes identically in parallel wall flows (moderate search).
- Related operators, not closures of this kind:
  - Turbulent diffusion of uv in any Reynolds-stress or τ-transport model already contains ∂²(uv)/∂y² (recalled, unverified).
  - The Jones–Launder E-term, 2νν_t(U″)², is a second-derivative term in ε equations (recalled, unverified).
  - The eddy-diffusivity operator of Shirian & Mani is a Laplacian-type operator; its form here is unverified, and it is already in the register.

**2. Lengths compared (checker's arithmetic).**
| Region | L_c | L_vK | Rotta length √\|U′/U‴\| |
|---|---|---|---|
| Log layer, τ constant | infinite | κy | y/√2 |
| Gaussian free-layer stress, σ = stress width | σ at the peak (L_lc = σ everywhere) | — | — |
| erf mixing layer | — | κσ²/\|y\|, infinite on the centreline | σ at the centre |
| Gaussian jet or wake | — | zero on the axis, infinite at y = σ | — |

**3. SAS and KSKL as published.**
- KSKL constants: ζ1 0.8, ζ2 1.47, ζ3 0.0288, σ 2/3, φ = √k·L.
- SST-SAS source (Davidson 2006, read): P_SAS = F_SAS·max(ζ̃2 κ S² L/L_vK − T2, 0). The 2007 version uses (L/L_vK)². It adds a grid limiter on L_vK, C_s = 0.11 (Ansys documentation, read).
- The sign is opposite to your source: P_SAS raises ω and lowers ν_t.
- Steady RANS results:
  - NACA 4412 at 14°: KSKL ≈ SST (Menter slides, read).
  - Periodic hill: steady 2-D SST-RANS is clearly worse than unsteady SAS (slides, read).
- k-kL (Abdol-Hamid 2013, read) keeps L_vK, not U‴. It caps L_vK by C12·κ·d (wall distance) and uses a P/ε factor in separation. Results:
  - Backward-facing step: reattachment 6.3H against 6.26 measured (SST worse).
  - Curved step: 4.73 against 4.35 from LES (SST 6.31).
  - Round jet: potential core 7D against about 6D; SST and k-ε give about 10D.
  - Hump: the original cap gave the right bubble, the P/ε-modified cap a worse one.
- The TMR hump page for k-kL-MEAH2015m (read): reattachment 1.24c against 1.1c, and poor convergence to a steady state.

**4. Separation corrections that lower ω.**
- Rumsey 2009 (TM-2009-215952, abstract read): a P/ε factor scales the ω destruction term and raises ν_t in separated regions. "Dramatic improvement in some cases", not consistent across flows. I did not read the formula or its constants.
- Jakirlić & Maduta (2012, read): P_SAS is added to the ω_h equation of a Reynolds-stress model with C_RSM,1 = 0.008, C_RSM,2 = 8 and coefficient 1.755κS²(L/L_vK)^½. It is active only in the separated shear layer of the hill. Its role is to trigger unsteadiness, not to fix steady RANS.
- GEKO: C_SEP (default 1.75), C_MIX, and C_JET (default 0.9, lowers jet spreading). It needs wall distance through a blending function (Ansys documentation, read). The paper is not read.

**5. The round/plane jet anomaly.** I found no stress-curvature or third-derivative model tested on both jets.

**6. Numerical issues.**
- Third derivatives are "numerically problematic" (Menter).
- U″ is noisy, and its value depends on the stencil (Davidson, Option I vs II).
- L_vK is singular where U″ = 0, which needs the C11/C12 limiters.
- k-kL converges poorly on the hump and goes unsteady on the medium and fine step grids.

**What appears untried (moderate confidence):**
- ∇²τ_tot/τ_tot, or ∇² ln τ, as an ω source.
- A source chosen to vanish exactly in channel, pipe and Couette flow.
- A wall-distance-free ω reduction in free layers.
- Any test of these on the round/plane jet pair.

**Sources**
- Rotta 1968, AVA Göttingen Rep. 69 A14 (cited in the Menter slides; not seen).
- Menter & Egorov 2010, Flow Turb. Combust. 85:113, doi:10.1007/s10494-010-9264-5 (paywalled, not read).
- Menter 2013, SAS slides: https://www.hfm.tugraz.at/fileadmin/user_upload/pics/news/2013-10-18_Vortragsreihe-Stroemungsmaschinen/03-SAS-Model.pdf
- Davidson 2006, ECCOMAS CFD: https://repository.tudelft.nl/record/uuid:5d23e2a6-5675-450d-bf3d-1dd40d736cae
- Abdol-Hamid 2013, AIAA (paper number unverified): https://ntrs.nasa.gov/citations/20130003225
- Abdol-Hamid, Carlson & Rumsey 2015, NASA/TM-2015-218968: https://ntrs.nasa.gov/citations/20160000768
- TMR k-kL hump page: https://tmbwg.github.io/turbmodels/nasahump_val_workshop_kkl-meah.html
- Rumsey 2009, NASA/TM-2009-215952: https://ntrs.nasa.gov/citations/20090042511
- Jakirlić & Maduta 2012, 3rd Symposium on Simulation of Wing and Nacelle Stall (Braunschweig): https://www.tu-braunschweig.de/fileadmin/Redaktionsgruppen/Forschung/FOR1066/Veroeffentlichungen/SWNS_2012/2-Jakirlic-2012.pdf
- Jakirlić & Maduta 2015, IJHFF 51:175 (not read).
- GEKO, Ansys Fluent Theory Guide 4.5.1: https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/flu_th/section_hhj_4ny_mfb.html

**Papers to register**
```
| Rotta1968 | Rotta, J. C. (1968). Über eine Methode zur Berechnung turbulenter Scherströmungen. AVA Göttingen Rep. 69 A14 | none found | prior_art (L_c: U‴ natural length) | wanted |
| MenterEgorov2010 | Menter, F. R. & Egorov, Y. (2010). The scale-adaptive simulation method... Part 1. Flow Turb. Combust. 85, 113-138 | 10.1007/s10494-010-9264-5 | prior_art (L_c) | wanted |
| Menter2013SAS | Menter, F. R. (2013). Scale-Adaptive Simulation (SAS) turbulence modeling, slides, TU Graz | https://www.hfm.tugraz.at/fileadmin/user_upload/pics/news/2013-10-18_Vortragsreihe-Stroemungsmaschinen/03-SAS-Model.pdf | prior_art (L_c); read | open |
| Davidson2006SAS | Davidson, L. (2006). Evaluation of the SST-SAS model. ECCOMAS CFD 2006 | https://repository.tudelft.nl/record/uuid:5d23e2a6-5675-450d-bf3d-1dd40d736cae | prior_art (L_c); read | open |
| AbdolHamid2013 | Abdol-Hamid, K. S. (2013). Assessments of a turbulence model based on Menter's modification to Rotta's two-equation model. AIAA paper | https://ntrs.nasa.gov/citations/20130003225 | prior_art (L_c); read | open |
| AbdolHamid2015 | Abdol-Hamid, Carlson & Rumsey (2015). V&V of the k-kL model in FUN3D and CFL3D. NASA/TM-2015-218968 | https://ntrs.nasa.gov/citations/20160000768 | prior_art (L_c); abstract | open |
| Rumsey2009sf | Rumsey, C. L. (2009). Exploring a method for improving turbulent separated-flow predictions with k-ω models. NASA/TM-2009-215952 | https://ntrs.nasa.gov/citations/20090042511 | prior_art (L_c); abstract | open (PDF over 10 MB) |
| JakirlicMaduta2012 | Jakirlić, S. & Maduta, R. (2012). Reynolds stress modelling of wall-bounded flows with an instability-sensitized closure. 3rd Symp. Wing and Nacelle Stall | https://www.tu-braunschweig.de/fileadmin/Redaktionsgruppen/Forschung/FOR1066/Veroeffentlichungen/SWNS_2012/2-Jakirlic-2012.pdf | prior_art (L_c); read pp. 1-4 | open |
| JakirlicMaduta2015 | Jakirlić, S. & Maduta, R. (2015). Extending the bounds of 'steady' RANS closures. Int. J. Heat Fluid Flow 51, 175 | doi? | prior_art (L_c) | wanted |
```
