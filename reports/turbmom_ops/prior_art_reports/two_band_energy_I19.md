PRIOR-ART REPORT: backlog I19 / charter C1 (two-band k_P, k_T, ε_P), main at 46ae0a8. No files edited.

**Already known?** Yes. The idea has been published since 1978–80 as the "multiple-time-scale" or "multiple-scale" split-spectrum model: Launder & Schiestel (C. R. Acad. Sci. 1978), then Hanjalić, Launder & Schiestel (HLS) 1980. **Correction to the charter:** HLS is in *Turbulent Shear Flows 2* (Springer 1980), pp. 36–49. J. Fluids Eng. 102, 34–40 is a different paper, Hanjalić & Launder 1980 on irrotational strains (confirmed from the reference lists of Kim & Chen and of Fabris et al.). Later variants: Fabris, Harsha & Edelman 1981; Chen 1985; Schiestel 1983/1987; Kim & Chen 1987/1989; Kim 1990–91; Duncan, Liou & Shih 1993; Klein (Manchester thesis 2012, models NT1/NT2). **No published model I found uses ν_t = C k_P²/ε_P.** Every one I read builds ν_t from the total k.

**In what form** (read from the scanned NTRS pages):
- **HLS, as reproduced by Fabris 1981, eqs. 17–22.**
  - Equations: k_P: P − ε_P; k_T: ε_P − ε_T; ε_P: C_p1 (ε_P/k_P) P − C_p2 ε_P²/k_P + C′_p1 k_P (∂U/∂r)²; ε_T: C_T1 ε_Pε_T/k_T − C_T2 ε_T²/k_T.
  - Eddy viscosity: μ_T = ρ C_μ (k_P + k_T) k_P/ε_P.
  - Constants: C_p1 = 2.2; C_p2 = 1.8 − 0.3(k_P/k_T − 1)/(k_P/k_T + 1); C_T1 = 1.08 ε_P/ε_T; C_T2 = 1.15; C′_p1 = −0.11; C_μ = 0.10.
  - The C′_p1 term is the irrotational-strain term. There is also an extra axial-gradient production term in the k_P equation.
- **Chen 1985.** Same ν_t. C_μ 0.09, C_p1 1.6, C_p2 = 1.8 − 0.3(1 − k_T/k_P)/(1 + k_T/k_P), C_t1 1.15, C_t2 = 1.8 ε_t/ε_p, σ_k 1.0, σ_ε 1.22. Wall functions.
- **Kim & Chen 1987.** ν_t = 0.09 k²/ε_P with k = k_P + k_T. The ε_P source is c_p1 P²/k_P + c_p2 Pε_P/k_P − c_p3 ε_P²/k_P = 0.21, 1.24, 1.84. The ε_t source uses 0.29, 1.28, 1.66. σ_k 0.75, σ_ε 1.15. Standard wall functions: κ 0.41, E 9.0, wall distance y in the ε boundary condition.
- **Duncan et al. 1993.** ν_t = 0.09 (k_t + k_p)²/ε_p. Constants: n = 1.2, α = P/ε_t = 2.2, β = ε_p/ε_t = 1.05, with C_p1, C_p2, C_t1, C_t2 as functions of these and of k_t/k_p. Free shear flows only.

**Results by question:**
- **(a) Round/plane jet.** Not fixed with one constant set. Duncan's Table 2 gives spreading rates, plane / round, against measured 0.11–0.12 / 0.085–0.095:

  | Model | Plane | Round |
  |---|---|---|
  | HLS | 0.076 | 0.106 |
  | Kim & Chen | 0.103 | 0.118 |
  | Duncan et al. | 0.104 | 0.111 |
  | k-ε | 0.114 | 0.126 |

  Fabris: HLS improves round-jet centreline decay, but "a portion" of the gain is from the axial-gradient and irrotational-strain terms. Duncan: HLS "difficult to use … sensitive to initial conditions, marching step size".
  - Related, but a different class (k-ε-τ, not two-band): Gul et al. 2024 report plane 0.109 against round 0.089 with one set. Not checked.
- **(b) Separated flows: backward-facing step reattachment** (Kim, Kline & Johnston data, measured 7 ± 1 H):

  | Source | Two-band model | k-ε |
  |---|---|---|
  | Kim & Chen 1987 | 6.3H | 5.2H |
  | Chen 1985 | 6.7H | 5.2H |

  - Chen 1985 also gives 2-D expansion 7.3H (k-ε 6.3H) and pipe expansion 9.6H (k-ε 8.0H; about 9H measured), but recovery is still under-predicted.
  - Chen says the original HLS showed no improvement in confined recirculating flow (Sinder 1982 thesis, not read).
  - Kim 1990 (axisymmetric transonic bump) reports a reversed-flow region at every Mach number tested, whereas several k-ε models predict none at low Mach. Abstract only; it uses a near-wall single-scale model.
  - Klein 2012: NT1/NT2 were the only models to get the pulsed-step reattachment right. Abstract only.
- **(c) Couette:** none found.
- **(d) Channel and pipe:** only Kim & Chen's Laufer channel at Re 30,800, with wall functions and profiles that match the algebraic stress model. No C_f across Re, and no pipe.
- **(e) Why it fell out of use**, as stated in the sources:
  - Sensitive to the initial partition of k (Fabris; Duncan).
  - Constants are not transferable between groups (C_p1 ranges over 0.21, 1.6 and 2.2).
  - Wall functions are needed.
  - The free-shear gains depend on added correction terms.
  - Reasons beyond these: unverified.

**What is untried** (moderate confidence, web search only):
- a two-band model on the NASA hump or the periodic hill;
- any Couette or Couette-core τ/k test;
- a wall-integrated form with no wall distance (all found use wall functions or a y-based near-wall layer; Walters–Cokljat k-kL-ω uses d);
- ν_t from k_P alone.

Not read: HLS 1980 itself, Schiestel 1987, Wilcox's 1988 "Multiscale model", PITM, BHRZ, Clark–Zemach, Klein 2012.

**Sources**
- [Kim & Chen 1987, NASA CR-179222](https://ntrs.nasa.gov/citations/19880003372) (read)
- [Duncan, Liou & Shih 1993, NASA TM-106113](https://ntrs.nasa.gov/citations/19940008912) (read)
- [Chen 1985, NASA CR-178536](https://ntrs.nasa.gov/citations/19860003084) (read)
- [Fabris, Harsha & Edelman 1981, NASA CR-3433](https://ntrs.nasa.gov/citations/19810014878) (read, pp. 19–37, 63–66)
- [Kim 1990, NASA TM-102499](https://ntrs.nasa.gov/citations/19900012646) (abstract)
- [Gul, Yangaz & Sen 2024](https://www.mdpi.com/2076-3417/14/3/1133) (read via fetch)
- [Klein 2012 thesis](https://core.ac.uk/download/40017564.pdf) (abstract snippet; author from a secondary citation, unverified)
- Bibliographic details from search snippets only: Schiestel 1987; Kim & Chen 1989; Kim 1991; Wilcox 1988; Walters & Cokljat 2008; BHRZ 1996; Clark & Zemach 1995; Chaouat & Schiestel 2005.

**Papers to register**

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Hanjalic1980HLS | Hanjalić, K., Launder, B. E. & Schiestel, R. (1980). Multiple-time-scale concepts in turbulent transport modelling. In Turbulent Shear Flows 2 (Bradbury et al., eds.), Springer, 36–49 | doi? | prior_art (I19); not read | wanted |
| Hanjalic1980 (update) | Hanjalić, K. & Launder, B. E. (1980). Sensitizing the dissipation equation to irrotational strains. J. Fluids Eng. 102, 34–40 | 10.1115/1.3240621 | D18; prior_art (I19) | wanted |
| Fabris1981 | Fabris, G., Harsha, P. T. & Edelman, R. B. (1981). Multiple-scale turbulence modeling of boundary layer flows for scramjet applications. NASA CR-3433 | https://ntrs.nasa.gov/citations/19810014878 | prior_art (I19): HLS equations and constants; round jet | wanted (open NTRS, upload) |
| Chen1985 | Chen, C. P. (1985). Multiple-scale turbulence closure modeling of confined recirculating flows. NASA CR-178536 | https://ntrs.nasa.gov/citations/19860003084 | prior_art (I19): step 6.7H | wanted (open NTRS, upload) |
| KimChen1987 | Kim, S.-W. & Chen, C.-P. (1987). A multiple-time-scale turbulence model based on variable partitioning of turbulent kinetic energy spectrum. NASA CR-179222 | https://ntrs.nasa.gov/citations/19880003372 | prior_art (I19): constants; step 6.3H | wanted (open NTRS, upload) |
| KimChen1989 | Kim, S.-W. & Chen, C.-P. (1989). Same title. Numer. Heat Transfer B 16(2), 193–211 (snippet) | 10.1080/10407798908944935 | prior_art (I19); not read | wanted |
| Kim1990 | Kim, S.-W. (1990). Numerical investigation of separated transonic turbulent flows with a multiple-time-scale turbulence model. NASA TM-102499 | https://ntrs.nasa.gov/citations/19900012646 | prior_art (I19); abstract only | wanted (open NTRS) |
| Kim1991 | Kim, S.-W. (1991). Calculation of divergent channel flows with a multiple-time-scale turbulence model. AIAA J. 29, 547 (snippet) | 10.2514/3.10618 | prior_art (I19); not read | wanted |
| Duncan1993 | Duncan, B. S., Liou, W. W. & Shih, T. H. (1993). A multiple-scale turbulence model for incompressible flow. NASA TM-106113 / AIAA 93-0086? (paper number unverified) | https://ntrs.nasa.gov/citations/19940008912 | prior_art (I19): Table 2 jet spreading | wanted (open NTRS, upload) |
| Schiestel1987 | Schiestel, R. (1987). Multiple-time-scale modeling of turbulent flows in one-point closures. Phys. Fluids 30(3), 722–731 | 10.1063/1.866322 | prior_art (I19); not read | wanted |
| Wilcox1988MS | Wilcox, D. C. (1988). Multiscale model for turbulent flows. AIAA J. 26(11), 1311–1320 | 10.2514/3.10042 | prior_art (I19); not read | wanted |
| Walters2008 | Walters, D. K. & Cokljat, D. (2008). A three-equation eddy-viscosity model for RANS simulations of transitional flow. J. Fluids Eng. 130(12), 121401 | 10.1115/1.2979230 | prior_art (I19); not read | wanted |
| Besnard1996 | Besnard, D. C., Harlow, F. H., Rauenzahn, R. M. & Zemach, C. (1996). Spectral transport model for turbulence. Theor. Comput. Fluid Dyn. 8, 1–35 | 10.1007/BF00312400 | prior_art (I19); not read | wanted |
| Clark1995 | Clark, T. T. & Zemach, C. (1995). A spectral model applied to homogeneous turbulence. Phys. Fluids 7(7), 1674–1694 | doi? | prior_art (I19); not read | wanted |
| Chaouat2005 | Chaouat, B. & Schiestel, R. (2005). A new partially integrated transport model for subgrid-scale stresses and dissipation rate for turbulent developing flows. Phys. Fluids 17, 065106 | doi? | prior_art (I19); not read | wanted |
| Klein2012 | Klein, T. S.? (2012). The development and application of two-time-scale turbulence models for non-equilibrium flows. PhD thesis, Univ. of Manchester (author unverified) | https://core.ac.uk/download/40017564.pdf | prior_art (I19); abstract only | wanted |
| Gul2024 | Gul, M. Z., Yangaz, M. U. & Sen, S. (2024). A two-time-scale turbulence model and its application in free shear flows. Appl. Sci. 14(3), 1133 | 10.3390/app14031133 | prior_art (I19): k-ε-τ round/plane claim | wanted (open access) |
