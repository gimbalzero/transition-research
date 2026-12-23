**Prior art, stage BEFORE: origin shift in the model log layer, diffusion constant, dissipation budget**

No paper was read in full. Page ranges are given. Nothing was changed or committed.

**A. Already known?**
- **The shift: yes, in another form.** Aupoix (ETMM10, pp. 1-6 read) solves the constant-total-stress wall layer of k-omega/SST, with molecular viscosity. He builds roughness wall values from the smooth solution taken at a distance from the wall, so that "the whole solution is just shifted". In SST the wall distance enters only F1 and F2. He follows Aupoix & Spalart 2003 (S-A, not read).
- A free 1/y mode is, on my reading, the first-order expansion of that shift. I did not find it written out.
- **Data fits with an offset** ln(y+ + a+): a+ = -8 (Wosnik, Castillo & George 2000) and a+ = 5 (Lindgren et al. 2004). Both are from search snippets. They are not model analyses.
- **Perturbation analyses exist but were not read:** Wilcox's book (sublayer, log layer, defect layer); "Perturbation analysis of k-omega and k-epsilon turbulent models. Wall functions" (EPJ Web Conf. 2013, HTTP 403); Bush & Fendell 1972 (matched expansions, citation only); Kalitzin et al. 2005.
- **Not found:** the ln(y)/y diffusion-forced term, or either mode used to explain a model error at y+ 50 to 150.
- Cazalbou et al. 1994 treats turbulent edges, not the log layer (memory, unverified).
- The exact shift needs constant total stress and no explicit y in the equations (my note).

**B. The diffusion constant** (LRR 1975: pp. 537-538, 543-551, 554-560 read)
- Daly & Harlow 1970 give the gradient form -u_i u_j u_k = c_s' (k/eps) u_k u_l d(u_i u_j)/dx_l. Their paper was not read.
- LRR use **c_s' = 0.25** for that form and **c_s = 0.11** for the symmetrised Hanjalic-Launder form. Both come from "computer optimization", with no predetermined target.
- **Not independent of channel flow.** Their several hundred trial predictions were of the test flows, which include homogeneous flows, jet, wake, mixing layer, **symmetric and asymmetric plane channel**, and a flat plate. They do not say which flows decided c_s. Diffusion strongly affects the asymmetric channel. They found the Daly-Harlow form slightly better there.
- c_eps = 0.15 was set by the near-wall log law with kappa about 0.41.
- **0.22 does not come from LRR.** It is the outer (SSG) value in SSG/LRR-omega, and reviews call it "typical" (Al-Sharif 2010). I did not trace its first use or data. The attribution "Launder 1990, via Pope" is memory, unverified. I saw 0.21 only in a snippet and found no source for 0.18.
- **SSG/LRR-omega near the wall** (TMR page; NTRS 20160006056 pp. 3-6, 18-19 read):
  - Generalised diffusion D = 0.75 C_mu = 0.0675, blended to 0.22 outside.
  - Simple diffusion D = 0.5 C_mu (inner) and (2/3)0.22 (outer).
  - The paper says c2(LRR) and the generalised D were **re-calibrated to the log law of a zero-pressure-gradient boundary layer** (Cécora et al., AIAA 2012-0465, not read). No channel is named for this.

**C. Dissipation-rate budget as numbers**
- **Yes, Re_tau 590:** Vreman & Kuerten 2014 (pp. 1-6, 19-23 read; file header checked).
  - File: http://www.vremanresearch.nl/Chan590_S1_budget_dissrate.txt
  - Index: http://www.vremanresearch.nl/Chan590_S1.html
  - 192 rows. Columns: y+, M1, M2, M3, G, a zero column, -2 nu B, turbulent, pressure and viscous transport, total.
  - It is the budget of A = <u'_{i,j} u'_{i,j}>, that is dissipation divided by nu (pseudo-dissipation).
  - The header asks for no licence and states none. Tv is inaccurate at the first two points.
- Mansour, Kim & Moin 1988 is Re_tau 180. The open NASA TM-89451 is a scan, and I found no number files: https://ntrs.nasa.gov/citations/19880005792
- Rodi & Mansour used Re_tau 395. The NTRS record 19940035723 has no download.
- Above 590 I found no epsilon budget. I did not inspect the Hoyas-Jiménez or Lee-Moser file listings, so this is not an exclusion.

**Untried, as far as found:** using the shift and diffusion modes to account for a model error at y+ 50 to 150. Confidence is low to medium, because Wilcox's book and the 2013 perturbation paper were not read.

**Rating (item A)**

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Aupoix, roughness corrections for k-omega SST (ETMM10): constant-stress model solution shifted in wall distance
difference: 1/y mode written out, ln(y)/y diffusion forcing and use for the y+ 50-150 model error not found; nearest work not excluded
would_change: Wilcox's log-layer perturbation analysis or the EPJ 2013 paper giving the 1/y and ln(y)/y terms would move it to N1
```

The shift invariance alone is N1.

**Sources**
- Aupoix: https://torroja.dmt.upm.es/congresos/ETMM10/1-Aupoix.pdf
- LRR 1975, JFM 68 (university course copy; check rights before filing): https://cfd.spb.ru/agarbaruk/doc/1975_Launder,%20Reece,%20Rodi_Progress%20in%20the%20development%20of%20a%20Reynolds-stress%20turbulence%20closure.pdf
- SSG/LRR: https://tmbwg.github.io/turbmodels/rsm-ssglrr.html and https://ntrs.nasa.gov/citations/20160006056
- Al-Sharif: https://cdn.intechopen.com/pdfs/21774/InTech-Reynolds_stress_transport_modelling.pdf
- Vreman & Kuerten: http://www.vremanresearch.nl/Vreman_Kuerten_Chan590_PF2014.pdf
- EPJ 2013: https://www.epj-conferences.org/articles/epjconf/pdf/2013/06/epjconf_efm2013_01097.pdf

**Lines for papers.md**

Already listed: Launder1975, Daly1970, MansourKimMoin1988, AupoixETMM10, AupoixSpalart2003, Wosnik2000, Cazalbou1994, Kalitzin2005. For Launder1975, MansourKimMoin1988 and AupoixETMM10, add the reading above.

```
| Vreman2014 | Vreman, A. W. & Kuerten, J. G. M. (2014). Statistics of spatial derivatives of velocity and pressure in turbulent channel flow. Phys. Fluids 26, 085103. Data: vremanresearch.nl Chan590_S1 | 10.1063/1.4891624 ; http://www.vremanresearch.nl/Chan590_S1.html | prior_art (origin shift before): pp. 1-6, 19-23 read; dissipation-rate budget, Re_tau 590 | open |
| Eisfeld2015conf | Eisfeld, B., Rumsey, C. & Togiti, V. Second-moment RANS model verification and validation using the Turbulence Modeling Resource website. AIAA paper (NTRS 20160006056; author list and number not checked) | https://ntrs.nasa.gov/citations/20160006056 | same: pp. 3-6, 18-19, 46-47 read; diffusion constants | open |
| TMRssglrr | NASA/TMBWG TMR, SSG/LRR Reynolds stress model page | https://tmbwg.github.io/turbmodels/rsm-ssglrr.html | same: constants | n/a |
| AlSharif2010 | Al-Sharif, S. F. Reynolds stress transport modelling. InTech book chapter (year unverified) | https://cdn.intechopen.com/pdfs/21774/InTech-Reynolds_stress_transport_modelling.pdf | same: PDF pp. 5-12 read | open |
| Cecora2012 | Cécora, R.-D., Eisfeld, B., Probst, A., Crippa, S. & Radespiel, R. (2012). Differential Reynolds stress modeling for aeronautics. AIAA 2012-0465 | doi? | same: cited by Eisfeld; not read | wanted |
| RodiMansour1992 | Rodi, W. & Mansour, N. N. Modeling the dissipation-rate equation with the aid of direct simulation data. In Studies in Turbulence, Springer (1992) | https://ntrs.nasa.gov/citations/19940035723 | same: record and abstract only | wanted |
| Lindgren2004 | Lindgren, B., Österlund, J. M. & Johansson, A. V. (2004). Evaluation of scaling laws derived from Lie group symmetry methods in zero-pressure-gradient turbulent boundary layers. J. Fluid Mech. | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/evaluation-of-scaling-laws-derived-from-lie-group-symmetry-methods-in-zeropressuregradient-turbulent-boundary-layers/1B9E1A784F321903C68CAA1413CCD56A | same: snippet only | wanted |
| EPJ2013pert | (authors not recorded) (2013). Perturbation analysis of k-omega and k-epsilon turbulent models. Wall functions. EPJ Web of Conferences (EFM 2012) | https://www.epj-conferences.org/articles/epjconf/pdf/2013/06/epjconf_efm2013_01097.pdf | same: snippet only, HTTP 403 | wanted |
| BushFendell1972 | Bush, W. B. & Fendell, F. E. (1972). Asymptotic analysis of turbulent channel and boundary-layer flow. J. Fluid Mech. 56, 657-681 | doi? | same: citation only | wanted |
```
