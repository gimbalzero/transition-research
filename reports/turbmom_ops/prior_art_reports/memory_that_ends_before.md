**Prior art, stage BEFORE: the square or one-sided dilemma (Gisela; commit 584f9a4)**

**Summary**
1. The general conflict is old. Kraichnan (1961) showed that keeping more exact terms of the averaged answer can make it blow up at late times. His cure is to accept only closures that some model system obeys exactly ("realizability").
2. The one-sided push is also old: it is the direct-interaction (DIA) loss, answer times two-time average. C = G R is the "prior-time fluctuation-dissipation relation", used in Herring's self-consistent field theory and McComb's LET.
3. DIA is a counterexample to the dilemma as a general law. Without mean flow it is one-sided, right at second order and bounded. What it loses is harmless slow carrying.
4. I found no closure proved to forget by construction with a non-normal mean flow, and no two-time closure solved between no-slip walls with shear. Several key texts were out of reach.
5. Ratings: the dilemma in shear **N2**; the slogan **N1**, and too strong as a general rule.

**Check the item's wording first.** I had no git access. I read the three push pages at the commit through a web extraction tool that returned summaries and short quotes, not full text.
- simple-form gives its C = G R form "**C 0, exact 1**" at S t³, so *that* form does not meet the expansion. By the theory book, the full next form does.
- memory-end reports that "linear + h" ended with and without the cap. The full form without the cap did not end, and with the cap got no decision.
- So "C = G R meets the expansion" and "only a cap holds it" seem to mix two forms.

**1. Who met it, and under what name**
- **Kraichnan 1961 (full), random oscillator.**
  - Truncated series: right early, infinite late.
  - Cumulant discard: first n even derivatives exact and |G| <= 1, yet G does not tend to 0.
  - Random coupling (DIA): G = J1(2bt)/(bt), bounded and decaying.
  - Adding the next irreducible terms: better early, divergent late ("Inadmissible higher approximations", sec. 6).
- **Langevin form:** Kraichnan 1970 and Leith 1971, as cited by Krommes 2015. It secures possible averages. It is not by itself a proof that memory ends.
- **Realizable Markovian closure (Bowman, Krommes, Ottaviani 1993; earlier report):** the memory is a valid correlation if and only if Re(eta) >= 0, so negative parts are clipped. This is the nearest published "square for a sure end". The rate in the covariance equation stays unclipped.
- **Frederiksen et al. 2024 (pp. 15-24):** with waves, the choice of relation between C and G decides realizability. The symmetric one (X = 1/2) is safe. The prior-time one (X = 1, our C = G R by my reading of their eq. 60) is guaranteed only when rates are real.

**2. Decay with a non-normal mean flow; walls**
- **Inhomogeneous DIA and QDIA:** stated realizable through Langevin equations with a mean field (Frederiksen 2017, full). That paper contains no decay proof.
- **Why decay is not automatic (my inference):** Kraichnan's bound |G| <= 1 rests on a conserved total. A mean flow that feeds swirls removes it.
- **Bowman's thesis (p. 78)** says responses in a turbulent system "will eventually decay". On the pages I read this is stated, not proved.
- **Homogeneous shear:** Domaradzki & Orszag 1987 solved DIA numerically (abstract). Dropping triple correlations left energetics qualitatively right, but two-time quantities differed considerably. Whether memory ended: not seen.
- **LRA in shear:** Yoshida et al. 2003, inertial range only (earlier report).
- **Walls:**
  - Kraichnan's 1964/1972 inhomogeneous DIA "has not been numerically implemented" (Frederiksen 2017, p. 3).
  - Herring 1968 solved DIA for convection between *slippery* plates, Rayleigh number 657 to 1.25e4 (abstract, through a search summary).
  - Turner et al. 2000: free-slip channel, EDQNM-type closure (report pp. 1-3 and abstract).
  - Canuto et al. 1990: DIA spectrum in a channel with a fitted anisotropy (earlier report).
  - CE2 between walls has no eddy memory. CE3 needs an added damping time and further measures to be realizable (search summary).
- **Cost:** homogeneous DIA scales as Nt³Nk + Nt²Nk² (Bowman, p. 77). I found no size or cost for no-slip walls with shear.
- **Not found:** channel DIA by Martin and co-workers; wall details for Dannevik or Laporta. **Not searched separately:** Holloway, and Leslie's and Yoshizawa's shear treatments.

**3. Bounds and theorems**
- **Second-order truncation (Bourret equation):** exact if the random coefficient is a two-valued Markov process times a fixed matrix; otherwise justified for small Kubo number (Brissaud & Frisch 1974, full). They call the usefulness of Kraichnan's equation as an approximation "questionable" for linear problems.
- **Pair averages do not fix the answer:** their Kubo-Anderson models share a covariance, yet G depends on the whole one-time distribution.
- **Rigorous flux bounds:** Krommes & Smith 1987 (abstract) bound passive transport, including with time-dependent constraints. They bound a flux, not the answer G.
- **Memory equations with positive definite kernels:** stability results exist (Staffans 1975, 1976; abstracts, scalar as far as I saw). I found none for a non-normal mean part.
- **No theorem found** that a bound, harmless slow carrying and low-order exactness exclude each other for pair closures. Kraichnan's oscillator is an example, not a proof.

**4. Slow carrying in a realizable amplitude model**
- **Two-time closures: none found.** Bowman (p. 55) reports that Kraichnan (1971) "sought in vain" for a realizable modification of DIA that restores this invariance. No amplitude equation was known for the Lagrangian closures (p. 54).
- The 2024 review (p. 19) still says quasi-Lagrangian closures are not guaranteed realizable.
- **One-time closures: yes.** The test-field model has the invariance (Bowman, p. 76) and a Langevin basis, at the price of a heuristic memory.
- **Other routes:** decimation can impose the invariance (Bowman, p. 57). Regularised DIA cuts distant partners with an empirical number (alpha = 6).
- **Lead, not checked:** Chekroun & McWilliams 2026 (abstract) claim a stochastic 2-D closure that addresses spurious sweeping.

**5. Untried, as far as I can see**
- A proof, or counterexample, that memory ends for DIA-type loss with a non-normal mean flow.
- The S t³ shear term as a test of published closures. By my inference Eulerian DIA should pass it at fixed places, since it keeps the linear operator and the second order in coupling. Worth a hand check.
- A no-go theorem for the three demands together.
- A two-time closure between no-slip walls with shear.
- A two-time average carried separately from G R on the moving fluid, with a model behind it.

Confidence is medium for the first three and low for walls (Leslie 1973 ch. 15 and Laporta's thesis unread).

```
NOVELTY (the dilemma in shear or between walls)
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Kraichnan 1961, J. Math. Phys. 2, 124: more exact terms give an inadmissible late answer; only model-backed closures stay bounded
difference: the third-order-in-time shear term as the exactness test, a non-normal mean flow, and the square versus C = G R choice on the moving fluid
would_change: Kraichnan 1964/1971/1972 or Leslie 1973 stating it with mean shear, to N1
```
```
NOVELTY ("a one-sided push for exactness, a square for a sure end")
stage: before
rating: N1
confidence: medium
depth: standard
read_in_full: 3
nearest: Kraichnan 1961 with Bowman, Krommes & Ottaviani 1993 (realizability; clipped rates)
difference: wording only; as a general rule DIA without mean flow contradicts it (one-sided, second-order exact, bounded)
would_change: a proof that the two exclude each other with mean shear, to N2 or higher
```

**Sources**

*Read in full*
- Kraichnan 1961, Dynamics of nonlinear stochastic systems, J. Math. Phys. 2, 124, doi:10.1063/1.1724206 ([course copy](https://courses.physics.ucsd.edu/2020/Winter/physics116/Kraichnan-Random%20Coupling%20Model_W17.pdf))
- Brissaud & Frisch 1974, Solving linear stochastic differential equations, J. Math. Phys. 15, 524, doi:10.1063/1.1666678 ([course copy](https://courses.physics.ucsd.edu/2017/Winter/physics218a/Frisch-Brissaud%20Stoch%20Diff%20Equ.pdf))
- Frederiksen 2017, [arXiv:1704.03807](https://arxiv.org/abs/1704.03807)

These two course copies are publisher PDFs on a university page. Check them against the get-papers rules before filing.

*Read in part*
- Bowman, thesis 1992 (2nd ed. 1998), pp. 54-57, 70-78: [PDF](https://www.math.ualberta.ca/~bowman/publications/thesis.pdf)
- Krommes 2015 (year from memory), tutorial, pp. 1-20, 39-44: [OSTI](https://www.osti.gov/servlets/purl/1256594)
- Frederiksen, Kitsios & O'Kane 2024, pp. 15-24: [arXiv:2407.10085](https://arxiv.org/abs/2407.10085)
- Turner et al. 2000, LA-UR-00-1997, opening pages: [OSTI](https://www.osti.gov/servlets/purl/768978)

*Abstract or search summary only*
- [Domaradzki & Orszag 1987](https://portal.mardi4nfdi.de/wiki/Item:Q1116790), J. Sci. Comput. 2, 227
- [Krommes & Smith 1987](https://www.osti.gov/biblio/6362908), Ann. Phys. 177
- [Kraichnan 1972](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/testfield-model-for-inhomogeneous-turbulence/695078F03873A65A12A2400C4F3EF74A), JFM 56, 287
- [Herring 1968](https://ntrs.nasa.gov/citations/19680012425), NASA preprint
- [Staffans 1975](https://www.ams.org/proc/1975-051-01/S0002-9939-1975-0370081-8/); [1976](https://www.ams.org/tran/1976-218-00/S0002-9947-1976-0458086-5/)
- [Marston & Tobias 2023](https://arxiv.org/abs/2205.05513), for CE2/CE3
- [Chekroun & McWilliams 2026](https://arxiv.org/abs/2608.06606)

*From our earlier reports, not reopened:* Bowman, Krommes & Ottaviani 1993; Yoshida et al. 2003; Canuto et al. 1990.
*Cited only, through the above:* Kraichnan 1964, 1970, 1971; Leith 1971; Herring 1965; McComb 1974.

**Wanted, not reached**
- Kraichnan 1964 (Phys. Fluids 7, 1048 and 1169), 1970, 1971 (JFM 47, 513), 1972 full text
- Leslie 1973, ch. 15
- Domaradzki & Orszag 1987, full text
- Frisch & Bourret 1970, Parastochastics, J. Math. Phys. 11, 364 (abstract page blocked)
- Kim & Krommes 1988, J. Stat. Phys. (volume unverified)
- Kramer, Majda & Vanden-Eijnden 2003
- Dannevik 1985, NCAR/CT-85
- Laporta thesis 1995; Laporta & Bertoglio 1995
- Krommes 2002, Phys. Rep. 360, 1 (not tried here)

**To register in papers.md**
- New keys: Kraichnan1961, BrissaudFrisch1974, FrischBourret1970, DomaradzkiOrszag1987, KrommesSmith1987, KimKrommes1988, Krommes2015, Herring1968, Dannevik1985, TurnerEtAl2000, ChekrounMcWilliams2026, Staffans1975, Staffans1976. Details as above.
- Update Frederiksen2017QDIA from "abstract" to "read in full", and add the page ranges above to Bowman1992thesis and FrederiksenKitsiosOKane2024.
