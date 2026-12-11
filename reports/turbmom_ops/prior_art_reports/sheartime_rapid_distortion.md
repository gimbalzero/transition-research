# Prior-art report: backlog I11, short-horizon (rapid-distortion) gain

Stored verbatim (agent report, 2026-12-11, main at 525d3cf). Each source is marked with how much of it was read.

## Prior-art check: I11, the short-horizon (rapid-distortion) gain idea (main at 525d3cf)

I read `CLAUDE.md`/`AGENTS.md`, `requirements.md`, the I11 row in `ideas/backlog.md`, `prior_art.md`, `prior_art_reports/stability_transient_growth_and_lessen.md` and the relevant rows of `papers.md`. I made about 15 searches. Townsend (1956/1976), Pope ch. 11, Tennekes & Lumley, Lessen and the primary paper of Mann (1994) could not be opened lawfully.

### 1. Rapid-distortion or shear-time arguments that predict free-shear spreading rates or their ratios
- **I found no published paper that predicts a jet, wake or mixing-layer spreading rate, or any ratio between two of them, from a linear or RDT gain over a fixed horizon.** I am moderately confident of this.
- The closest published relatives are below.

**(a) Shear-time-dependent C_μ, i.e. the realizable k–ε model** (Shih et al., NASA TM-106721, 1994; read in full, pp. 1–13).
- The motivation is that a constant C_μ becomes non-realizable "for Sk/ε > 3.7" (p. 3). The paper gives C_μ ≈ 0.09 in the log layer, "in which Sk/ε = 3.3", and ≈ 0.05 in homogeneous shear "of Sk/ε = 6" (p. 3).
- Published form, eq. (19): C_μ = 1/(A₀ + A_s U* k/ε), with A₀ = 4.0 calibrated on the log layer, A_s = √6 cos φ, and C₁ = max(0.43, η/(5+η)) with η = Sk/ε (pp. 8–10, Table 2).
- Table 3 (p. 12), spreading rates as measurement / standard k–ε / present model:
  - mixing layer: 0.13–0.17 / 0.152 / 0.151
  - planar jet: 0.105–0.11 / 0.109 / 0.105
  - round jet: 0.085–0.095 / 0.116 / 0.094
- The paper states that the round/plane anomaly "is removed completely" (p. 12).
- **No wake was tested.** The wall cases were integrated only down to y⁺ = 80, using DNS values or wall functions there (p. 13).
- This is the nearest published "shear-time" rule that gets the round/plane ratio right with one constant set.

**(b) Linear growth ratios tracking spreading-rate ratios, in another setting.** Vreman, Sandham & Luo (1996), p. 236, read: linear growth rates in laminar compressible shear flow "match the reduction in growth rate of the fully developed turbulent flow (see e.g. Sandham & Reynolds 1990)". This is modal, for the mixing layer only, and across Mach number rather than across flows. I did not read Sandham & Reynolds 1990 itself.

**(c) The shear time as the time scale of the fluctuations.** Jiménez's lecture notes, ch. 7, p. 126, read: fluctuations "grow or decay in times which are of the order of the inverse of the mean shear T_s = O(θ/ΔU)". The notes use this to justify the quasi-parallel approximation. They do not use it to predict rates; the mixing-layer constant C_L ≈ 0.035–0.045 is taken from data (p. 119).

### 2. Structure-based and RDT models, and whether one constant set serves several flows
- **Hunt & Carruthers 1990** (read pp. 497–500, 511–515, 520–527):
  - On structure: §5.3, p. 527, says RDT-predicted eddy structure "agrees well with the measurements" in the "far downstream" stages of free shear layers. In the early stages the structure resembles the stability eigenmodes.
  - On coefficients: the numerical values of "eigensolution" coefficients such as ρ₁₂ "depend on the initial anisotropy", so they "can be expected" to differ between flows (pp. 526–527).
  - The paper gives no spreading rates.
- **Townsend 1970** (abstract only): many shear flows resemble "a rapid, finite, plane shearing of initially isotropic turbulence". The paper explains differences in entrainment through energy balance, and says the plane wake needs an "active instability" of the interface.
- **Townsend 1980** (abstract only): stress ratios are "remarkably constant from one flow to another" in unidirectional flows. An RDT scheme with an effective distortion history plus an eddy viscosity reproduces a distorted wake and a curved mixing layer "fairly good".
- **Maxey 1982** (abstract only): an "effective distortion strain" fitted to pipe and channel data, with a relaxation time comparable to the energy-decay time. No free shear flows.
- **Lee, Kim & Moin 1990** (abstract only): "high shear rate alone is sufficient for generation of the streaky structures"; RDT predicts the anisotropy well.
- **Kassinos & Reynolds** (CTR 1995 abstract; Kassinos 2026, arXiv 2605.17644, abstract):
  - Tested on homogeneous flows only, with failures in plane strain and axisymmetric expansion.
  - I found no test on a jet, wake or mixing layer (unverified beyond the abstracts).

### 3. Known failures
- **Round/plane anomaly.** Read in Shih 1994 (p. 2) and Eisfeld 2019 (p. 1). Eisfeld finds the constant-anisotropy values differ between plane jet, round jet and mixing layer, giving "different eigensystems". He fixes this by recalibrating the pressure-strain term.
- **Wake versus jet.** Already logged in the repository (Bardina 1997; Schlichting). I found no RDT treatment of it. Townsend 1970 (abstract) attributes the faster wake entrainment to interface instability, not to the mean shear.

### 4. Carry-over to wall flows without a wall distance
- **Mann (1994).** Its open paraphrase in Kelly (2018) was read, pp. 533–535; the primary paper was not opened.
  - RDT of isotropic turbulence over an eddy lifetime τ = Γ (dU/dz)⁻¹ (kL)^(-2/3)·[…] (Kelly eq. 3).
  - Γ is fitted to spectra and is site-dependent. A value of 3.9 is the IEC default, read in the SINTEF documentation.
  - Mann "did not directly derive" the lifetime, per Kelly. The length L is a separate fitted input.
  - **This is the closest published fixed-horizon RDT closure.** It is a wall-layer model with a supplied length, not a free-shear predictor.
- **Butler & Farrell 1993** (search snippet only; the PDF returned 403): optimal growth over an eddy turnover time gives streak spacing ≈ 100 wall units. The turnover time is estimated from the mean shear "as a function of distance from the wall" (unverified). Markeviciute & Kerswell 2024 is already logged.

### 5. What is untried, as far as I can tell (moderate confidence)
- A short-horizon RDT or optimal gain, with one horizon in mean-shear units, used to predict the plane-jet/round-jet and wake/jet spreading ratios together.
- Any RDT-based rule tested on all four free shear flows plus channel or pipe with one constant set.
- Shih's model is the published one-constant shear-time rule to test as published. It was not tested on the wake.

### Sources

| Source | Read | Key text and location |
|---|---|---|
| Hunt, J.C.R. & Carruthers, D.J. 1990, "Rapid distortion theory and the 'problems' of turbulence", JFM 212, 497–532, doi:10.1017/S0022112090002075 (DOI from memory, unverified). Open copy: https://courses.physics.ucsd.edu/2018/Winter/physics116_216/Hunt-Rapid%20distortion%20theory%20and%20the%20%E2%80%98problems%E2%80%99%20of%20turbulence_W17.pdf | pp. 497–500, 511–515, 520–527 | §5.2–5.3, pp. 526–527 |
| Shih, T.-H., Liou, Shabbir, Yang & Zhu 1994, NASA TM-106721. Journal version in Comput. Fluids 24, 227 (1995), from memory, unverified. https://ntrs.nasa.gov/citations/19950005029 | pp. 1–13 | eq. 19, Tables 2–3 |
| Eisfeld, B. 2019, "Turbulence Modeling for Free Shear Flows", AIAA 2019-2962, doi:10.2514/6.2019-2962. https://elib.dlr.de/128088/1/Eisfeld.AIAA-Paper.2019-2962.pdf | pp. 1–3 | abstract; p. 1 |
| Jiménez, J., "Free Shear Flows", ch. 7 of lecture notes, UPM (n.d.). https://torroja.dmt.upm.es/area_alumnos/Introduccion_a_la_turbulencia/shear.pdf | pp. 115–132 | pp. 119, 126 |
| Vreman, A.W., Sandham, N.D. & Luo, K.H. 1996, JFM 320, 235–258. https://ris.utwente.nl/ws/files/6633539/Compressible-S0022112096007525a.pdf | pp. 235–237 | p. 236 |
| Kelly, M. 2018, Wind Energ. Sci. 3, 533–543, doi:10.5194/wes-3-533-2018 | pp. 533–535 | eqs. 3, 7 |
| Mann, J. 1994, JFM 273, 141–168, doi:10.1017/S0022112094001886 | abstract only (search snippet) | three parameters, one an eddy lifetime |
| Townsend, A.A. 1970, JFM 41, 13–46, doi:10.1017/S0022112070000514 | abstract only | |
| Townsend, A.A. 1980, JFM 98, 171–191, doi:10.1017/S0022112080000092 | abstract only | |
| Maxey, M.R. 1982, JFM 124, 261–282, doi:10.1017/S0022112082002493 | abstract only | |
| Lee, M.J., Kim, J. & Moin, P. 1990, JFM 216, 561–583, doi:10.1017/S0022112090000532 | abstract only | |
| Kassinos, S.C. & Reynolds, W.C. 1995, CTR Annual Research Briefs. https://ntrs.nasa.gov/citations/19960022305 | abstract only | |
| Butler, K.M. & Farrell, B.F. 1993, Phys. Fluids A 5, 774–777 (search snippet) | snippet only | |

### Papers to register
```
| Hunt1990 | Hunt, J. C. R. & Carruthers, D. J. (1990). Rapid distortion theory and the 'problems' of turbulence. J. Fluid Mech. 212, 497-532 | https://courses.physics.ucsd.edu/2018/Winter/physics116_216/ (course copy) | prior_art (I11); read pp.497-500,511-527 | ? |
| Eisfeld2019 | Eisfeld, B. (2019). Turbulence modeling for free shear flows. AIAA Paper 2019-2962 | 10.2514/6.2019-2962 ; https://elib.dlr.de/128088/ | prior_art (I11); read pp.1-3 | ? |
| JimenezCh7 | Jiménez, J. (n.d.). Free shear flows, ch. 7, lecture notes, UPM | https://torroja.dmt.upm.es/area_alumnos/Introduccion_a_la_turbulencia/shear.pdf | prior_art (I11); read pp.115-132 | ? |
| Vreman1996 | Vreman, A. W., Sandham, N. D. & Luo, K. H. (1996). Compressible mixing layer growth rate and turbulence characteristics. J. Fluid Mech. 320, 235-258 | https://ris.utwente.nl/ws/files/6633539/Compressible-S0022112096007525a.pdf | prior_art (I11); read pp.235-237 | ? |
| Kelly2018 | Kelly, M. (2018). From standard wind measurements to spectral characterization: turbulence length scale and distribution. Wind Energ. Sci. 3, 533-543 | 10.5194/wes-3-533-2018 | prior_art (I11); read pp.533-535 | ? |
| Mann1994 | Mann, J. (1994). The spatial structure of neutral atmospheric surface-layer turbulence. J. Fluid Mech. 273, 141-168 | 10.1017/S0022112094001886 | prior_art (I11); abstract only | wanted |
| Townsend1980 | Townsend, A. A. (1980). The response of sheared turbulence to additional distortion. J. Fluid Mech. 98, 171-191 | 10.1017/S0022112080000092 | prior_art (I11); abstract only | wanted |
| Maxey1982 | Maxey, M. R. (1982). Distortion of turbulence in flows with parallel streamlines. J. Fluid Mech. 124, 261-282 | 10.1017/S0022112082002493 | prior_art (I11); abstract only | wanted |
| Lee1990 | Lee, M. J., Kim, J. & Moin, P. (1990). Structure of turbulence at high shear rate. J. Fluid Mech. 216, 561-583 | 10.1017/S0022112090000532 | prior_art (I11); abstract only | wanted |
| Kassinos1995 | Kassinos, S. C. & Reynolds, W. C. (1995). An extended structure-based model based on a stochastic eddy-axis evolution equation. CTR Annual Research Briefs 1995 | https://ntrs.nasa.gov/citations/19960022305 | prior_art (I11); abstract only | ? |
| Butler1993 | Butler, K. M. & Farrell, B. F. (1993). Optimal perturbations and streak spacing in wall-bounded turbulent shear flow. Phys. Fluids A 5, 774-777 | https://brian-f-farrell.fas.harvard.edu/publications/optimal-perturbations-and-streak-spacing-turbulent-shear-flow | prior_art (I11); snippet only | wanted |
```

Two existing rows need correction:
- **Shih1995:** replace with "Shih, T.-H., Liou, W. W., Shabbir, A., Yang, Z. & Zhu, J. (1994). A new k–ε eddy viscosity model for high Reynolds number turbulent flows. NASA TM-106721 | https://ntrs.nasa.gov/citations/19950005029 | R78; prior_art (I11), read pp.1-13".
- **Townsend1970:** add the title "Entrainment and the structure of turbulent flow", pages 13–46, and DOI 10.1017/S0022112070000514.
