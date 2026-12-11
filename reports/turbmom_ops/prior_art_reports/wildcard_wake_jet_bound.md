# Prior-art report: bound on the wake/plane-jet spreading ratio (line `wildcard`, 2026-12-11, at fd914ef)

Stored verbatim from the `turbmom-prior-art` agent. Sources listed as read were opened and quoted; the Gaps list was not.

## Prior art: a bound on S_wake/S_planejet over all local eddy-viscosity and mixing-length shape laws (wildcard line, at fd914ef)

**Already known?** I found no publication of the class bound itself: the claim that S_wake/S_jet lies strictly in (1/4, 1/2) for every local shape law scaled on U_s and y_half. Two narrower things are published and I read them:
- **The constant-ν_T case.** Pope's uniform-viscosity solutions give a separate R_T for each flow. With his numbers the plane wake needs roughly half the jet's R_T, so roughly twice the ν_T/(U_s y_half).
- **The mixing-length case.** Schlichting (1942 lectures, NACA TM 1218) states that the mixing-length constant must differ between the wake and the jet boundary.

These two cases fall inside your class. The general bound appears untried. My confidence is moderate, because Townsend, Tennekes & Lumley, Rodi and George could not be opened (see Gaps).

**In what form (each item opened and read)**
- **Plane jet, uniform ν_T** (Stern lecture notes on Pope ch. 5, Part 1, pp. 27–31). The notes define "dy_{1/2}/dx = S ≈ 0.1" and "α = √(S/(4ν̂_t))" (eq. 13), giving "f = sech²(αξ)". With "α ≈ 0.88" this yields "R_T = 1/ν̂_t … ≈ 31 Using S = 0.1". So S_jet·R_T = 4α² = 3.107, with α = asinh 1. The notes print the S–ν̂_t relation in a garbled form; this value is my own check of it.
- **Plane wake, small deficit, uniform ν_T** (same notes, Part 2, pp. 7–15). The definition is "S ≡ (U_c/U_s) dy_{1/2}/dx" (eq. 11), with ν_t = ν̂_t U_s y_{1/2}. The solution is "f(ξ) = exp(−ln2 ξ²)" and "1/ν̂_t = 2 ln2/S = R_T". This matches Pope eq. 5.252, visible on a scanned page of the book at p. 151. So S_wake·R_T = 1.386.
- **Ratio at equal R_T (my arithmetic, not stated in any source):** 1.386/3.107 = 0.446. This is inside your interval.
- **Measured wake spreading.** The notes (p. 15) give "circular cylinder, symmetric foil, and thin rectangular plate: S = 0.093, 0.103, and 0.075"; the adjacent figure 5.26 cites Wygnanski et al. (1986). Against S_jet ≈ 0.1, the measured ratio is 0.75–1.03 (my arithmetic). The implied wake R_T is 13.5–18.5, against 31 for the jet.
- **Mixing length l = βb** (Schlichting 1949, ch. XIX, pp. 56–61, 65):
  - Plane wake: "f = (1/9)(B/2β²)(1−η^{3/2})²", "B = √10 β" (eq. 19.34) and eq. 19.35, with "β = l/b = 0.207".
  - Jet boundary (mixing layer): "l/b = 0.0682 (19.48). It is striking that here the ratio l/b is essentially smaller than for the wake."
  - Plane jet (Tollmien): Schlichting calls the calculation "rather troublesome" and gives no l/b in what I read. So I could not compute a published equal-β wake/jet ratio.
  - My own arithmetic (unverified) from eq. 19.35: S_wake = 3.97β², which is 0.17 at β = 0.207. That is well above Pope's 0.075–0.103. Check this before using it.
- **Transport models on the same flows** (Bardina, Huang & Coakley 1997, pp. 29 and 37). These models are not in your local class.
  - Plane jet: experiment "0.100–0.110"; k-ε 0.108; k-ω "0.092–0.132"; SST 0.112; S-A 0.143.
  - Far wake: experiment "0.365" (Fage & Falkner); k-ε 0.255; k-ω "0.209–0.494"; SST "0.257–0.260"; S-A 0.339. The report says k-ε and SST "underpredict the experimental spreading rate by 30%".
  - The wake rate here is a different measure, S = η_0.5 − η_0 with "η = y(ρU∞/Dx)^{1/2}", not Pope's S. I did not convert it, because the printed η is not dimensionless as written.
  - Every fixed-constant model's wake/jet ratio comes out about 0.66–0.70 of the measured ratio. k-ω, through its free-stream ω dependence, spans both sides.

**Known failures and criticisms**
- The constant-ν_T profiles miss the edge, because the true ν_t falls to zero there (Part 1, p. 17).
- The wake keeps a memory of its initial conditions: Part 2, p. 15 concludes "self-similarity achieved, albeit retaining effects from IC." The axisymmetric-wake S ranges from 0.064 to 0.8 depending on the body (Pope Table 5.3, scanned p. 153).
- Fixed-constant two-equation models under-spread the far wake by about 30% while getting the jet right (Bardina et al.).

**Untried, as far as I can tell**
- A sup/inf bound on the ratio over the whole local class T. I found no counterexample inside the class.
- Neither source I read pairs a wake and a jet under one mixing-length β. That pairing (Schlichting's 1/9-power wake profile against Tollmien's plane jet) is the obvious first test of whether the bound holds for every member.

**Gaps (could not open; anything about them is unverified):**
- Townsend (1956/1976): R_T per flow.
- Tennekes & Lumley (1972).
- Wilcox's book tables.
- Pope (2000) in full: only scanned pp. 151–153 and figures, via the notes. Copies on non-publisher sites looked unlawful, so I did not use them.
- Rodi (1972/1975), George (1989), Görtler (1942) original, Tollmien (1926).
- Hutchinson et al. (2021, arXiv:2101.08550): open, but not read.
- The NTRS file 19730019428 (an SP-321 paper): seen in a search, not opened.

**Sources (all read)**
- F. Stern, "Chapter 7: Free Shear Flows (Pope), Part 1", Univ. of Iowa lecture notes, undated: https://stern.lab.uiowa.edu/sites/stern.lab.uiowa.edu/files/2025-11/Chapter-7-Free-Shear-Flows-Part-1-final.pdf
- Same, Part 2: https://stern.lab.uiowa.edu/sites/stern.lab.uiowa.edu/files/2025-09/Chapter-7-Free-Shear-Flows-Part-2_final.pdf
- Bardina, Huang & Coakley (1997), NASA TM-110446: https://ntrs.nasa.gov/citations/19970017828
- Schlichting (1949), NACA TM-1218: https://ntrs.nasa.gov/citations/20050040758

**Papers to register**
| SternPope7a | Stern, F. (n.d.). Chapter 7: Free Shear Flows: Jets, Mixing Layers and Wakes (Pope), Part 1: Round and 2D Jets. Univ. of Iowa lecture notes (reproduces Pope 2000 ch. 5) | https://stern.lab.uiowa.edu/sites/stern.lab.uiowa.edu/files/2025-11/Chapter-7-Free-Shear-Flows-Part-1-final.pdf | prior_art (wake/jet ratio bound): uniform-ν_T plane jet, S·R_T = 4 asinh²1, R_T ≈ 31 | ? |
| SternPope7b | Stern, F. (n.d.). Chapter 7 … Part 2: Plane Mixing Layer and Plane Wake. Univ. of Iowa lecture notes (includes scans of Pope 2000 pp. 151–153) | https://stern.lab.uiowa.edu/sites/stern.lab.uiowa.edu/files/2025-09/Chapter-7-Free-Shear-Flows-Part-2_final.pdf | prior_art (wake/jet ratio bound): wake S definition, R_T = 2 ln2/S, measured S = 0.075–0.103 | ? |
| Bardina1997 | Bardina, J. E., Huang, P. G. & Coakley, T. J. (1997). Turbulence Modeling Validation, Testing, and Development. NASA TM-110446 | https://ntrs.nasa.gov/citations/19970017828 | prior_art (wake/jet ratio bound): k-ε/k-ω/SST/S-A plane-jet and far-wake spreading rates | ? |
| Schlichting1949 | Schlichting, H. (1949). Lecture Series "Boundary Layer Theory", Part II – Turbulent Flows. NACA TM-1218 (transl. of 1941/42 lectures) | https://ntrs.nasa.gov/citations/20050040758 | prior_art (wake/jet ratio bound): mixing-length wake β = 0.207 vs jet boundary l/b = 0.0682 (ch. XIX) | ? |
