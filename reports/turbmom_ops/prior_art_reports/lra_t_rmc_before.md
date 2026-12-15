# Prior art, stage BEFORE: realizable operator memory (RMC) for DERIV_LRA_T 9.12(c), commit 2772267 (prior-art agent, summary)

Source read: Bowman, Krommes & Ottaviani 1993 (BKO93), author PDF pp. 1-18 (Secs. I-IV); appendices not read. Others
abstracts only.

## (1) How θ is built
- **One field (pp. 13-14).**
  - C(t,t′) = C^{1/2}(t) r(t,t′) C^{1/2*}(t′), with r = R + R* (eqs. 61-62).
  - Theorem 2 (eq. 63): r is PSD if and only if Re η ≥ 0 almost everywhere.
  - RMC (eqs. 66a-e): ∂_tΘ_kpq + [η_k + P(η_p) + P(η_q)]Θ_kpq = C_p^{1/2}C_q^{1/2}, with P(η) = Re η·H(Re η) + i Im η.
  - In steady state with Re η ≥ 0, the RMC equals the EDQNM (p. 16).
- **Many fields (Sec. III E, pp. 16-17, eqs. 76-86).**
  - The species index may be inhomogeneous.
  - η̄ = S^{-1} η S, with S = C^{1/2}.
  - Realisability holds when the Hermitian part of η̄ is PSD (eq. 82).
  - P clips the negative eigenvalues of the Hermitian part to zero and keeps the anti-Hermitian part.
  - Θ is a tensor with n⁶ entries per triad.
- Realisability is not stability. The covariance equation uses the unclipped η, so no steady state need exist.

## (2) Inhomogeneous shear flow
RMC has been applied to three-wave models and to homogeneous plasma drift-wave turbulence. Frederiksen & O'Kane's
MIC (2018, flow over topography) and EDMAC (2024, Rossby waves) are the nearest. No channel or boundary-layer
application was found (medium certainty, shallow search).

## (3) Conservation
All quadratic invariants are conserved when the same Θ appears in damping and noise (p. 17, item d; App. A not read).
This needs the coupling symmetry of eq. 12. Whether a y-grid discretisation satisfies it is the agent's inference,
not the paper's.

## (4) Novelty
- The realisable operator Markovian memory is published (BKO93): N1.
- Its use as the fuller version of a scalar-memory wall-grid closure: N2, shallow.
- The RMC memory is exponential in the current η: a Markovian replacement for the LRA response, not an extension of it.

Sources:
- BKO93: https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf
- Bowman & Krommes 1997: https://www.math.ualberta.ca/~bowman/publications/rmc2.pdf (not read)
- Hu, Krommes & Bowman 1997: https://www.osti.gov/biblio/565323 (abstract)
- Frederiksen & O'Kane 2018: arXiv:1804.08894, doi 10.1017/jfm.2018.784 (abstract)
- Frederiksen & O'Kane 2024: arXiv:2407.10129, Fluids 9, 116 (abstract)
