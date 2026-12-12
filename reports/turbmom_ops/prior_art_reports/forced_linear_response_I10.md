# Prior art: backlog I10, the Reynolds stress as the forced linear response of the mean flow

Stored verbatim (prior-art agent, 2026-12-12, checked against main 503029e). Items marked "from memory", "abstract only" or "unverified" are unverified.

---

## Prior art for backlog I10: the Reynolds stress as the forced linear response of the mean flow (main 503029e)

**(1) The Jovanović & Bamieh 2005 claim needs correcting.** JFM 534, 145-183 studies forced linearised Navier-Stokes about the *laminar* Couette and Poiseuille flows. Its results are O(R³) amplification of u by spanwise and wall-normal forcing, and O(R) by streamwise forcing. It makes no comparison with turbulent stresses. I could not open the full text (the UCSB PDF returns 404), so "laminar" rests on the secondary account in Palya et al. 2026 and on memory (unverified).

The negative the stability lead means comes from elsewhere:
- **Jovanović & Bamieh 2001** (IEEE CDC, abstract only) matched parts of the one-point correlations about the turbulent mean, with ad hoc forcing covariances.
- **Zare, Jovanović & Georgiou 2017** (JFM 812, 636-680; read via ar5iv, §§1-6) states that white-in-time forcing is "insufficient". The reason (§2.3, §4.1): with white forcing, the Lyapunov right-hand side −BWB* must be sign-definite. For DNS covariances at Reτ=186, k=(2.5,7), AX+XA* has positive eigenvalues, so no white forcing can reproduce the full DNS covariance.
  - This holds for the operator with *molecular viscosity only* (eq. 2.6).
  - The paper does not single out uu, vv, ww or uv; the failure concerns the covariance matrix as a whole.

**(2) Later work**
- **Coloured forcing (Zare 2017).** It matches all one-point correlations at Reτ=186, 549, 934 and 2003, and recovers about 60% of the two-point matrix. The forcing is fitted per wavenumber pair to DNS, and the mean is DNS input. Coloured forcing amounts to a low-rank change of the operator with "eddy-viscosity-like features" (§5.1, §6.1). Coupling back to the mean is left as an open problem whose convergence is unknown (§6.2).
- **Eddy-viscosity operator plus white forcing.**
  - del Álamo & Jiménez 2006 and Hwang & Cossu 2010: from memory, unverified. Amplification peaks at λz⁺≈80 and λz≈3.5h, as replotted in Hwang & Eckhardt fig. 2.
  - Moarref & Jovanović 2012 (read §§1-4). The Cess νT has constants c1 and c2 refitted to the DNS mean at each Reτ. The forcing variance is scaled so the model reproduces the DNS energy spectrum. The model's k and ε give a νT correction, νT2=νT0(2k2/k0−ε2/ε0), and the mean is updated **once, not iterated**. Predicted drag reduction is 13.6% against 17.4% from DNS.
  - Ran, Zare & Jovanović 2021 does the same for riblets (abstract only).
- **Holford, Lee & Hwang 2023** (abstract only): optimal white forcing with an eddy-viscosity operator, fitted to DNS spectra at Reτ≈5200. The **uv co-spectra agree only qualitatively**, and the eddy viscosity is "essential" near the wall.
- **Resolvent analysis** (McKeon & Sharma 2010; not opened) takes the mean as input. Moarref et al. 2014 fits mode weights to DNS at Reτ=2003.
- **Self-consistent schemes**
  - Hwang & Eckhardt 2020 MQLA (read pp. 1-8). The mean is **prescribed** from Cess with κ=0.426 and A=25.4, and the forcing is optimised so that the linear uv equals the mean-equation uv. The authors say a forward simultaneous solution was not attempted ("too many possible choices", §2.3). The follow-ups are Skouloudis & Hwang 2021 (citation only) and Holford et al. arXiv 2305.15043 (abstract only).
  - RNL at Re_b=18511 (Farrell et al. 2016, read via ar5iv). It is self-sustaining with no fitted forcing and gives Reτ=882 against DNS 940, but κ=0.77 and C=14.0 against DNS 0.40 and 5.1. With a single retained kx it gives κ=0.53 and Reτ=970. Bretheim et al. 2015 recover the log law only by choosing the retained wavenumbers.
  - Gayme et al. 2010: a noise-forced 2D/3C Couette model at low Re reproduces the blunted mean profile (abstract).
  - **I found no scheme that predicts a mean profile, skin friction or spreading rate without inputs fitted per flow or per Reynolds number.**

**(3) Free shear flows.**
- Resolvent and linear models of jets use an imposed mean, and some impose the spreading rate (Pickering 2021, already registered).
- Mantič-Lugo & Gallaire 2016 couple a self-consistent mean with a white-noise response, but for a *laminar* 2-D backward-facing step whose forcing amplitude is an external parameter (abstract).
- Planetary analogues are the CE2/quasilinear jet papers: Marston, Qi & Tobias; Woillez & Bouchet.
- For free shear flows, Chini & Mushthaq (APS DFD 2024, "spatial quasilinear theory for slowly-developing free shear flows") is a conference abstract only; I saw its title and first sentence.
- **I found no SSD, RNL or forced-Lyapunov prediction of the spreading rate of a turbulent jet, wake or mixing layer.**

**(4) What looks untried (moderate confidence; literature search only):**
- solving the mean and the Lyapunov covariance as a forward fixed point, with the forcing level fixed by an energy constraint and not fitted to DNS;
- one forcing law across flows;
- any free-shear application.

**Papers to register**
```
| JovanovicBamieh2005 | Jovanović, M. R. & Bamieh, B. (2005). Componentwise energy amplification in channel flows. J. Fluid Mech. 534, 145-183 | 10.1017/S0022112005004295 | prior_art (I10); secondary only, laminar base flow | ? |
| JovanovicBamieh2001 | Jovanović, M. R. & Bamieh, B. (2001). Modeling flow statistics using the linearized Navier-Stokes equations. Proc. 40th IEEE CDC, 4944-4949 | https://experts.umn.edu/en/publications/modeling-flow-statistics-using-the-linearized-navier-stokes-equat/ | prior_art (I10); abstract only | ? |
| Zare2017 | Zare, A., Jovanović, M. R. & Georgiou, T. T. (2017). Colour of turbulence. J. Fluid Mech. 812, 636-680 | arXiv:1602.05105 | prior_art (I10); read §§1-6 | ? |
| Zare2020 | Zare, A., Georgiou, T. T. & Jovanović, M. R. (2020). Stochastic dynamical modeling of turbulent flows. Annu. Rev. Control Robot. Auton. Syst. 3, 195-219 | arXiv:1908.09487 | prior_art (I10); abstract only | ? |
| Moarref2012 | Moarref, R. & Jovanović, M. R. (2012). Model-based design of transverse wall oscillations for turbulent drag reduction. J. Fluid Mech. 707, 205-240 | arXiv:1206.0101 | prior_art (I10); read §§1-4 | ? |
| Moarref2014 | Moarref, R., Jovanović, M. R., Tropp, J. A., Sharma, A. S. & McKeon, B. J. (2014). A low-order decomposition of turbulent channel flow via resolvent analysis and convex optimization. Phys. Fluids 26, 051701 | arXiv:1401.6417 | prior_art (I10); abstract only | ? |
| HwangEckhardt2020 | Hwang, Y. & Eckhardt, B. (2020). Attached eddy model revisited using a minimal quasi-linear approximation. J. Fluid Mech. 894, A23 | 10.1017/jfm.2020.285 ; https://spiral.imperial.ac.uk/entities/publication/1c17c428-0c31-4ba2-8fa1-3b11fb6cfb20 | prior_art (I10); read pp.1-8 | ? |
| Holford2023a | Holford, J., Lee, M. & Hwang, Y. (2023). Optimal white-noise stochastic forcing for linear models of turbulent channel flow. J. Fluid Mech. 961, A32 | 10.1017/jfm.2023.234 ; https://spiral.imperial.ac.uk/entities/publication/78b219d0-d09b-49ba-a011-0c54cbdff28d | prior_art (I10); abstract only | ? |
| Holford2023b | Holford, J., Lee, M. & Hwang, Y. (2023). A data-driven quasi-linear approximation for turbulent channel flow. arXiv:2305.15043 | arXiv:2305.15043 | prior_art (I10); abstract only | ? |
| SkouloudisHwang2021 | Skouloudis, N. & Hwang, Y. (2021). Scaling of turbulence intensities up to Re_tau=10^6 with a resolvent-based quasilinear approximation. Phys. Rev. Fluids 6(3). details? | doi? | prior_art (I10); citation only | ? |
| Farrell2016 | Farrell, B. F., Ioannou, P. J., Jiménez, J., Constantinou, N. C., Lozano-Durán, A. & Nikolaidis, M.-A. (2016). A statistical state dynamics-based study of the structure and mechanism of large-scale motions in plane Poiseuille flow. J. Fluid Mech. 809, 290-315 | arXiv:1512.06018 | prior_art (I10); read via ar5iv | ? |
| FarrellIoannou1998 | Farrell, B. F. & Ioannou, P. J. (1998). Perturbation structure and spectra in turbulent channel flow. Theor. Comput. Fluid Dyn. 11, 237-250 | 10.1007/s001620050091 | prior_art (I10); not opened | wanted |
| Gayme2010 | Gayme, D. F., McKeon, B. J., Papachristodoulou, A., Bamieh, B. & Doyle, J. C. (2010). A streamwise constant model of turbulence in plane Couette flow. J. Fluid Mech. 665, 99-119 | https://authors.library.caltech.edu/21931 | prior_art (I10); abstract only | ? |
| ManticLugo2016 | Mantič-Lugo, V. & Gallaire, F. (2016). Saturation of the response to stochastic forcing in two-dimensional backward-facing step flow: a self-consistent approximation. Phys. Rev. Fluids 1, 083602 | https://infoscience.epfl.ch/record/224911/files/PhysRevFluids.1.083602.pdf | prior_art (I10); abstract only | ? |
| Ran2021 | Ran, W., Zare, A. & Jovanović, M. R. (2021). Model-based design of riblets for turbulent drag reduction. J. Fluid Mech. 906, A7 | arXiv:2002.01671 | prior_art (I10); abstract only | ? |
| Palya2026 | Palya, A., Hutchins, N. & Illingworth, S. J. (2026). A simplified resolvent model for connecting linear amplifications to linear mechanisms in channel flow. J. Fluid Mech. 1038 | https://www.cambridge.org/core/product/03351DB11E947FA642AEF262C426EDE2/core-reader | prior_art (I10); secondary source for JB2005 | ? |
```
Named but not opened, so not registered: del Álamo & Jiménez 2006, JFM 559; Hwang & Cossu 2010, JFM 664; McKeon & Sharma 2010, JFM 658; Woillez & Bouchet, arXiv 1609.00603; Marston, Qi & Tobias, arXiv 1412.0381; Chini & Mushthaq, APS DFD 2024 abstract ZC27.3.
