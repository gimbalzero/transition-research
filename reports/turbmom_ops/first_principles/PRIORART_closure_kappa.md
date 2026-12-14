# Prior art (BEFORE, commit 335b749): closing an LRA/DIA two-point closure in the log layer to predict kappa
Summary of the turbmom-prior-art report of 2026-12-14. Novelty N2, confidence low, depth shallow (abstracts and
partial reads).

1. **No closure of the DIA/LRA/TFM/EDQNM family has been solved forward in a wall flow to give kappa.**
   - Formulations only: Kraichnan 1964 (Phys. Fluids 7, 1048), Kraichnan 1972 (JFM 56, 287).
   - Canuto et al. 1990 (JFM 211, 1): a channel spectrum with a fitted anisotropy.
   - Bertoglio & Jeandel 1987: transfer term only.
   - Ariki 2019 (arXiv:1801.10435): an a-priori stress relation; no kappa.
   - Farrell et al. 2016 (JFM 809): kappa = 0.77 from an RNL model (not a closure of this family).
   - Zambrano & Duraisamy 2026 (JFM 1034 A12, arXiv:2511.00669): a physical-space EDQNM-type closure, tested on
     isotropic turbulence only.
   - Not found: the self-similar form R = k^-2 r(ky, ky').
2. **Realisability.** Markovian closures with linear terms can be non-realisable.
   - Bowman, Krommes & Ottaviani 1993 (Phys. Fluids B 5, 3558): the realizable Markovian closure (RMC).
   - Frederiksen & O'Kane (arXiv:1804.08894; arXiv:2407.10129): QDIA-based inhomogeneous Markovian closures.
   - None has been applied to wall-normal inhomogeneity.
3. **Sink and tail.**
   - Kraichnan 1976 (J. Atmos. Sci. 33, 1521) and Kraichnan 1987 (Complex Systems 1, 805): the spectral and
     distant-interaction eddy viscosity.
   - Unverified: Chollet & Lesieur 1981; Lamballais, Métais & Lesieur 1998.
   - Not used inside a wall-bounded two-point closure, as far as found.
4. **Response under shear.** Yoshida, Ishihara & Kaneda 2003 assume S T_tau << 1 and a G negligible for
   tau >> T_tau, and list these among the causes of their C1 discrepancy. No analysis of G failing to decay at
   S tau ~ 1 was found.

Open-access copies: tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf (YIK 2003);
math.ualberta.ca/~bowman/publications/rmc1.pdf (BKO 1993); the arXiv numbers above.
