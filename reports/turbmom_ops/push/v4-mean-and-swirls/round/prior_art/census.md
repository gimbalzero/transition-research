**PRIOR ART, BEFORE: "A. Census" (version 4 idea round, seed 5.3).** Hallbera. I read the working tree and did not check the commit hash. No closed, sealed, scores or exam file was opened.

Marks: **[F]** read in full, **[P]** in part, **[A]** abstract or search summary only, **[M]** memory, unverified.

## Already known?
I did not find the statement as written: equal weight on every steady or travelling root, limit in the number of modes, mean and k read off the list. Its parts are published.

- **Name of the field:** exact coherent structures or invariant solutions; periodic orbit theory (POT).
- **Weights:**
  - POT weights *periodic orbits* by instability, about 1/(product of unstable multipliers), in an alternating sum over pseudo-cycles.
  - **Steady and travelling states do not enter that sum.** Chandler & Kerswell ask themselves why (CK 2013 §5) [P].
  - Heuristics: 1/Σ(unstable growth rates) (Zoldi & Greenside 1998); period/Σ (Kazantsev 1998); **equal weights** (CK's control). The first two I know only through CK.
  - Weights taken from data: Markov chain learned from simulation (Page et al. 2024) [P].
- **Equal weights, tested** (CK, 2D Kolmogorov flow; solutions found from simulation data, set not complete; mostly periodic orbits, a few steady or travelling):
  - Mean-profile amplitude, equal weights against simulation: Re 40, 0.219 against 0.232 (POT 0.200); Re 60, 0.200 against about 0.229; Re 80, 0.194 against about 0.20.
  - Equal weights did as well as or better than the others. The authors put this down to the solutions resembling each other. At Re 60 to 100 they found too few.
- **Steady states only:** Golden 2026 [F] catalogues 8952 steady or travelling states of that flow at Re 40 (847 equilibria, 8105 travelling).
  - Their dissipation histogram peaks near 0.4; turbulence peaks near 0.1 (my reading of Fig. 2).
  - About 90% of turbulent snapshots are nearest one low-dissipation family.
  - No average is formed. The set comes from random-guess Newton searches, is not complete, and Golden stopped because new roots became hard to find.
- **Is equal weighting derived or refuted?** For periodic orbits it is right only where the natural measure is uniform (Bernoulli, tent map). On Lorenz, equal weights give <z> = 23.420, instability weights 23.554, chaos 23.555 (Zaks & Goldobin 2009) [F]. I found no derivation for steady states, and no published equal-weight test over Lorenz or Kuramoto-Sivashinsky *equilibria*.
  - My arithmetic, textbook equilibria [M]: the three Lorenz equilibria have z = 0, 27, 27, so their plain average is 18, against 23.55.

## Count, convergence, high Reynolds number
- **Finiteness:** for stationary Navier-Stokes in a bounded domain the solution set is generically finite and odd (Foias-Temam, Saut-Temam, 1977) [A]. Channels and periodic boxes have symmetries, so "generic" does not cover them as stated (my inference).
- **Modes N:** in 2D torus truncations the fixed-point behaviour stops changing qualitatively from N = 44 (Franceschini, Tebaldi & Zironi 1984) [A]. I found nothing on whether an average over all roots converges, for any 3D shear flow.
- **Box size:** wider domains add localized states in snaking branches (Schneider et al. 2010, as reported in the review) [P for the original claim]. Large random nonlinear systems have exponentially many equilibria (Fyodorov & Khoruzhenko 2016) [A].
- **Lower branch, plane Couette** (Wang, Gibson & Waleffe 2007) [F]: streaks O(1), rolls O(1/R); drag only 30 to 40% above laminar as R grows. These stay in the list at every R.
- **Upper branch:** at low Re it can give near-wall statistics well. In minimal channel flow one family's upper branch approaches the Newtonian bulk and profile, its lower branch the maximum-drag-reduction line (Park & Graham 2015) [A].
- **Single periodic orbit:** plane Couette, Re_tau 34, matches the mean profile to y+ about 20 (Kawahara & Kida 2001, via the review).
- **Log law:** the 2012 review [F] says no known simple invariant solution reproduces it at high Re.
- **Pipe:** some highly symmetric travelling waves have much higher wall shear (Pringle, Duguet & Kerswell 2009) [A]. A search summary says travelling-wave visits are too rare to expand over alone [A, source not pinned down].

## Our record
- **Konrad's card** (`ideas/round_4/konrad/card.md`, 2026-12-25) covers weighted sums over exact and repeating solutions. The cycle-expansion form was parked, not run.
- **Judged** (`judge/round_4_proofs_derivation.md`):
  - Every steady identity holds for laminar flow and for every mixture (correct).
  - Konrad's "no finite set can give the mean flow" bound is **not** established; do not cite it.
  - His vortex-wave stress result (D) was not checked by that judge.
- Scouts of 12-13 and 12-16 set exact-state or orbit averaging aside (no solver; cost). Lab book has the identities point.
- I found no run or derivation of an equal-weight census of steady roots.

## Untried, as far as I can tell (medium-low)
- All real roots of a wall-flow truncation, averaged equally.
- The limit in N and box length of that average.
- Its profile and friction for channel, pipe or plane Couette.
- An equal-weight test over complete equilibrium sets of a small model. This is cheap where all roots can be certified; my search was not exhaustive.

Not searched properly: supersymmetric and Kac-Rice sums over stationary points (signed counts), Kuramoto-Sivashinsky equilibrium counts, and the standard textbooks.

## NOVELTY
```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 4
nearest: Chandler & Kerswell 2013, equal-weight control average over recurrent flows found in 2D Kolmogorov flow
difference: complete list of steady/travelling roots only, limit in modes, wall flows, k from the same list
would_change: a published equal-weight average over all steady roots of a Navier-Stokes truncation or like system (to N0/N1)
```

## Sources
- [F] Kawahara, Uhlmann & van Veen 2012, ARFM 44 ([arXiv](https://arxiv.org/abs/1108.0975))
- [F] Golden 2026, preprint ([arXiv](https://arxiv.org/pdf/2609.27062))
- [F] Zaks & Goldobin 2009, comment ([arXiv](https://arxiv.org/pdf/0912.0596))
- [F] Wang, Gibson & Waleffe 2007, PRL; preprint version read ([copy](https://cns.gatech.edu/~gibson/publications/WangPRL07.pdf))
- [P] Chandler & Kerswell 2013, JFM 722 ([copy](https://www.damtp.cam.ac.uk/user/rrk26/Papers/CK13.pdf))
- [P] Page, Norgaard, Brenner & Kerswell 2024, PNAS ([arXiv](https://arxiv.org/pdf/2212.11886))
- [A] Park & Graham 2015, JFM 782 ([arXiv](https://arxiv.org/pdf/1509.04748))
- [A] Fyodorov & Khoruzhenko 2016, PNAS ([arXiv](https://arxiv.org/abs/1509.05737))
- [A] Franceschini et al. 1984, J. Stat. Phys. ([link](https://link.springer.com/article/10.1007/BF01014392))
- [A] Pringle, Duguet & Kerswell 2009, Phil. Trans. A 367 ([arXiv](https://ar5iv.arxiv.org/html/0804.4854))

## Lines for papers.md
```
| Kawahara2012 | Kawahara, Uhlmann & van Veen (2012), ARFM 44, 203 | arXiv:1108.0975 | prior_art (v4 census); read in full | open |
| Golden2026 | Golden (2026), A catalog of exact steady states in Kolmogorov flow | arXiv:2609.27062 | same; read in full | open |
| ZaksGoldobin2009 | Zaks & Goldobin (2009), comment on time-averaged properties of UPOs | arXiv:0912.0596 | same; read in full | open |
| WangGibsonWaleffe2007 | Wang, Gibson & Waleffe (2007), Lower branch coherent states, PRL | arXiv:physics/0703072 | same; read in full | open |
| ChandlerKerswell2013 | Chandler & Kerswell (2013), JFM 722, 554 | 10.1017/jfm.2013.122 | same; read in part | open |
| Page2024 | Page, Norgaard, Brenner & Kerswell (2024), PNAS 121 | arXiv:2212.11886 | same; read in part | open |
```

## What a grower must know first
1. POT gives weight to periodic orbits, not to steady or travelling states (CK 2013 §5).
2. Instability weights, not equal ones, recover Lorenz chaos averages from orbits (Zaks & Goldobin 2009).
3. CK 2013: equal weights on a data-found set came near the Kolmogorov mean at Re 40 to 80.
4. Golden 2026: 8952 found steady states at Re 40 mostly dissipate far more than the turbulence does.
5. Lower-branch Couette states stay near laminar drag at all R (Wang et al. 2007).
6. No known simple invariant solution gives the log law (Kawahara et al. 2012).
7. I found no result that the all-root average converges in modes or box size.
8. Our judge: identities cannot choose among laminar, waves and mixtures; Konrad's finite-set bound is unproven.
