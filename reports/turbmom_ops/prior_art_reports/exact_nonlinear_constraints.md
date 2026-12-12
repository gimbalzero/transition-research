## Prior art: exact nonlinear constraints (energy conservation, Reynolds-Orr, momentum balance) as a foundation for momentum transport (2026-12-12)

Read at current origin/main: AGENTS.md, requirements.md, coverage.md, papers.md, prior_art.md and the earlier report prior_art_reports/stability.md, which already lists the Couette and pipe bound values. I read abstracts and metadata, plus one full first page (Klewicki 2014). I did not read the full texts of Busse 1970, Plasting & Kerswell 2003 or 2005, Wei et al. 2005, or Renard & Deck 2016.

**Already known?** Yes, all of it, as several separate published programmes. None of them closes the mean momentum equation without input.
1. **Upper-bound theory.** Busse 1970 is the multi-alpha optimum theory. Doering & Constantin (1992, 1994) and Constantin & Doering (1995, channel) introduced the background method. Kerswell 1998 proved that the two give the same optimal bound. Plasting & Kerswell 2003 computed the optimum for Couette flow: c_ε = εh/U³ ≤ about 0.008553 as Re→∞. Earlier asymptotic values were about 0.010 (Busse) and 0.0109 (Nicodemus et al. 1998). Rajkotia-Zaheer & Goluskin (2026) confirm that the 2.5-D optimum holds in 3-D. Kerswell & Soward 1996 added a poloidal power constraint. It leaves Busse's bound unchanged at leading order, and the authors infer that adding further integral constraints is unlikely to tighten bounds much. Other variants: suction layer (Doering, Spiegel & Worthing 2000), stress-driven flow (Tang, Caulfield & Young 2004; Fantuzzi & Wynn 2016, semidefinite programming), Seis 2015 (a non-background method), and the auxiliary-function review by Fantuzzi, Arslan & Wynn.
2. **Exact mean-momentum identities.**
   - FIK (Fukagata, Iwamoto & Kasagi 2002) and Renard & Deck 2016 are exact decompositions of C_f. They need the Reynolds-stress profile as input. Ricco & Skote 2022 show that FIK reduces to the von Kármán momentum integral, and the two decompositions weight the stress differently.
   - The four-layer mean-momentum-balance structure is Wei et al. 2005 and Fife et al. 2005 (unverified, from memory).
   - In Klewicki 2013 and Klewicki et al. 2014, κ comes from self-similarity across a hierarchy of scaling layers. Klewicki 2014 obtains κ = Φ⁻² = 0.381966 (Φ the golden ratio) only under an added hypothesis that adjacent layers share the same self-similarity, and states that the analysis "terminates short of analytically determining a value for κ".
3. **Closure by an extremum.**
   - Malkus 1956 (marginal stability plus maximum dissipation) was refuted in the earlier report.
   - Busse's "optimum theory" (Adv. Appl. Mech. 1978, unverified).
   - Camassa-Holm/LANS-α as a closure (Chen et al. 1998, 1999): mean velocity and stress for channel and pipe agree "in most of the flow", with α and other constants fitted to the data.
   - "Thiele variational model": not found. I cannot attribute it.

**Agreement with measurement (Couette).** This is my own arithmetic from the repository's Pirozzoli 2014 files. It assumes U is the relative wall speed and h the full gap, so that c_ε = u_τ²/U².
- At Re_τ 986 (u_c⁺ = 21.562), the measured c_ε is 5.4×10⁻⁴, about 16 times below the bound.
- At Re_τ 171, it is 8.1×10⁻⁴, about 11 times below.

Nicodemus et al. state that the gap to Reichardt's data "still spans an order of magnitude". The bounds tend to a constant (Re⁰) while measured friction keeps falling, so the gap grows without limit. For the pipe I found the value 0.27 (Plasting & Kerswell 2005) but not its normalisation, so I made no comparison.

**Free shear.** I found no rigorous bound on any jet, wake or mixing-layer spreading rate. The literature reviewed is about bounded or periodic domains with no-slip walls or applied stresses. Reynolds-Orr in its closed form needs a closed or periodic domain. The momentum-flux and mean-energy integrals of the similarity equations each fix one relation between spreading rate and an integral of the shear stress, and leave one constant free. That is textbook (Pope ch. 5; Tennekes & Lumley), but unverified here. In the Townsend-George equilibrium, C_ε is constant; Dairay, Obligado & Vassilicos' non-equilibrium scaling changes the exponents. Both fix exponents, not the constants.

**Known failures and criticisms.**
- The bounds are an order of magnitude too high, and their optimal profiles "do not necessarily resemble" the measured means (Nicodemus et al.).
- Extra integral constraints barely help (Kerswell & Soward 1996).
- The identities are diagnostics, not predictions.
- Klewicki's κ needs an extra hypothesis.
- Malkus's closure was refuted (Reynolds & Tiederman 1967).
- Camassa-Holm closures fit α.

**Sharp enough for a benchmark row?** No, for every source found. The bands are ±3% on C_f and about 10% on spreading rates, and the bounds miss by factors of 10-16. A bound does say which way any rule must err (below 0.008553 for Couette), but it says nothing about L9, the Couette drag deficit.

**What is untried (moderate confidence, searches and abstracts only):**
- any rigorous bound or energy-method statement for a spatially developing jet, wake or mixing layer;
- using Busse's optimal background or multi-alpha profile as the closure for a scored row;
- a bound with a mean-momentum or Reynolds-stress-transport constraint added that reaches within a factor of 2 of data;
- an exact-constraint closure tested on both wall and free rows.

**Sources** (URLs as found; I did not check open-access status beyond them)
- Nicodemus, Grossmann & Holthaus 1998, arXiv: https://arxiv.org/abs/cond-mat/9804274
- Kerswell & Soward 1996, JFM 328, 161: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/upper-bounds-for-turbulent-couette-flow-incorporating-the-poloidal-power-constraint/D967B10625BAEAD5315A1FBAAF7CC4F5
- Rajkotia-Zaheer & Goluskin 2026, JFM 1026: https://arxiv.org/abs/2503.04005
- Fantuzzi, Arslan & Wynn 2022, Phil. Trans. A: https://arxiv.org/abs/2107.11206
- Seis 2015, JFM 777, 591: https://arxiv.org/abs/1501.00831
- Doering, Spiegel & Worthing 2000, Phys. Fluids 12, 1955: https://hdl.handle.net/2027.42/69712
- Fantuzzi & Wynn 2016, PRE: https://arxiv.org/abs/1512.05615
- Tang, Caulfield & Young 2004, JFM 510: https://data-ww3.ifremer.fr/BIB/Tang_etal_JFM2004.pdf
- Klewicki, Philip, Marusic, Chauhan & Morrill-Winter 2014, PRE 90, 063015: https://hdl.handle.net/11343/214555
- Chen et al. 1998, PRL 81, 5338: https://arxiv.org/abs/chao-dyn/9804026 ; Phys. Fluids 1999: https://arxiv.org/abs/chao-dyn/9903033
- Ricco & Skote 2022, JFM: https://arxiv.org/abs/2205.09537
- Neunaber, Peinke & Obligado 2022, WES 7, 201: https://wes.copernicus.org/articles/7/201/2022/
- Unverified details, not opened: Busse 1970 (JFM 41, 219); Doering & Constantin 1992 (PRL 69, 1648); Doering & Constantin 1994 (PRE 49, 4087); Constantin & Doering 1995 (PRE 51, 3192); Kerswell 1998 (Physica D 121, 175); FIK 2002 (Phys. Fluids 14, L73); Renard & Deck 2016 (JFM 790, 339); Wei et al. 2005; Klewicki, Fife & Wei 2009 (JFM 638, 73); Klewicki 2013 (JFM 718, 596).

**Papers to register**

| Key | Citation | DOI/URL | Used for | Drive |
|---|---|---|---|---|
| Busse1970 | Busse, F. H. (1970). Bounds for turbulent shear flow. J. Fluid Mech. 41, 219–240 (details unverified) | doi? | prior_art (exact constraints); not read | wanted |
| Doering1992 | Doering, C. R. & Constantin, P. (1992). Energy dissipation in shear driven turbulence. Phys. Rev. Lett. 69, 1648 | doi? | prior_art (exact constraints); not read | wanted |
| Doering1994 | Doering, C. R. & Constantin, P. (1994). Variational bounds on energy dissipation in incompressible flows: shear flow. Phys. Rev. E 49, 4087 | 10.1103/PhysRevE.49.4087 | prior_art (exact constraints); not read | wanted |
| Constantin1995 | Constantin, P. & Doering, C. R. (1995). Variational bounds on energy dissipation in incompressible flows. II. Channel flow. Phys. Rev. E 51, 3192–3198 | doi? | prior_art (exact constraints); abstract only | wanted |
| Kerswell1996 | Kerswell, R. R. & Soward, A. M. (1996). Upper bounds for turbulent Couette flow incorporating the poloidal power constraint. J. Fluid Mech. 328, 161–176 | doi? | prior_art (exact constraints); abstract only | wanted |
| Kerswell1998 | Kerswell, R. R. (1998). Unification of variational principles for turbulent shear flows. Physica D 121, 175–192 | 10.1016/S0167-2789(98)00104-3 | prior_art (exact constraints); abstract only | wanted |
| RajkotiaZaheer2026 | Rajkotia-Zaheer, A. & Goluskin, D. (2026). Bounds on dissipation in three-dimensional planar shear flows: reduction to two-dimensional problems. J. Fluid Mech. 1026 | arXiv:2503.04005 | prior_art (exact constraints); abstract | ? |
| Fantuzzi2022 | Fantuzzi, G., Arslan, A. & Wynn, A. (2022). The background method: theory and computations. Phil. Trans. R. Soc. A | arXiv:2107.11206 | prior_art (exact constraints); abstract | ? |
| Fantuzzi2016 | Fantuzzi, G. & Wynn, A. (2016). Optimal bounds with semidefinite programming: an application to stress-driven shear flows. Phys. Rev. E | arXiv:1512.05615 | prior_art (exact constraints); title only | ? |
| Seis2015 | Seis, C. (2015). Scaling bounds on dissipation in turbulent flows. J. Fluid Mech. 777, 591–603 | 10.1017/jfm.2015.384 ; arXiv:1501.00831 | prior_art (exact constraints); abstract | ? |
| Doering2000 | Doering, C. R., Spiegel, E. A. & Worthing, R. A. (2000). Energy dissipation in a shear layer with suction. Phys. Fluids 12, 1955–1968 | 10.1063/1.870443 ; hdl.handle.net/2027.42/69712 | prior_art (exact constraints); abstract | ? |
| Tang2004 | Tang, W., Caulfield, C. P. & Young, W. R. (2004). Bounds on dissipation in stress-driven flow. J. Fluid Mech. 510 | https://data-ww3.ifremer.fr/BIB/Tang_etal_JFM2004.pdf | prior_art (exact constraints); title only | ? |
| Fukagata2002 | Fukagata, K., Iwamoto, K. & Kasagi, N. (2002). Contribution of Reynolds stress distribution to the skin friction in wall-bounded flows. Phys. Fluids 14, L73–L76 | doi? | prior_art (exact constraints); secondary | wanted |
| Renard2016 | Renard, N. & Deck, S. (2016). A theoretical decomposition of mean skin friction generation into physical phenomena across the boundary layer. J. Fluid Mech. 790, 339 (details unverified) | doi? | prior_art (exact constraints); secondary | wanted |
| Ricco2022 | Ricco, P. & Skote, M. (2022). Integral relations for the skin-friction coefficient of canonical flows. J. Fluid Mech. | arXiv:2205.09537 | prior_art (exact constraints); snippet | ? |
| Klewicki2014 | Klewicki, J., Philip, J., Marusic, I., Chauhan, K. & Morrill-Winter, C. (2014). Self-similarity in the inertial region of wall turbulence. Phys. Rev. E 90, 063015 | 10.1103/PhysRevE.90.063015 ; hdl.handle.net/11343/214555 | prior_art (exact constraints); abstract page read | ? |
| Klewicki2009 | Klewicki, J., Fife, P. & Wei, T. (2009). On the logarithmic mean profile. J. Fluid Mech. 638, 73 | 10.1017/S002211200999084X | prior_art (exact constraints); abstract | wanted |
| Chen1998 | Chen, S., Foias, C., Holm, D. D., Olson, E., Titi, E. S. & Wynne, S. (1998). Camassa-Holm equations as a closure model for turbulent channel and pipe flow. Phys. Rev. Lett. 81, 5338 | 10.1103/PhysRevLett.81.5338 ; arXiv:chao-dyn/9804026 | prior_art (exact constraints); abstract | ? |
| Chen1999 | Chen, S. et al. (1999). A connection between the Camassa–Holm equations and turbulent flows in channels and pipes. Phys. Fluids | arXiv:chao-dyn/9903033 | prior_art (exact constraints); abstract | ? |
| Neunaber2022 | Neunaber, I., Peinke, J. & Obligado, M. (2022). Wind Energ. Sci. 7, 201 (Townsend-George wake scalings) | https://wes.copernicus.org/articles/7/201/2022/ | prior_art (exact constraints); snippet | ? |

Nicodemus1998 is already registered. Its arXiv record carries the "order of magnitude above Reichardt" statement quoted above.
