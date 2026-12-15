# Prior art, stage BEFORE: DERIV_LRA_T 9.8, rival (a‴) (commit 9210784; prior-art agent report, verbatim summary)

Item: a one-time Lyapunov closure whose triad memory θ_kpq = ∫ g_k g_p g_q dτ uses the LRA's own non-exponential
response g. Diagnostic θ_true/θ_exp ≈ 5.25 (9.7).

## Known, isotropic turbulence
- **Markovianized LRA (MLRA)**, Gotoh, Kaneda & Bekki 1988 (not read). Gotoh, Rogallo & Herring 1992 (pp. 129-142 read) call it Galilean invariant, free of adjustable parameters, and realizable (p. 139). They state "MLRA is equivalent to LRA when the turbulence is steady" (p. 142). That is the a‴ structure.
- **Kitamura 2020**, JFM 898 A8 (abstract only): a single-time Markovianized LRA with G = exp(−C₁τ − C₂τ²/2), C₁ and C₂ taken from the exact short-time behaviour.
- **Bowman, Krommes & Ottaviani 1993:** the DIA-based EDQNM; in steady state θ = 1/Ση. That is rival (a″).
- **Bos & Bertoglio 2006** (read in full): EDQNM with the rate from the Lagrangian integral time (an exponential of equal area). Gives C_K = 1.73.

## Known factors
- Gotoh & Kaneda 1988, table p. 241 (inertial range):
  - θ from the LRA response integral: K = 2.47;
  - the LRA rate in DSTA form: K = 2.95;
  - an eddy-viscosity rate: K = 1.74;
  - exact LRA: K_o = 1.72.
  Good constants come from compensating errors.
- No published θ_true/θ_exp ratio near 5 was found. The Gaussian start is published (GRH 1992, p. 142).

## Known failures
- At low Re, MLRA Lagrangian correlations decay more slowly than DNS: too much memory (GRH 1992, figs. 15-16).
- Current-time-FDT EDQNM is nonrealizable with linear wave terms (Bowman et al. 1993); EDMAC and MIC address this (Frederiksen et al.).
- EDQNM for homogeneous shear needs quantitative improvement (Mons, Cambon & Sagaut 2016; Zhu et al. 2017; abstracts only).

## Untried (medium-low confidence)
No MLRA-type closure has been found applied to inhomogeneous wall-bounded shear or the log layer with κ as output. Not
read, and could change this: Gotoh, Kaneda & Bekki 1988 and Kitamura 2020 in full.

## Novelty
- The structure: N1 for isotropic turbulence.
- The application to the wall-grid log layer: N2.
- The ratio diagnostic: N2.
- Depth shallow, confidence medium.

## Correction (follow-up by the same agent, 2026-12-15)
The K = 2.47 row is the distant-interaction algorithm (DSTA) with the LRA θ, not the LRA triad memory. Its θ is the
per-mode θ(q) = ∫ G² ds (eq. 7, p. 233), and the paper attributes the difference from 1.72 to the DSTA's
extrapolation, not to θ (pp. 238-239). The MLRA of Gotoh, Kaneda & Bekki 1988 keeps the full LRA triad structure. It
is equivalent to the LRA in steady turbulence (GRH 1992, p. 142), which is consistent with K_o ≈ 1.72. The "Known
factors" line above should read "DSTA with the LRA θ gives K = 2.47".
