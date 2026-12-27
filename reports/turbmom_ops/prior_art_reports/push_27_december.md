# Prior art: next form, cap, exact laws on pairs, self-chosen series (Friederun)

**Access.**
- The four judge/push item pages are not in the local checkout. I read them at commit 8e62264 from the public repository, through a reader that summarises. I did not see their exact wordings. The theory book was read locally, as checked out.
- "New to papers.md" was checked against the local copy. At the commit I saw only the first 100,000 of 340,379 characters, so check keys before adding.
- [F] read in full; [P] pages read; [A] abstract or publisher page; [S] search summary; [E] earlier project report.

| Item | Rating | Known as | Published constants, known failures | Untried, as far as I found |
|---|---|---|---|---|
| **1. Next form, (3) to (8), and between walls** | **N2** | Lagrangian renormalised approximation (LRA: Kaneda 1981; Kida & Goto 1997). With mean flow: Yoshida et al. 2003; two-scale LRA (Ariki 2019). Eulerian relatives: Kraichnan 1964 and 1972, Yoshizawa, Frederiksen's quasi-diagonal closure | See below | Main flow kept whole inside the *path-read* answer at second order (S, Z, B); its wall form; a forward solve |
| **2. The cap** | **N2** (the inequality alone N1) | Realisable Markovian closure (Bowman, Krommes & Ottaviani 1993), realisable test-field model (Bowman & Krommes 1997) | See below | Least-change map on whole memories, on all legs, read on paths |
| **3. Exact laws and pairs** | **A: N2. C: N1. Greatest disorder: N2** | Auxiliary functions, sum of squares; moment problems with escaping mass | See below | A for the fluid's trio laws; the half-slope result |
| **4. Self-chosen series** | **N1** (the four energy-keeping forms on nets: N2) | Self-consistent expansion; Martin–Siggia–Rose (MSR) vertex renormalisation; 2PI expansions | See below | Next order with whole memories for Navier–Stokes, above all on paths |

## 1. Next form
- **Kida & Goto** reach Kaneda's equations by Kraichnan's own perturbation, with no free parameter; skewness -0.66 [A]. Gotoh & Kaneda 2023 give a box constant of 1.73 [E]. Okamura's later Lagrangian closure gives 1.779 and -0.49 [S].
- **Yoshida et al. 2003:** LRA with mean shear, inertial range only, two universal constants; no stress, growth rate or solved energy-carrying range [E].
- **Ariki 2019** is the nearest in aim: "without relying on any empirical parameters", with mean-flow and fluctuation paths both used. But strain, vorticity and inhomogeneity are *perturbations* (parameters chi and delta) about a round field, eqs. (2.41) to (2.52) [P, pp. 1–20]. Ours keeps them at zeroth order. That is the main named difference.
- **The older two-scale theory** gives an eddy-viscosity constant of 0.123. By Ariki's account it depends on the frame and removes an infrared divergence by hand [P].
- **Frederiksen 2012** keeps a general mean field in the two-time answer, also for 3-D flow. It works at fixed waves, and a cut-off parameter is put in to localise interactions [A, by the reader]. If "main flow whole at second order" were the claim, this would make it N1.
- **Non-uniqueness has precedent:** results of Lagrangian closures depend on whether labelling or measuring time is differentiated, and on the variables chosen [S].
- **"Rapid distortion with fading"** is Cambon's EDQNM2 family, already rated here.
- **Not opened:** Kraichnan 1964 and 1972, Leslie 1973.

## 2. The cap
- **C = G R is known not to be safe.** Bowman et al. compare C(t,t') = R(t,t')C(t) with R(t,t')C(t') and say neither guarantees possible averages (eqs. 59–60) [P, pp. 9–18]. Our finding on this point is N1.
- **Their cure:** C = C^½(t) r C^½(t'), possible if and only if Re eta >= 0 (Theorem 2). For many fields, the Hermitian part of S⁻¹ eta S must not be negative, and negative eigenvalues are set to zero (eqs. 76–86).
- **Does ours reduce to theirs?** Partly. This is my algebra, not judged:
  - In a steady state with a constant loss, "G R Gᴴ <= R at every age" is the same condition as theirs.
  - The repair differs. They clip a rate, and only on the two partner legs; the answer of k itself keeps the unclipped rate. Ours changes G itself, by the nearest point.
  - In time, ours asks only that each birth be possible with now. Theirs makes all times possible together. For one field ours is the weaker demand.
- **Known limits of theirs:** possible is not the same as steady. By their own account clipping does nothing in a steady state, provided that state's two-time average is possible.

## 3. Exact laws
- **C.** Goulart & Chernyshenko 2012 say one should generally not expect a second-order function other than the energy, and take products of energies as the top part of higher ones; the degree must be even [P, pp. 10–18]. Chernyshenko shows that the background method is a quadratic auxiliary functional, and that for higher polynomials the nonlinearity must conserve the highest part [A, by the reader]. The explicit "cubic adds nothing" and "E² + cubic + quadratic is lowest" were not found stated.
- **A and rare events.** Junk 1998, and Hauck, Levermore & Tits 2008: entropy problems with moment constraints can have no solution, because moments aren't continuous in the natural topology [S]. This is our mechanism in gas theory. I found no transfer to the fluid's trio laws.
- **Greatest disorder.** Edwards & McComb 1969 used maximum entropy to choose a decay rate, not a mean profile [S]. T.-W. Lee 2019 applies a maximum-entropy principle to channels, with another definition [S]. "Stress tends to half" was not found. My remark, unchecked: it equals the value that maximises <-uv>(tau - <-uv>), the integrand of classical bound theory.

## 4. Self-chosen series
**Has the next order been computed with whole memories? Yes, for small models. For Navier–Stokes I found none.**
- **Random oscillator** (Kraichnan 1961, told by Krommes 2002 [P, pp. 82–88, 158–162]). Memory time: exact 1.25, first order 1, next order 1.27. But higher polynomial orders "need not be" well behaved.
- **Stellar orbits, strongly coupled** (Flores & Fouvry II [P, main text]). Next order in the *full* vertex: largest error falls from about 0.15 to 0.03. Next order in the *bare* vertex: diverges at late times, and the authors say more such loops would only worsen it. Cost: 62 h on 128 cores per round; the order after that, about a million years.
- **Classical and quantum fields** (Aarts, Laurie & Tranberg 2008 [F]). With 10 or more components the two orders are practically indistinguishable. At N = 4 and weaker coupling the exact result lies *between* them. The memory could not be cut at the higher order.
- **Edwards & Schwartz** build the self-consistent expansion for stirred Navier–Stokes at second order; no convergence proof found [S].

**Remedies when steps swing and grow:**
1. Expand in the full vertex, not the bare one (Flores & Fouvry; MSR).
2. Padé with the full answer held fixed (Kraichnan 1968, 1970). Convergence is "largely unknown", and Gaussian term-by-term series may not fix the function at all.
3. Continued fractions (Krommes 1984), unexplored.
4. Choose the starting system anew at each order: proven to converge exponentially for one anharmonic oscillator (Remez & Goldstein 2018 [A]).
5. Shifted or homotopic action (Rossi et al. 2016; Kim et al. 2021) [A/S].

**Warning:** a dressed series can converge to a *wrong* answer (Kozik et al. 2015 [S]). Steps that shrink are no proof.

**Do rings cancel or add with very many partners?** Not known for real turbulence.
- *For cancelling:* in the noisy Burgers equation in one dimension, vertex corrections run from -100% to +100% but change the result by less than 5% (Frey, Täuber & Hwa 1996 [P, pp. 1–14]). The authors call this a puzzle and don't claim it for higher dimensions.
- *For small:* Goto & Kida argue that the direct-interaction closure holds when many modes couple sparsely, each pair sharing at most one trio, and that Navier–Stokes in a periodic box has this property. Their tests are on model systems [S].
- *Against taking it for granted:* the large-N models that make rings vanish use random or many-copy couplings (Mou & Weichman 1993; Eyink 1994, with corrections in 1/√N [S]). That is another system, not the fluid.

## Threat and help
**Most threatening:** Flores & Fouvry II. In a strongly coupled system with quadratic coupling, pair closure is good but visibly wrong at late age. The cure needs the full three-point vertex, and its cost is prohibitive even for a round toy. If fluids behave alike, our second-order form carries an error that no choice of inserting full answers removes. The same authors find that the pair closure already captures the strong three-point signals, so this is a limit, not a refutation. **Most helpful:** Bowman, Krommes & Ottaviani 1993. It offers a published many-field construction that is possible at all times together, keeps every quadratic invariant and has a Langevin system behind it. Our cap lacks the first and has not been shown to have the last. The price is a memory made of rates, and it says nothing about reading on paths.

## Ratings
| Item | stage | rating | confidence | depth | nearest | would change it |
|---|---|---|---|---|---|---|
| next form and its wall writing | after | N2 | medium | shallow, 0 in full | Ariki 2019; Yoshida, Ishihara & Kaneda 2003; Frederiksen 2012 | Kraichnan 1964/1972 or Leslie 1973 giving a path-read answer with full mean shear -> N1 |
| cap | after | N2 | medium | shallow, 0 in full | Bowman, Krommes & Ottaviani 1993 | Bowman & Krommes 1997 or Krommes 2002 sec. 7 stating a two-time projection -> N1 |
| exact laws A (C is N1; greatest disorder N2) | after | N2 | low | shallow, 0 in full | Junk 1998; Hauck, Levermore & Tits 2008; Goulart & Chernyshenko 2012 | a sum-of-squares or moment paper stating that degree-three laws add nothing -> N1 |
| self-chosen series | before | N1 | medium | shallow, 1 in full | Schwartz & Edwards 1992; Martin, Siggia & Rose 1973; Flores & Fouvry 2025 | a second-order solve for Navier-Stokes on paths -> N0/N1 for the fluid version too |

**Not checked:** Gauthier, Brachet & Fournier 1981, which tests such closures on a cubic equation for possible averages (server down; worth getting); Morton & Corrsin 1970; appendices of Flores & Fouvry; Junk 1998 itself.

*(Coordinator: stored word for word, but for the four rating blocks, put in one table, and the paper list, which is in `papers.md`.)*
