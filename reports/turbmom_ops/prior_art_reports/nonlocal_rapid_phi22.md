PRIOR-ART REPORT: nonlocal-rapid-phi22 (stage BEFORE, shallow)

**Is it already known?** Mostly yes, in parts. The exact non-local integral for the rapid pressure-strain is classical. A closed non-local rapid form built on a homogeneous two-point correlation with an integral length is published (Hamlington & Dahm 2009). Durbin's elliptic relaxation is the implicit-kernel version, including the wall. One thing was not found: an a-priori test of a mean-shear Green's-function rapid φ22 against budgets in separated flow (step, hill, curved step). Every a-priori test on separated flow that I found uses local models only.

**In what form**
- Chou 1945, Rotta 1951, Crow 1968 (cited by Hamlington & Dahm, verified there): the rapid part is the integral Π^r_ij(x) = (1/π)∫ ∂U_k/∂x_l(x̂) · [two-point correlation](x, x̂) d³x̂ / |x−x̂|. If ∂U/∂x is held constant across the correlation length, this reduces to (4/5)kS_ij. Rotta 1951 already derived some second-order (non-local) components.
- Hamlington & Dahm 2009 (read in full): Taylor expansion of the mean gradient inside that integral, with isotropic homogeneous R_il(r), f = exp(−r/Λ) and Λ = 0.23 k^{3/2}/ε. The result is Π^r/k = (4/5)S + Σ_{n≥2} C2^(n) Λ^{2n−2}(∇²)^{n−1}S, where C2^(2) = 68/315. A Gaussian-f variant is given for low Re. There is no wall or image term and no test of any kind.
- Kim 1989 (NASA TM-101084, abstract and introduction read): the rapid/slow Green's-function split on channel DNS. Slow pressure is larger than rapid except near the wall. Near the wall the pressure-strain contributions are local; away from it they are global.
- Bradshaw, Mansour & Piomelli 1987 (abstract only): on channel DNS the local approximation agrees closely with the exact pressure-strain outside the viscous sublayer.
- Manceau, Wang & Laurence 2001 (open copy blocked; secondary sources only): an a-priori two-point analysis of the redistribution integral on channel DNS at Re_τ 590. The isotropic kernel assumed by elliptic relaxation is faulty. The correlation is asymmetric across the channel, and this produces a spurious amplification in the log layer.
- Gerolymos, Sénéchal & Vallet 2013 (abstract): an exact Green's-function split into rapid, slow, volume and wall-echo parts, channel only.
- Durbin 1991/1993 and Manceau & Hanjalić 2002 (EB-RSM): an implicit exponential kernel acting on the whole redistribution term, with L from k and ε. Already in prior_art.md, not repeated.
- Demuren et al., CTR 1996 (search snippet, unverified): in DNS of mixing layers and wakes, the velocity/pressure-gradient term is mostly rapid.
- Poroseva 2006 (arXiv, abstract): a rapid model with inhomogeneity-dependent coefficients, tested on wake and mixing-layer DNS.
- Mishra & Girimaji 2017 (JFM 811, abstract): non-local pressure dynamics cannot be fully captured by single-point closures.

**Known failures and criticisms**
- Jeyapaul & Rumsey 2013 (read except pages 7-11): local IP, LRR, SSG, SL, FLT and TCL models were tested a priori on the converging-diverging channel, the periodic hill (LES) and the curved step (LES). All fail near separation where P/ε > 3. They match better further into the bubble. Near the wall they give the wrong sign for the normal components. The authors cite Bentaleb et al. for non-locality, but test no non-local model.
- Parneix, Laurence & Durbin 1996 (CTR, abstract): a "differential a-priori" test of an SSG model with elliptic relaxation on the Le-Moin step DNS. Too little pressure-strain transfer to the normal stress, not fully fixed.
- Hamlington & Dahm neglect the wall-echo and Stokes parts and the anisotropy of the two-point correlation. Manceau et al. 2001 show that the isotropic kernel is wrong near walls.

**What is untried (medium-low confidence)**
- An a-priori evaluation of a rapid φ22 kernel built on the mean shear, with a wall image, on separated-flow budgets.
- Using that kernel to explain the difference between crest separations and the sharp step.
- R12 = −a·v′² closed with a non-local φ22.

The ratio a ≈ 0.66-0.69 for the plane layer is already registered (Eisfeld, in prior_art.md). The v2-f eddy viscosity ν_t = C_μ v′²T (C_μ ≈ 0.22, unverified) is the nearest published "v′² carrier" form. It is not a constant ratio of −uv to v′².

**Sources** (register lines below)

| key | citation | link | use | status |
|---|---|---|---|---|
| HamlingtonDahm2009 | Hamlington, P. E. & Dahm, W. J. A. (2009). Nonlocal form of the rapid pressure-strain correlation in turbulent flows. Phys. Rev. E 80, 046311 | arXiv:0906.2755; 10.1103/PhysRevE.80.046311 | prior_art (nonlocal-rapid-phi22); read in full | open (upload) |
| JeyapaulRumsey2013 | Jeyapaul, E. & Rumsey, C. L. (2013). Analysis of highly-resolved simulations of 2-D humps toward improvement of second-moment closures. AIAA paper (number unverified) | https://ntrs.nasa.gov/citations/20130003229 | prior_art (nonlocal-rapid-phi22); read except pp. 7-11 | open NTRS (upload) |
| Kim1989 | Kim, J. (1989). On the structure of pressure fluctuations in simulated turbulent channel flow. J. Fluid Mech. 205, 421-451 (pages unverified); NASA TM-101084 | https://ntrs.nasa.gov/citations/19890013489 | prior_art; abstract and introduction | open NTRS (upload) |
| BradshawMansourPiomelli1987 | Bradshaw, P., Mansour, N. N. & Piomelli, U. (1987). On local approximations of the pressure-strain term in turbulence models. CTR Summer Program 1987 (SU-CTR-S87), 159-164 | https://ntrs.nasa.gov/citations/19880013702 (volume) | prior_art; abstract only | wanted |
| Gerolymos2013 | Gerolymos, G. A., Sénéchal, D. & Vallet, I. (2013). Wall effects on pressure fluctuations in turbulent channel flow. J. Fluid Mech. 720, 15-65 | 10.1017/jfm.2012.633; arXiv:1101.1876 | prior_art; abstract only | open (upload) |
| Parneix1996CTR | already registered; add "Parneix, Laurence & Durbin, Second moment closure analysis of the backstep flow database"; abstract | NTRS 19970014655 | | |
| MishraGirimaji2017 | Mishra, A. A. & Girimaji, S. S. (2017). Toward approximating non-local dynamics in single-point pressure-strain correlation closures. J. Fluid Mech. 811, 168-188 | Cambridge (abstract) | prior_art; abstract only | wanted |
| Poroseva2006 | Poroseva, S. V. (2006). Modeling the "rapid" part of the velocity/pressure-gradient correlation in inhomogeneous turbulent flows | arXiv:physics/0611262 | prior_art; abstract only | open |
| Demuren1996CTR | Demuren et al. (1996). CTR Summer Program 1996, rapid/slow split in mixing-layer and wake DNS (title and authors unverified) | https://web.stanford.edu/group/ctr/ctrsp96/demuren | prior_art; snippet only | open |
| ManceauWangDurbin1998 | Manceau, R., Wang, M. & Durbin, P. (1998). CTR Summer Program 1998 (title unverified) | swap.stanford.edu archive of ctrsp98/manceau.pdf | not read (403) | wanted |

**Unread:**
- Manceau, Wang & Laurence 2001 (HAL behind bot protection)
- Manceau, Wang & Durbin 1998
- Durbin 1991 and 1993
- LRR 1975, Gibson & Launder 1978, Chou 1945, Rotta 1951 (not opened)
- Cambon & Scott (not opened)
- Hamba 2005 (already registered)
- Le, Moin & Kim 1997 budgets
- Bentaleb, Lardeau & Leschziner 2011/2012

The Jeyapaul PDF is cached at /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797122431234-q1kvzs.pdf. The Hamlington & Dahm PDF is at .../webfetch-1797122464003-ui4v29.pdf in the same directory.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Hamlington & Dahm 2009 (non-local rapid pressure-strain from the exact integral, Λ = 0.23k^{3/2}/ε, untested); Jeyapaul & Rumsey 2013 (a-priori pressure-strain on hill and curved step, local models only)
difference: an a-priori test of a mean-shear Green's-function kernel (with wall image) on separated-flow φ22 budgets, used to explain crest vs step; nearest work not excluded
would_change: an a-priori test of a non-local rapid kernel on step, hill or hump budgets (possibly Manceau et al. 2001 follow-ups, or Bentaleb, Lardeau & Leschziner 2011/2012) would lower the rating toward N1
```

Other parts of the item:
- The kernel form itself is N1 (Chou/Rotta integral; the Hamlington-Dahm series is equivalent after rearrangement).
- R12 = −a·v′² with a ≈ 0.67 is N1 (ratio values published).

Sources:
- https://arxiv.org/pdf/0906.2755
- https://ntrs.nasa.gov/api/citations/20130003229/downloads/20130003229.pdf
- https://ntrs.nasa.gov/api/citations/19890013489/downloads/19890013489.pdf
- https://arxiv.org/abs/1101.1876
- https://ntrs.nasa.gov/citations/19970014655
- https://arxiv.org/abs/physics/0611262
- https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/toward-approximating-nonlocal-dynamics-in-singlepoint-pressurestrain-correlation-closures/8D951270CA2598145ABFBBB2B460E476
- https://core.ac.uk/works/24878282