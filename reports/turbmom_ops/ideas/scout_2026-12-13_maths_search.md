# Scout: independent search of mathematics for closure methods (2026-12-13, owner request)

Stored verbatim. Commit searched: 1d36e73. The report is the scout's own; items it marks as from memory or from search results are unverified.

I found three methods worth trying, plus two more worth reading first. None of them has yet given a parameter-free Reynolds stress for homogeneous shear: where a parameter-free theory has been applied to shear, it missed by tens of percent.

No file was edited. Two papers were read in full text and two more as page or abstract text; everything else rests on search-result snippets or memory, and each item says which. I ran no computation on committed data, so I report no anomalies. Downloaded PDF text is in /tmp/claude-0/s/755704392552/scratchpad/dl1, dl2 and dl3.

## Ranked list

**1. Lagrangian renormalized approximation (Kaneda's LRA) and its Lagrangian relatives (ALHDIA, SBALHDIA).**
- (1) Kaneda 1981, J. Fluid Mech. 107 (from memory). The shear application is Yoshida, Ishihara & Kaneda 2003, Phys. Fluids 15, 2385, DOI 10.1063/1.1588307, full text read. The DNS companion is Ishihara, Yoshida & Kaneda 2002, Phys. Rev. Lett. 88, 154501, full text read.
- (2) Results:
  - It has no adjustable parameter and gives a Kolmogorov constant K_o = 1.72. The 2003 paper says only three closures have this property: ALHDIA, SBALHDIA and the LRA.
  - Applied to shear, but only in the inertial range: the spectrum is K41 plus a correction linear in S, fixed by two constants A1 and A2.
  - LRA gives A1 = -0.120±0.002 and A2 = 0.009±0.014. DNS gives A1 = -0.15 to -0.16 and A2 = -0.40 to -0.48.
  - The derived coefficient of the uv cross-spectrum is C1 = 0.26, against 0.14-0.16 measured.
  - So the best parameter-free closure misses the shear-induced anisotropy by 25% (A1), 60-80% (C1), and almost entirely on A2. The authors also say the estimate is sensitive to how wide the inertial range is.
- (3) Step for your equation: make N the LRA's own nonlinear term. That is a damping built from the Lagrangian response function, plus a re-injection built from pairs of R across triads, which is anisotropic because R is. It replaces your uniform isotropic replacement and its fitted rate. Output: uu, vv, ww and -uv over q2, and eps/(S q2), for Rogers and Moin.
  - A cheaper version would turn your fitted constant (about 1.8 in LOOP7) into a derived number. Compute, inside isotropic LRA, the decay rate of a weak large-scale anisotropy divided by eps/k, and compare it with 1.8.
- (4) Cost: high. Full LRA in shear needs two-time, three-dimensional triad integrals; the Markovian version of the return-to-isotropy test is about a day of coding, not two hours. Risk: the inertial-range misses above suggest -uv may still come out tens of percent off.
- (5) Prior use: only the inertial-range work above. I found no LRA computation of the energy-containing stress ratios in homogeneous shear.
  - From memory, unverified: Herring 1974 (Phys. Fluids 17, 859) computed return to isotropy with DIA and the test-field model. Weinstock 1981 (J. Fluid Mech. 105) derived the slow pressure-strain from a closure. Both are prior art for "derive the Rotta constant".

**2. Realizable Markovian closure (plasma physics: Bowman, Krommes & Ottaviani 1993).**
- (1) Phys. Fluids B 5, 3558, full text read (www.math.ualberta.ca/~bowman/publications/rmc1.pdf). Part II, Bowman & Krommes 1997, Phys. Plasmas, applies it to anisotropic drift waves and adds a realizable test-field model (search result only).
- (2) Results:
  - The abstract shows that a form of EDQNM (the common simplified two-point closure) can give negative or even divergent energies when the linear operator carries waves.
  - The remedy renormalizes both the frequency and the damping from the closure itself, with a fluctuation-dissipation ansatz. It rests on an underlying Langevin equation, so a positive R is guaranteed by construction.
  - The paper notes that the common fluid EDQNM keeps Galilean invariance only through an adjustable coefficient. A version without that coefficient inherits the direct-interaction approximation's failure under random sweeping.
  - It has been applied to plasma and geophysical (Rossby-wave) systems, not to shear turbulence.
- (3) Step: build N as the exact statistic of an auxiliary Langevin model whose damping and noise come from L and R. Energy conservation and positivity then hold for any non-normal L, including your unstable-L curved cases, where maximum growth failed. Output: the same ratios as item 1, plus the Holloway and Tavoularis cases. It is the realizable framework to build item 1 in, not an independent source of a number.
- (4) Cost: medium-high. Risk: no constant appears only if you accept the sweeping error; removing that error brings back one constant, the test-field coefficient.
- (5) Prior use: not in shear or wall flows, to my knowledge. The closest is the realizable anisotropic closure for Rossby waves (Fluids 9, 116, 2024, doi.org/10.3390/fluids9050116, search result only).

**3. Statistical energy conservation and the modified quasilinear Gaussian closure (Majda; Sapsis & Majda; climate and UQ mathematics).**
- (1) Sapsis & Majda 2013: Physica D (original closure) and PNAS 110, 13705. Majda 2015, PNAS, "A statistical energy conservation principle for inhomogeneous turbulent dynamical systems". All from search results; I did not open the PDFs.
- (2) Results: this is your structure exactly. The nonlinear term is an energy-conserving damping plus a positive noise acting on the covariance from the linear operator. Its coefficients use exact statistical relations at statistical equilibrium and are calibrated on the unperturbed mean and covariance. In baroclinic ocean models, 252 modes captured the energy and heat-flux response.
- (3) Step: read it as prior art for LOOP2 to LOOP7 before anything else, and take its rule for splitting energy between damping and noise. In homogeneous shear there is no unperturbed equilibrium to calibrate on; isotropic turbulence could play that role. That gives the weak-shear response, -uv/q2 against S q2/eps.
- (4) Cost: low to read; medium to apply. Risk: its constants are calibrated, so used honestly it supplies structure, not a parameter-free number.
- (5) Prior use: ocean and atmosphere models. Shear or wall flows: not found.

**4. Renormalization-group "derived" constants (Yakhot & Orszag 1986; Rubinstein & Barton 1990).**
- (1) Yakhot & Orszag 1986, J. Sci. Comput. 1, 3 (from memory). Rubinstein & Barton 1990, Phys. Fluids A 2, 1472, DOI 10.1063/1.857595 (NASA record via search, ntrs.nasa.gov/citations/19900056956).
- (2) Results:
  - From memory: K_o = 1.617 and C_mu = 0.0845.
  - Rubinstein and Barton derived a nonlinear algebraic stress model from the renormalization group. The NASA record says all its constants come from the procedure, with no adjustable constants, and that it allows unequal normal stresses.
  - Known failure: a 1991 ICASE report (Speziale, Gatski & Fitzmaurice, search snippet; the PDF is scanned and I could not read it) says the RNG models "performed poorly in homogeneous shear flow" against older empirical models.
  - Eyink 1994 (Phys. Fluids 6, 3063, from memory) criticises the expansion itself: it is run at a parameter value of 4 that is not small.
- (3) Step: none new. Its value is as a documented negative: a parameter-free derivation that already fails your rows.
- (5) Prior use: yes, in homogeneous shear, by Speziale and co-workers.

**5. Functional renormalization group (Canet, Delamotte, Wschebor and others).**
- (1) Canet 2022, J. Fluid Mech. Perspectives "Functional renormalisation group for turbulence", arXiv 2205.01427, read via ar5iv.
- (2) Results:
  - At leading order it gives C_K about 1.572, against experiments about 1.52±0.30.
  - It gives an analytic expression for multi-point, multi-time correlations that is exact at large wavenumbers.
  - The time decay is Gaussian in wavenumber times time. From a search snippet, its coefficient is not universal; from memory, the decay is set by sweeping.
  - Leading order gives no intermittency correction.
  - In Canet's own words, "all the results obtained so far with FRG concern stationary, homogeneous and isotropic turbulence."
- (3) Step: only indirect. It says mode decorrelation at large wavenumber is sweeping, which moves no energy. That supports the sweeping weakness already flagged for LOOP4, and says decorrelation must not be used as a scrambling rate. No shear number is available without extending the method to anisotropic forcing.
- (4) Cost: research-level. Risk: very high.
- (5) Prior use in shear or wall flows: none, per the review.

## Not promising, and why

- **Mori-Zwanzig and optimal prediction.** Parish & Duraisamy, arXiv 1611.03311 and 1611.02143 (search results); Stinis 2015, Proc. R. Soc. A (search mention). It works for subgrid terms in large-eddy simulation. The parameter-free "t-model" in practice needs renormalized coefficients, and its memory length is set heuristically. It projects onto resolved modes, not onto the second-moment equation for R, and the projection needs a Gaussian measure that is itself the unknown.
- **Random-matrix and free-probability methods for non-normal operators.** Translated, the averaged resolvent of L plus a large random coupling obeys the self-consistent Born equations. That is the direct-interaction approximation for Kraichnan's random-coupling model. It adds realisability but leaves the coupling strength free, which is your missing rate.
- **Maximum entropy or maximum caliber on second moments.** It returns a Gaussian, so the triple-correlation part of N is zero (quasi-normal). Adding higher-moment constraints brings the closure problem back.
- **Large deviations and instantons; Koopman and transfer operators.** The first targets the tails of the distribution, not means. The second is data-driven and needs time-resolved DNS, which is not committed.
- **Homogenisation and anisotropic-kinetic-alpha eddy viscosity** (Dubrulle & Frisch 1991, from memory). These need a scale separation that shear turbulence lacks.
- **Lie-group statistical symmetries** (Oberlack). They give the form of scaling laws with free group constants, never the constants. The new "statistical" symmetries are disputed as unphysical: Frewer, Khujadze & Foysi, arXiv 1412.3061; Frewer & Khujadze, arXiv 2202.04635 (search results).
- **Exact scale-by-scale relations in shear** (Casciola et al. 2003, J. Fluid Mech., from memory). They are budgets, not closures. The k^-7/3 cross-spectrum law is dimensional, and its coefficient is exactly what LRA misses (item 1).
- **Onsager-type anomalous dissipation and convex integration** (Isett 2018; Buckmaster & Vicol 2019, Annals; from memory). They show inviscid consistency does not select solutions. That fits your finding but gives no constructive rule.
- **Response theory for non-equilibrium steady states** (Ruelle). It needs the statistics of an unperturbed state. For weak shear about isotropic turbulence it reduces to Yoshizawa's two-scale direct-interaction approximation. That is the same family as the direct-interaction approximation you listed, and I could not verify its derived constants.

## Close prior art for your own model

Weinstock 2013, J. Fluid Mech. 727, 256 (journal page opened; the DOI there shows as 10.1017/jfm.2014.13, with a 2018 erratum). It is a "nonlinear extension of the linear RDT equation" with a spectral Rotta-type closure of the slow pressure-strain, compared with homogeneous-shear DNS. This is very near LOOP2, LOOP5 and LOOP7, and the prior-art agent should check it.

Mons, Cambon & Sagaut 2016, J. Fluid Mech. 788, 147, is an anisotropic EDQNM for homogeneous shear (search result only; HAL blocked me). It would show whether an anisotropic re-injection removes the -uv shortfall. I could not get its numbers.

## Anomalies and signs the frame may be wrong

- **No data anomalies:** I checked no committed data, so I report none.
- **The three exact constraints do not select N.** Energy conservation, positive R and mean consistency are met along the whole rate scan of LOOP2 to LOOP7. Your own diagnostic tables already show this. Any candidate needs a fourth, independent principle; it cannot come from those three.
- **A scale for "how close is close".** The only parameter-free Lagrangian closure applied to shear (item 1) misses the inertial-range shear anisotropy by 25% to 80%, and RNG is reported to do poorly in homogeneous shear. A 16-33% shortfall in -uv/q2 is therefore about the size of error the best parameter-free closures have shown so far.

## Recommendation

1. Try first: derive the return-to-isotropy (Rotta-like) constant inside the parameter-free Lagrangian renormalized approximation and compare it with your fitted 1.806. Build it within the realizable Markovian framework of item 2 so that R stays positive.
2. It is the only route found that would turn your one calibrated number into a derived one, and it is testable before any shear run.
3. Before that, read Weinstock 2013 and Sapsis & Majda 2013 as prior art for the hand-over form, since both are close to it.

## Sources
- [Yoshida, Ishihara & Kaneda 2003, Phys. Fluids (Tsukuba repository)](https://tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf), full text read
- [Ishihara, Yoshida & Kaneda 2002, PRL (Tsukuba repository)](https://tsukuba.repo.nii.ac.jp/record/17385/files/PRL_88-15.pdf), full text read
- [Canet 2022, arXiv 2205.01427](https://ar5iv.labs.arxiv.org/html/2205.01427), read
- [Bowman, Krommes & Ottaviani 1993](https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf), full text read
- [Weinstock 2013, J. Fluid Mech.](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/analytical-theory-of-homogeneous-mean-shear-turbulence/7B11B133289ED53EECC4E3D032B0C512), page read
- [Rubinstein & Barton 1990, NTRS record](https://ntrs.nasa.gov/citations/19900056956), search result
- [Sapsis & Majda 2013, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC3752260), search result
- [Majda 2015, PNAS](https://math.nyu.edu/faculty/majda/pdfFiles/2014%20updates/2015/A%20Statistical%20Energy%20Conservation%20Principle%20for%20Inhomogeneous%20Turbulent%20Dynamical%20Systems.pdf), search result
- [Parish & Duraisamy, arXiv 1611.03311](https://arxiv.org/abs/1611.03311v1), search result
- [Parish & Duraisamy, arXiv 1611.02143](https://arxiv.org/abs/1611.02143), search result
- [Frewer, Khujadze & Foysi, arXiv 1412.3061](https://arxiv.org/abs/1412.3061v2), search result
- [Frewer & Khujadze, arXiv 2202.04635](https://arxiv.org/pdf/2202.04635), search result
- [Mons, Cambon & Sagaut 2016, J. Fluid Mech.](https://cambridge.org/core/journals/journal-of-fluid-mechanics/article/spectral-model-for-homogeneous-sheardriven-anisotropic-turbulence-in-terms-of-spherically-averaged-descriptors/51B532EB6BC8B4B6004F3C6A1038A0A1), search result
- [Realizable anisotropic closure for Rossby waves, Fluids 2024](https://doi.org/10.3390/fluids9050116), search result