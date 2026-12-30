**Oddrun: prior art BEFORE, seed 3 "There is no split" (working tree of claude/v4-mean-and-swirls; I did not verify the commit hash).**

Marks: [E] read in part, through extracts from a fetch tool; [A] abstract or search summary; [R] project report; [M] memory, unverified; "inf." is my inference. **Read in full: no outside source.**

**Already known?** The parts are. I found nobody saying turbulence *is* the edge and that this fixes the mean.

**1. Moments plus positivity**
- "Identities plus no negative variance" is the moment side of the sum-of-squares or auxiliary-function method (Chernyshenko et al. 2014 [A]).
- Deterministic ODEs, compact region: the best auxiliary-function bound equals the largest time average over all trajectories. It is taken regardless of stability (Tobasco, Goluskin & Doering 2018 [E]). Inf.: the maximising measure sits where the certificate has no slack. That is a published form of your "edge", and it belongs to extreme states.
- Lorenz (Goluskin 2018 [E]): equilibria or one periodic orbit saturate the upper bounds; all lower bounds are zero, set by the unstable origin. "Chaotic averages are not extremal." He knows no way to exclude unstable orbits embedded in the attractor.
- Nine-mode shear flow (Lakshmi et al. 2020 [E]): degrees up to 10. Dissipation lower bound is laminar at low Re and one unstable periodic orbit for about 82 < Re < 125 (0.05% sharp at Re 89). The turbulent average lies strictly inside. Cost limits the method to order 10 states.
- Noise (Fantuzzi et al. 2016 [E]): tight upper and lower bounds on a small oscillator. Vanishing noise keeps the attractor and destroys unstable structures. But polynomial certificates give good lower bounds only for strong noise; at weak noise the unstable origin still spoils them. Practical only for moderate dimension.
- Uniqueness with noise and the zero-noise limit: standard for finite systems with full noise; harder for Navier-Stokes (Hairer & Mattingly 2006; L.-S. Young 2002) [M].
- Bootstrap for stochastic processes: arXiv 2505.13609 [A]. I found none for turbulence.

**2. A rule that picks the turbulent point without noise.** None found that needs no data.
- Korda, Henrion & Mezić 2021 [E]: a chosen objective selects the invariant measure (fit to *simulated* moments for the physical one; bounded density; small trace for orbits). Convergence needs a unique optimiser.
- Zare, Jovanović & Georgiou 2017 [A, R]: maximum entropy plus low rank over positive covariances. The mean and some correlations are given.
- Malkus 1956 (marginal stability, maximum dissipation): failed (Reynolds & Tiederman 1967 [R]). Markeviciute & Kerswell 2023 [A] revive it with second-order statistics; improvement for some test cases only.
- Highest entropy: Edwards & McComb 1969 used it for a decay rate, not a mean [R].
- Upper bounds (Busse; background method): extremal rule. Couette ceiling 0.008553 against 5e-4 measured, and no log fall [R].

**3. Shear flows**
- Second order: a quadratic certificate is the background method (Chernyshenko 2017 [E]). Inf.: second moments plus positivity therefore give the classical bounds and no more.
- Fourth order: higher certificates are computer-built; I found none bounding the mean of a full channel, pipe or Couette flow. Fourth degree has been used on truncated models and for stability (Goulart & Chernyshenko 2012; Fuentes et al. 2022 [R, A]).

**4. Mean as the outsized eigenvalue.** Nothing found under that name in shear flow. Neighbours: uncentred POD keeps the mean as a mode [A]; the Penrose-Onsager criterion is used on classical fluctuating wave fields (Blakie et al. 2008 [M]). The examiners' point that the top eigenvector does not shift with the frame stands in their pages; I found no source on it.

**5. Our own record [R]**
- `push/what-is-possible/`, lab book 29 Dec, judged: **this programme was run.** Nine waves with the mean in, noise, degrees 2, 4, 6. Verdict EMPTY; that form is dead, the claim parked. Re 400, theta 1e-4, degree 6: s between -0.0002 and 0.875, run 0.790. A stirred trio did close in from both sides.
- `judge/round_4_proofs_derivation.md` C, judged: no list of steady identities, of any order, with realisability, excludes laminar flow or mixtures. An added inequality or optimum would be a premise.
- `push/other-foundations/`: on a finite net, pair laws ask only the mean balance and total energy (A); foundation F1 is your bracket.
- Theory book blackboard: "adding more steady identities" and "mean at the edge of stability" are closed lines.

**Known failures.** Bounds give ceilings and floors, not the state; the extremes are laminar or unstable orbits; cost grows very fast (judge's count: 7e10 unknowns at degree 4 for a resolved wall flow).

**Untried (medium-low).** A selection rule inside the admissible set that needs no data and is not an extreme of a chosen quantity; a noisy, vanishing-noise bracket on shear flow with non-polynomial certificates; degree 4 or more on a resolved wall flow; any "mean as top eigenvalue" construction.

**Rating remarks.** Central claim: N2. It collides with published results (the extremes of the admissible set are attained by extreme states, while chaotic averages are generally inside: Tobasco; Goluskin; Lakshmi). That would point to N4, which my depth does not allow. Other parts: matrix with identities and positivity, N0/N1; second-order version on shear flow, N1; mean inside the matrix as top eigenvalue, N2.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Tobasco, Goluskin & Doering 2018 and Lakshmi et al. 2020 (moment/positivity edge = extremal states, incl. a nine-mode shear flow)
difference: claims the edge is the turbulent state and fixes mean and strength, with the mean read as top eigenvalue; nearest work not excluded
would_change: a paper stating that a turbulent or chaotic measure is characterised by moment-matrix degeneracy would lower to N1; three primary full reads confirming the opposite would permit N4
```

**What a grower must know first**
1. Laminar flow and mixtures obey all steady identities with positivity (judge, round 4 C).
2. Sharp optima of this programme are attained by extreme trajectories, stable or not (Tobasco 2018).
3. Nine-mode shear flow: the floor is laminar or an unstable orbit; turbulence is inside (Lakshmi 2020).
4. Noise removes unstable states in principle; polynomial certificates still lose lower tightness at weak noise (Fantuzzi 2016).
5. Our nine-wave noisy bracket to degree 6 was empty (push/what-is-possible).
6. Second order equals the background method, far from data (Chernyshenko 2017; stored bounds report).
7. Any objective picking a point is an added premise; published ones fit data or failed (Korda; Zare; Malkus).
8. Zero variance beyond the momentum equation is what extremal certificates produce (inf.).

**Sources**
- Tobasco, Goluskin, Doering, Phys. Lett. A 2018: https://arxiv.org/abs/1705.07096
- Goluskin, J. Nonlinear Sci. 2018: https://arxiv.org/abs/1610.05335
- Lakshmi, Fantuzzi, Fernández-Caballero, Hwang, Chernyshenko (the last author list from the search result), SIAM J. Appl. Dyn. Syst. 2020: https://arxiv.org/abs/1906.04001
- Fantuzzi, Goluskin, Huang, Chernyshenko, SIAM J. Appl. Dyn. Syst. 2016: https://arxiv.org/abs/1512.05599
- Korda, Henrion, Mezić, J. Nonlinear Sci. 2021: https://arxiv.org/abs/1807.08956
- Chernyshenko 2017: https://arxiv.org/abs/1704.02475
- Chernyshenko, Goulart, Huang, Papachristodoulou, Phil. Trans. A 2014: https://users.ox.ac.uk/~engs1373/CGHP_2014.html
- Zare et al., JFM 2017: https://arxiv.org/abs/1602.05105
- Markeviciute & Kerswell, JFM 955, 2023: https://arxiv.org/abs/2201.01540
- "Bootstrapping nonequilibrium stochastic processes", 2025 (authors not checked): https://arxiv.org/abs/2505.13609

**Papers to register** (update the existing TobascoGoluskinDoering2018 and Chernyshenko2017 rows)
- | TobascoGoluskinDoering2018 | (existing) | https://arxiv.org/abs/1705.07096 | prior_art seed 3: read in part | open |
- | Goluskin2018 | Bounding averages ... Lorenz system, J. Nonlinear Sci. | arXiv:1610.05335 | prior_art seed 3: read in part | open |
- | Lakshmi2020 | Finding extremal periodic orbits ... nine-mode shear flow, SIADS 19 | arXiv:1906.04001 | prior_art seed 3: read in part | open |
- | Fantuzzi2016SIADS | Bounds for deterministic and stochastic dynamical systems using SOS | arXiv:1512.05599 | prior_art seed 3: read in part (key differs from the existing Fantuzzi2016) | open |
- | Korda2021 | Convex computation of extremal invariant measures, J. Nonlinear Sci. 31 | arXiv:1807.08956 | prior_art seed 3: read in part | open |
- | Markeviciute2023 | Statistical stability, extended Orr-Sommerfeld, JFM 955 | arXiv:2201.01540 | prior_art seed 3: search summary | open |

I opened no sealed, score, final-check or CLOSED files and wrote nothing. I searched `papers.md` and `prior_art_reports/` only for related entries and did not read `requirements.md` or `prior_art.md`.
