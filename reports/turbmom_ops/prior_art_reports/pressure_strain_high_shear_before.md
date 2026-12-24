**Prior-art check, BEFORE: one linear-in-b pressure-strain constant set for slow and fast shear plus the log layer. Rating N1.** The failure is known in outline. I did not find the joint five-constant infeasibility with error bands. Nothing was committed or changed.

**1. Is it known?**
- **Near-equilibrium only.** Speziale & Gatski 1994 (ICASE 94-10) say the standard hierarchy, linear in mean gradients, is theoretically justified only for homogeneous flows near equilibrium. Out of equilibrium, both slow and rapid parts depend nonlinearly on mean gradients at retarded times. They add that splitting a model such as SSG into slow and rapid for testing is ambiguous and misleading.
- **The class itself.** The SSG report (ICASE 90-5) says it could not match Tavoularis-Corrsin equilibrium and the rotating-shear RDT results together. It calls universal equilibria an intrinsic defect of the class.
- **High shear number.** Panda & Warrior 2017 plot LRR and SSG against Isaza & Collins at S* = 3, 15, 27. Both overpredict energy growth and underpredict |b12| at 15 and 27. Their own extended model also falls short in b12 there. These are their digitised points, not checked against the original.
- **Log layer with slow shear.** Abid & Speziale (ICASE 92-28): b_ij agree between homogeneous shear and the log layer if the Rotta coefficient is near 1. SSG (C1 = 1.7) fits both. In the log layer LRR gives b11, b12, b22 = 0.129, -0.178, -0.101 against Laufer's 0.22, -0.16, -0.15. This matches "slow ones alone fit".

**Check before using the finding.** Brethouwer 2005 (p. 306) gives S K/eps of about 17 for Lee, Kim & Moin, the same order as the buffer layer. If "20 to 30" was taken from S q^2/eps, it is twice S k/eps (unverified for Isaza & Collins).

**2. Remedies:** see the table below.

**3. Exact RDT**
- **What it fixes.** Only the isotropic limit, Crow's C3 = 4/5 (SSG eq. 65-66). SSG's C4 = 1.25 and C5 = 0.40 came from numerical optimisation, not RDT. LRR's one-parameter tie of 1.75 and 1.31 is from memory, unverified.
- **History, read by eye from Fu & Huang 2009, fig. 2:**

| | b22 at St 2 / 10 | b12 |
|---|---|---|
| RDT | -0.16 / -0.35 | peaks near -0.17 at St 2.5, about -0.06 at 10 |
| LRR | saturates near -0.11 | near -0.21 |
| SSG | saturates near -0.17 | near -0.16 |

- **Long-time limit** b11 to 2/3, b12 to 0: from memory, unverified.
- **Impossibility.** Fu & Huang show that any model with M = M(b), of any polynomial degree, gives one invariant-map path for all plane mean flows. RDT gives different paths for plane strain and shear (they credit Sjögren & Johansson 2000). This rules out matching both.
- I found **no published proof that a linear form cannot fit shear alone**, or the specific b_ij history.
- Reynolds & Kassinos 1995 argue that stresses alone lack the needed structure information (abstract fragments only).

**4. Rapid and slow parts as numbers**

| Data | Split? | Where |
|---|---|---|
| Lee, Kim & Moin run SHC (AR-345 HOM25) | yes: RPS, SPS, also dij and Mijpq | already in repo, `data/agard_ar345_homogeneous/HOM25/moonlee.dat` |
| Rogers, Moin & Reynolds (HOM23, TF-25) | not in the repo's HOM23 files; plotted by Speziale & Gatski from run C128U | TF-25 open; tables not checked |
| Sarkar 1995 (HOM24) | no (K, eps, b, SK/eps) | in repo |
| Brethouwer 2005 | figures only | digitised in repo |
| Torroja HST (Sekimoto, Dong) | not shown on the index page | torroja.dmt.upm.es/turbdata/HST/ |
| Isaza & Collins 2009 | no open numbers found | |

**5. Facts about the record**
- No source found that fits all five constants jointly to slow shear, fast shear and the log layer with stated errors.
- The fast runs are finite-St transients. A search summary says Isaza & Collins found the asymptotic state depends strongly on the initial S* (not read).
- I found no test that attributes the high-shear miss among the rapid term, the slow term and dissipation anisotropy, which SSG lumps into Π.
- Of Speziale-Xu, Girimaji, Panda-Warrior and Fu-Huang, I saw no wall test (the first two were not read). Panda & Warrior say wall testing is in progress.

**Remedies**

| Remedy | Constants and what set them | Tested on | Known failures |
|---|---|---|---|
| SSG: P/eps and invariant dependence | C1 3.4 (1.7 in the -2C1 form), C1* 1.8, C2 4.2, C3 0.8, C3* 1.3, C4 1.25, C5 0.4; decay, return to isotropy, shear, RDT | homogeneous, log layer, rotation | high S* (above); quadratic only in slow term |
| Speziale & Xu 1996, Padé non-equilibrium EASM | not obtained | homogeneous shear (snippet) | not read |
| Girimaji 2000, variable coefficients | not obtained; RDT and fixed-point analysis (snippet) | not read | not read |
| Panda & Warrior 2017: ellipticity, dissipation and length-scale anisotropy | rapid L2-L4 as curves from RDT-limit DNS; slow 3.1, 1.1, -0.6, -4.3, -15.8, -7.2, 8.4, 6.6, 9.8 | homogeneous only | b12 at S* 15, 27 |
| Fu & Huang 2009, rotation tensor in M | F = 1+27III-9II, t = (0.5+0.4 II_w)F, r = -2F, e1 = -0.2F, e2 = 0 | RDT only | rotation frequency wrong |
| Kassinos & Reynolds 1995, structure-based | rapid 5.9, 2, 7, 2.5; slow α 1.8, Cε -0.35, Cφ 1.3, Cγ 2.8, Cd 4/3, Cs 3, C0 11/6, CΩ 0.01; calibrated on shear | homogeneous; rotating pipe later (Poroseva 2000) | plane strain, axisymmetric expansion |
| Johansson-Hallbäck, Sjögren-Johansson nonlinear | not obtained | not read | path degeneracy above applies to any M(b) |
| Spectral (Mons, Cambon & Sagaut 2016) | not read | not read | not read |

**Read**
- **In full (5):** Abid & Speziale 1992; Speziale & Gatski 1994; Fu & Huang 2009; Panda & Warrior 2017; Kassinos & Reynolds 1995 (CTR brief).
- **In part:** SSG ICASE 90-5 (report pp. 13-31); Brethouwer 2005 (pp. 305-307).
- **Snippet or not read:** Lee, Kim & Moin; Isaza & Collins; De Souza et al.; Simonsen & Krogstad; Girimaji; Mishra & Girimaji; Sjögren & Johansson; Speziale & Xu; Reynolds & Kassinos.

**Sources**
- https://ntrs.nasa.gov/citations/19940024878
- https://ntrs.nasa.gov/citations/19920024690
- https://ntrs.nasa.gov/citations/19900008687
- https://www.tsfp-conference.org/proceedings/2009/vol_1-36.pdf
- https://arxiv.org/abs/1712.08005
- https://web.stanford.edu/group/ctr/ResBriefs95/kassinos.pdf
- https://www.mech.kth.se/~geert/papers/jfm542.pdf

**Papers to register** (also update `Kassinos1995` to read in full; its link is the CTR one above)
```
| SpezialeGatski1994 | Speziale, C. G. & Gatski, T. B. (1994). An alternative assessment of second-order closure models in turbulent shear flows. ICASE 94-10, NASA CR-194881 | https://ntrs.nasa.gov/citations/19940024878 | prior_art (linear PS, high shear): read | open NTRS |
| AbidSpeziale1993 | Abid, R. & Speziale, C. G. (1993). Phys. Fluids A 5, 1776; ICASE 92-28 | https://ntrs.nasa.gov/citations/19920024690 | same: read | open NTRS |
| FuHuang2009 | Fu, S. & Huang, S. (2009). 6th Turbulence and Shear Flow Phenomena, 226-231 | https://www.tsfp-conference.org/proceedings/2009/vol_1-36.pdf | same: read | open |
| PandaWarrior2017 | Panda, J. P. & Warrior, H. V. (2017). Pressure strain model with extended tensor bases | arXiv:1712.08005 | same: read | open |
| ReynoldsKassinos1995 | Reynolds, W. C. & Kassinos, S. C. (1995). Proc. R. Soc. Lond. A 451, 87-104 | 10.1098/rspa.1995.0118 | same: abstract fragments | wanted |
| Girimaji2003 | Girimaji, S. S., Jeong, E. & Poroseva, S. V. (2003). Phys. Fluids 15, 3209-3222 | doi? | same: snippet | wanted |
| MishraGirimaji2010 | Mishra, A. A. & Girimaji, S. S. (2010). Flow Turbul. Combust. 85, 593-619 | 10.1007/s10494-010-9290-3 | same: snippet | wanted |
```


```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: standard
read_in_full: 5
nearest: Speziale & Gatski 1994 (the linear-in-gradient hierarchy is justified only near equilibrium), with Panda & Warrior 2017 (LRR and SSG miss at S* 15 and 27)
difference: a joint fit over all five constants to slow shear, fast shear and the log layer within stated errors was not found (that quantification alone would be N2; lower rating taken)
would_change: Girimaji 2000 or Sjogren & Johansson 2000 stating that no fixed linear set covers both shear regimes would confirm N1 at higher confidence; if neither they nor any source states a fixed-constant failure for shear alone, and a second search agrees, up to N2
```
