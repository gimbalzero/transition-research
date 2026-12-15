## Prior art, stage BEFORE: operator-projected scalar memory (DERIV_LRA_T 9.17), commit 0baab61

The search was shallow. One source was read in full: Godeferd 2012, 12 pp. Three were read in part: Hammett & Bowman 2002 pp. 1-8, Cambon & Rubinstein 2006 pp. 5-14, and Frederiksen, Kitsios & O'Kane 2024 pp. 9-14. The HAL copies of Mons et al. 2016 and Briard et al. are behind a bot wall. The BKO93 findings come from the earlier report (`prior_art_reports/lra_t_rmc_before.md`).

**Already known?**
- **The Jensen bias.** That m ≥ g, and that ln m = −⟨λ⟩τ + ½Var(λ)τ² + O(τ³), is standard mathematics: Jensen's inequality and the second cumulant of the generalized cumulant expansion. The cumulant expansion is usually credited to Kubo 1962 (unverified). I found no turbulence-closure paper that names this as a bias of the scalar eddy-damped memory. The nearest is Hammett & Bowman 2002, who show that a single Markovian rate misrepresents the two-time correlation when two rates differ (decorrelation rate η_C ≠ decay rate η, eqs. 17-22). That is a related bias of single-rate reduction, but it is not the same one: their rates are noise against response, not a spread over components or profile.
- **Tensor or matrix response kept, instead of a scalar.** This is published in several forms:
  - DIA itself uses a tensor G_ij. Kraichnan 1964 (diagonalizing approximation) assumes the response is diagonal in one orthonormal basis that satisfies the boundary conditions, which is the lemma's commuting-diagonal hypothesis (abstract only).
  - BKO93's multi-field RMC uses a matrix η̄ and a Θ tensor.
  - Frederiksen's QDIA (1999; 2017 J. Math. Phys.) keeps the off-diagonal response at first order, and the multi-field QDIA (2012a) has covariance matrices diagonal in spectral space (review p. 9).
- **Linear operator exact in the response, times a scalar isotropic eddy damping.** This is the EDQNM2 of Cambon and co-workers for rotation and stratification. In Godeferd 2012 eq. 12 the triad time is ϑ_kpq(1 + 2iϑ_kpq Ω(εk∥/k + ε′p∥/p + ε″q∥/q)): the wave propagator is exact in the eigenmode basis and the damping is one scalar. This operator is normal, so there is no lift-up. For shear, Cambon & Rubinstein 2006 keep the exact linear RDT terms and close the triple correlations by anisotropic EDQNM (p. 11). Mons, Cambon & Sagaut 2016 reportedly neglect mean-gradient effects in the triple-correlation relaxation (unverified, from memory). Anisotropic LRA (Yoshida, Ishihara & Kaneda 2003) expands the response linearly about isotropy (already registered).

**In what form.**
- EDQNM2: scalar ϑ_kpq = 1/(μ_k+μ_p+μ_q), with the linear phase added as an imaginary part.
- RMC: matrix Θ built from P(η̄).
- None found uses an energy-weighted trace of the full non-normal Lagrangian response, lift-up included, as the scalar memory in an LRA triad θ.

**Known failures and criticisms.**
- Single-rate Markovian closures fail when the noise is not white (Hammett & Bowman).
- EDQNM loses realizability with waves or negative η (BKO93). The P operator is the remedy, which parallels the item's own θ < 0 check: m need not be positive when the response is non-normal.
- A single-tensor anisotropy description cannot match both the short-time (RDT) and the long-time (linear response) limits (Cambon & Rubinstein 2006, pp. 13-14).
- Eulerian DIA has a sweeping defect (registered earlier).

**What is untried** (low to medium confidence): the scalar projection m(τ) = tr(W·response·R)/tr(W R) with lift-up, solved self-consistently with R in a wall-normal-inhomogeneous log-layer LRA. Nearest work not excluded.

**Sources**
- Hammett, G. W. & Bowman, J. C. (2002). Non-white noise and a multiple-rate Markovian closure theory for turbulence. arXiv:physics/0203031 (submitted to Phys. Fluids; final venue unverified). https://arxiv.org/abs/physics/0203031
- Godeferd, F. S. (2012). Relating statistics to dynamics in axisymmetric homogeneous turbulence. arXiv:1202.1970 (venue unverified). https://arxiv.org/abs/1202.1970
- Cambon, C. & Rubinstein, R. (2006). Phys. Fluids 18, 085106. https://ntrs.nasa.gov/citations/20080015736
- Frederiksen, J. S. (2017). Quasi-diagonal inhomogeneous closure for classical and quantum statistical dynamics. doi 10.1063/1.5006938 (abstract). https://arxiv.org/abs/1704.03807
- Kraichnan, R. H. (1964). Diagonalizing approximation for inhomogeneous turbulence. Phys. Fluids 7, 1169-1177. doi 10.1063/1.1711358 (abstract)
- Frederiksen, Kitsios & O'Kane (2024), arXiv:2407.10085; Bowman, Krommes & Ottaviani 1993 (already registered)
- Unverified, from memory: Kubo 1962 (J. Phys. Soc. Jpn 17, 1100); Cambon & Jacquin 1989 (JFM 202, 295); Cambon, Jacquin & Lubrano 1992 (Phys. Fluids A 4, 812); Cambon, Mansour & Godeferd 1997 (JFM 337, 303).

**Entry for `prior_art.md`:** **LRA-T 9.17 BEFORE (operator-projected memory).** The Jensen/cumulant bias is standard mathematics and was not found named as a closure bias. The tensor response is published in DIA, QDIA and multi-field RMC. "Exact linear operator × scalar eddy damping" is EDQNM2 (Cambon; Godeferd 2012 eq. 12). The trace projection with lift-up in a log-layer LRA θ was not found. N2, shallow.

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Cambon's EDQNM2 (Cambon, Mansour & Godeferd 1997; Godeferd 2012): exact linear propagator times scalar isotropic eddy damping in the triad time; and BKO 1993 multi-field RMC (matrix memory)
difference: energy-weighted trace of the full non-normal Lagrangian response (lift-up included) as a scalar memory in an inhomogeneous log-layer LRA θ, motivated by a Jensen bound; nearest work not excluded
would_change: a shear-flow EDQNM/LRA paper (e.g. Cambon, Jacquin & Lubrano 1992 or Mons et al. 2016) that builds the triad time from the RDT Green tensor's trace or energy projection would move this to N1
```
Other parts: the Jensen and cumulant statement on its own is N1 at most, since it is the generic mathematical fact. The self-consistent (R, m) iteration is N2.
