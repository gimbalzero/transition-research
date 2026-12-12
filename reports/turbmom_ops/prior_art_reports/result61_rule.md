## Prior-art report: R61 (stage AFTER), the best single rule

I read the files in the working tree. I have no git tool, so I could not confirm that the tree matches a3efc70. The files read were R61.md, the findings "principle" section, novelty.md, papers.md and prior_art.md. There is no BEFORE rating for R61: novelty.md lists it under "Not yet rated at all", so there is nothing to compare this rating against.

**Already known?** The parts are published, under several names. The whole is not.
- **κy with van Driest damping:** van Driest 1956 (unverified, from memory).
- **Damping in local forcing-set stress units:** this is the Cebeci–Smith pressure-gradient damping, A⁺ = 26[1 + y(dP/dx)/(ρu_τ²)]^(−1/2), attributed to Smith & Cebeci 1967 (checked on a secondary source, GaTech AE notes). R61's D = 1 − exp(−y⁺√min(τ̂,1)/A) is the same expression with a cap at 1. So under adverse pressure gradient R61 falls back to plain van Driest, and Cebeci–Smith does not.
- **A power of the stress ratio on the mixing length:** Xu & Xu (arXiv:2604.09454, 2026; read) give ℓ = καy(1−y/δ)^p(1+y/δ)^q(1−e^(−y⁺/A)) for channel, open channel and pipe. In channel flow (1−y/δ) is the stress ratio, so this matches R61's τ̂^p in form. Their constants are fitted per flow (channel p = −0.46, A = 44.3; pipe p = −0.43; open channel p = 0.20), they add an extra (1+y/δ)^q factor, and they do not treat pressure-gradient layers or free shear.
- **The case p = ½:** ℓ = κy√(τ/τ_w), which follows from a linear stress plus the log law, is attributed in a secondary source to Pirozzoli and to Galbraith et al. (unverified; the primary sources were not opened).
- **Wall-region mixing length correlated with other parameters:** Galbraith, Sjolander & Head 1977 (abstract only).
- **Stress length:** She, Chen & Hussain 2017 define ℓ = √(−uv)/S, which is the mixing length. Their bulk is κ(1−r^m)/m with r = 1−y/δ, m = 4 (channel) and 5 (pipe), κ = 0.45, y⁺_sub 9.7, y⁺_buf 41, r_core 0.27. That is a different function from τ̂^p, and they separate channel and pipe by changing m, not by a radius factor.
- **Nikuradse's pipe polynomial:** l/R = 0.14 − 0.08(1−y/R)² − 0.06(1−y/R)⁴ (unverified, from memory).
- **Johnson–King 1985:** ties the inner velocity scale and damping to √τ_max (exact equations not obtained; unverified).
- **Luchini 2017 (read):** an additive pressure-gradient term in the log law (κ 0.392, A₁ 1, B 4.50; g = 0/1/2 for Couette/channel/pipe). It is not a mixing length.
- **Labarre et al. 2025 (read):** a geometry-only PDE mixing length for channel and pipe, with no stress dependence and no free shear.
- **Pirozzoli 2014 (JFM 745):** argues for Clauser's uniform outer eddy viscosity rather than a linear mixing length (abstract only).

**Not found:**
- the axis factor (r/r*)^q referred to the production site;
- an entrainment-set edge length λ_E = βv_E W/u_m (searched only shallowly);
- the combination of these with τ̂^p in one fixed constant set.

**Scoring across families (rated separately):**
- **Algebraic models:** the published practice is per-flow constants. Rudy & Bushnell (NASA SP-321, 1973; secondary source) used one mixing-length constant for planar and another for axisymmetric free shear flows, with no walls. Wilcox's tables give l/δ per free-shear flow (about 0.180 far wake, 0.071 mixing layer; unverified).
- **Transport models:** one constant set has been scored on wall flows, pressure-gradient boundary layers and free shear flows together: k–ω 2006/2008 (Wilcox 2008) and SA (unverified that the same rows were used).
- **Result:** I found no algebraic model with one constant set scored on wall flows, pressure-gradient boundary layers and free shear flows together. Rating for this part: N2 (the practice is known for transport models; the algebraic case is not found), medium confidence, shallow-to-standard search.

**Known failures and criticisms:**
- Nituch, Sjolander & Head 1978: Cebeci–Smith gives highly inaccurate C_f in relaxing flows and in equilibrium layers under strong adverse pressure gradient.
- Galbraith & Head 1975: published mixing-length and eddy-viscosity models differ widely from the values measured in developing boundary layers.
- Rudy & Bushnell: a single free-shear constant fails for the round versus plane jet. This is already in the register as neg-plane-round-jet.
- Monkewitz 2017 disputes Luchini's universality.

**Untried, as far as found (medium confidence):**
- one τ̂^p exponent shared by channel, pipe, Couette, pressure-gradient boundary layers and free shear;
- a production-site radius factor;
- an entrainment-velocity edge length.

**What I read:**
- In full, through a fetch-and-extract tool with targeted questions (about 3): Xu & Xu 2026 (95% of the text), Labarre et al. 2025, Luchini 2017.
- About 70% read: She, Chen & Hussain 2017.
- Abstracts or secondary sources only: Subrahmanyam, Cantwell & Alonso 2022, Bi 2026, Pirozzoli 2014, Galbraith & Head 1975, Galbraith, Sjolander & Head 1977, Nituch et al. 1978, Cebeci–Smith.
- Johnson–King: the NTRS scan could not be read.

**Sources:**
- Xu & Xu 2026, arXiv: https://arxiv.org/abs/2604.09454
- She, Chen & Hussain 2017, JFM 827, 322: https://arxiv.org/abs/1112.6312
- Luchini 2017, PRL 118, 224501: https://arxiv.org/abs/1612.07361
- Labarre et al. 2025, EPL: https://arxiv.org/abs/2501.03706
- Subrahmanyam, Cantwell & Alonso 2022, JFM 933, A16: https://par.nsf.gov/servlets/purl/10483541
- Bi 2026, arXiv: https://arxiv.org/abs/2604.26225
- Pirozzoli 2014, JFM 745, 378, doi 10.1017/jfm.2014.101 (paywalled)
- Galbraith, Sjolander & Head 1977, Aero. Q. 28, 97, doi 10.1017/S0001925900008003
- Nituch, Sjolander & Head 1978, Aero. Q. 29, 207, doi 10.1017/S0001925900008441
- Cebeci–Smith summary: https://aeresources.gatech.edu/TurbulenceModeling/Webpage/Alg_models/Theory/4-Alg_models_p2.php
- Rudy & Bushnell 1973, NASA SP-321: https://ntrs.nasa.gov/citations/19730019426

**Papers to register:**
```
| Xu2026 | Xu, B.-R. & Xu, A. (2026). Revisit eddy viscosity in pressure-driven wall turbulence at high Reynolds number. arXiv:2604.09454 | https://arxiv.org/abs/2604.09454 | prior_art (R61); read | ? |
| Bi2026 | Bi, W. (2026). Revisiting the mixing length scaling in pressure-gradient turbulent boundary layers via a symmetry approach. arXiv:2604.26225 | https://arxiv.org/abs/2604.26225 | prior_art (R61); abstract only | ? |
| Subrahmanyam2022 | Subrahmanyam, M. A., Cantwell, B. J. & Alonso, J. J. (2022). A universal velocity profile for turbulent wall flows including adverse pressure gradient boundary layers. J. Fluid Mech. 933, A16 | 10.1017/jfm.2021.998; https://par.nsf.gov/servlets/purl/10483541 | prior_art (R61); abstract only | ? |
| Pirozzoli2014ML | Pirozzoli, S. (2014). Revisiting the mixing-length hypothesis in the outer part of turbulent wall layers: mean flow and wall friction. J. Fluid Mech. 745, 378–397 | 10.1017/jfm.2014.101 | prior_art (R61); abstract only | wanted |
| Galbraith1977 | Galbraith, R. A. McD., Sjolander, S. & Head, M. R. (1977). Mixing length in the wall region of turbulent boundary layers. Aero. Q. 28, 97–110 | 10.1017/S0001925900008003 | prior_art (R61); abstract only | wanted |
| Galbraith1975 | Galbraith, R. A. McD. & Head, M. R. (1975). Eddy viscosity and mixing length from measured boundary layer developments. Aero. Q. 26, 133–154 | doi? | prior_art (R61); abstract only | wanted |
| Nituch1978 | Nituch, M. J., Sjolander, S. & Head, M. R. (1978). An improved version of the Cebeci-Smith eddy-viscosity model. Aero. Q. 29, 207–225 | 10.1017/S0001925900008441 | prior_art (R61); abstract only | wanted |
| Rudy1973 | Rudy, D. H. & Bushnell, D. M. (1973). A rational approach to the use of Prandtl's mixing length model in free turbulent shear flow calculations. NASA SP-321 (title unverified) | https://ntrs.nasa.gov/citations/19730019426 | prior_art (R61); secondary only | ? |
```
- Update the existing entries She2017 (pages 322–356, doi 10.1017/jfm.2017.464, arXiv:1112.6312), Luchini2017 (PRL 118, 224501, arXiv:1612.07361) and Cebeci1974 (the A⁺ pressure-gradient form traces to Smith & Cebeci 1967; unverified).

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Xu & Xu 2026 arXiv:2604.09454 (l = kappa*alpha*y(1-y/delta)^p(1+y/delta)^q * van Driest, per-flow constants, channel/open channel/pipe) with Cebeci-Smith 1967/1974 sqrt-stress damping
difference: one stress-ratio exponent and radius factor with one constant set carried to pressure-gradient layers and free shear (entrainment edge); not found
would_change: an algebraic mixing length with (tau/tau_w)^p and one constant set scored on wall and free shear flows (moves to N1); Johnson-King or Galbraith-Sjolander-Head full text giving the same tau^p form (N1 for the wall part)
```
Other parts: the damping alone is N1 (Cebeci–Smith with a cap). The scoring across families is N2 (see above).
