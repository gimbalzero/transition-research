Prior-art check: Claims A and B (four-mode random-phase NS, periodic box). Commit f8ee62b. Neither claim appears to be already registered in papers.md or prior_art.md.

**Claim A: is it already known?**
- Parts of it are known:
  - Generating triple correlations perturbatively from random-phase or Gaussian initial data is the standard starting point of the Wyld and Martin–Siggia–Rose expansions, Kraichnan's direct-interaction approximation (DIA) and the cosmological one-loop bispectrum (Scoccimarro et al. 1998).
  - The leading-order term vanishing at equal amplitudes looks like the known detailed-balance property: quasi-normal transfer is zero at equipartition. This is from memory and unverified for this exact setting.
  - Triad truncation departing strongly from full Euler is stated by Moffatt (2014). His abstract says truncated and exact evolutions from the same initial data contrast "markedly". He does not state a sign reversal of a generated phase correlation.
  - Biferale et al. (2012) show that Galerkin decimation can reverse the direction of the energy flux. That is a different mechanism: it removes triads by helicity sign, not paths that leave the original wavevectors and return.
  - Picard and tree series for NS exist. Sinai (2005) gives a convergent power series. Gubinelli's rooted-tree preprint is on arXiv as math-ph/0511041; I did not confirm a journal venue. Morosi and Pizzocchero use Taylor-in-time and Reynolds-expansion a-posteriori bounds on the torus.
- **Not found:** the coefficient C(t), the sign change at t = 0.2235, the full-versus-truncated t^3 coefficients (440 − 222m² against 160), or any statement that a truncated few-mode model gives the opposite sign of a generated correlation to the full equations.
- Triad-phase work (Murray & Bustamante 2018; Buzzicotti et al. 2016; Kang, Protas & Bustamante 2021) studies phase alignment in forced, developed flows, not exact early-time generation from random phases.
- Catalan-number majorants of Picard trees: I found no source for this. It may be standard combinatorics, but that is unverified.

**Claim A: what is new.** The explicit all-time sign result, and the demonstration that truncation reverses the early sign, appear new. I am moderately sure; this was a web search only, and I did not read Kraichnan (1963) or Orszag & Bissonnette (1967) in full. No result giving the opposite of Claim A was found.

**Claim B: is it already known?**
- The principle is textbook. Fourth-order cumulants enter the third-moment equation, so second-order statistics do not close the hierarchy (Millionshchikov hypothesis; Proudman & Reid 1954).
- The known failures of dropping them:
  - Ogura (1963): negative energy spectra under the zero-fourth-cumulant approximation.
  - Orszag (1970): proposed EDQNM as the fix.
  - Kraichnan (1957): questioned the normal relation between fourth- and second-order moments.
  - Kraichnan (1963) and Orszag & Bissonnette (1967): few-mode systems on which quasi-normal and Wiener–Hermite closures fail.
- Choi, Lvov & Nazarenko (2004/5) show in wave turbulence that random phases stay random for any amplitude statistics, and that the joint amplitude law matters.
- Lumley (1978) treats realizability. Pope (2000) states the closure problem; I did not check the chapter and section, so that is unverified.
- **Not found:** an explicit pair of ensembles with identical two-point covariance, energy and dissipation in every realization whose Reynolds-stress t² coefficients have opposite signs (+34 against −398).

**Claim B: what is new.** The qualitative statement is long known and is the content of the closure problem. What appears new is the minimal, explicit, opposite-sign counterexample with per-realization constraints. I am fairly sure such explicit constructions are rare, but I cannot exclude one in Monin & Yaglom vol. 2 or in Kraichnan's few-mode papers, none of which I read. No result giving the opposite of Claim B was found; it would contradict the known non-closure.

**Sources** (statements are from the abstracts or indexes I could reach, not the full texts)
- Moffatt, H.K. (2014). Note on the triad interactions of homogeneous turbulence. JFM 741, R3. https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/note-on-the-triad-interactions-of-homogeneous-turbulence/1ECE81C572892534EA758B6E873B5384
- Waleffe, F. (1992). The nature of triad interactions in homogeneous turbulence. Phys. Fluids A 4, 350–363. doi:10.1063/1.858309
- Murray, B.P. & Bustamante, M.D. (2018). JFM 850, 624–645. arXiv:1705.08960
- Buzzicotti, M., Murray, B.P., Biferale, L. & Bustamante, M.D. (2016). EPJE 39, 34. doi:10.1140/epje/i2016-16034-5; arXiv:1509.04450
- Kang, D., Protas, B. & Bustamante, M.D. (2021). Alignments of triad phases in 1D Burgers and 3D Navier-Stokes flows. arXiv:2105.09425 (venue not confirmed)
- Cichowlas, C., Bonaïti, P., Debbasch, F. & Brachet, M. (2005). PRL 95, 264502. arXiv:nlin/0410064
- Biferale, L., Musacchio, S. & Toschi, F. (2012). PRL 108, 164501. arXiv:1111.1412
- Sinai, Ya.G. (2005). J. Stat. Phys. 121, 779–803
- Gubinelli, M. Rooted trees for 3d Navier-Stokes equation. arXiv:math-ph/0511041 (venue not confirmed)
- Morosi, C. & Pizzocchero, L. arXiv:1104.3832; arXiv:1304.2972
- Scoccimarro, R. et al. (1998). ApJ 496, 586–604. arXiv:astro-ph/9704075
- Wyld, H.W. (1961). Ann. Phys. 14, 143–165. doi:10.1016/0003-4916(61)90056-2
- Kraichnan, R.H. (1963). Phys. Fluids 6, 1603–1609
- Kraichnan, R.H. (1957). Phys. Rev. 107, 1485–1490
- Proudman, I. & Reid, W.H. (1954). Phil. Trans. R. Soc. A 247, 163–189
- Ogura, Y. (1963). JFM 16, 33–40. doi:10.1017/S0022112063000562
- Orszag, S.A. (1970). JFM 41, 363–386. doi:10.1017/S0022112070000642
- Orszag, S.A. & Bissonnette, L.R. (1967). Phys. Fluids 10, 2603–2613. doi:10.1063/1.1762082
- Choi, Y., Lvov, Y. & Nazarenko, S. Joint statistics of amplitudes and phases in wave turbulence. arXiv:math-ph/0412046 (Physica D venue not confirmed)
- Lumley, J.L. (1978). Adv. Appl. Mech. 18, 123–176 (start page 123 or 124 per source)

**Papers to register** (lines for `reports/turbmom_ops/papers.md`)
| Moffatt2014 | Moffatt (2014) Note on the triad interactions of homogeneous turbulence, JFM 741 R3 | doi:10.1017/jfm.2013.637 (unverified DOI; Cambridge page above) | prior_art (Claim A) | ? |
| Waleffe1992 | Waleffe (1992) Phys. Fluids A 4, 350 | doi:10.1063/1.858309 | prior_art (A) | ? |
| MurrayBustamante2018 | JFM 850, 624 | arXiv:1705.08960 | prior_art (A) | Drive |
| Buzzicotti2016 | EPJE 39, 34 | arXiv:1509.04450 | prior_art (A) | Drive |
| KangProtasBustamante2021 | arXiv:2105.09425 | arXiv | prior_art (A) | Drive |
| Cichowlas2005 | PRL 95, 264502 | arXiv:nlin/0410064 | prior_art (A) | Drive |
| Biferale2012 | PRL 108, 164501 | arXiv:1111.1412 | prior_art (A) | Drive |
| Sinai2005 | J. Stat. Phys. 121, 779 | — | prior_art (A) | ? |
| Gubinelli_trees | Rooted trees for 3d NS | arXiv:math-ph/0511041 | prior_art (A) | Drive |
| MorosiPizzocchero | a-posteriori NS/Euler | arXiv:1104.3832 | prior_art (A) | Drive |
| Scoccimarro1998 | ApJ 496, 586 | arXiv:astro-ph/9704075 | prior_art (A) | Drive |
| Wyld1961 | Ann. Phys. 14, 143 | doi:10.1016/0003-4916(61)90056-2 | prior_art (A) | ? |
| Kraichnan1963 | Phys. Fluids 6, 1603 | — | prior_art (A,B) | ? |
| Kraichnan1957 | Phys. Rev. 107, 1485 | — | prior_art (B) | ? |
| ProudmanReid1954 | Phil. Trans. A 247, 163 | — | prior_art (B) | ? |
| Ogura1963 | JFM 16, 33 | doi:10.1017/S0022112063000562 | prior_art (B) | ? |
| Orszag1970 | JFM 41, 363 | doi:10.1017/S0022112070000642 | prior_art (B) | ? |
| OrszagBissonnette1967 | Phys. Fluids 10, 2603 | doi:10.1063/1.1762082 | prior_art (B) | ? |
| ChoiLvovNazarenko2005 | Joint statistics of amplitudes and phases | arXiv:math-ph/0412046 | prior_art (B) | Drive |
| Lumley1978 | Adv. Appl. Mech. 18, 123 | — | prior_art (B) | ? |
