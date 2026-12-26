# prior_art.md (Cyprian, stage BEFORE, card at push/large-exact/lucasta/card.md)
*Stored by the lead from Cyprian's report; the agent had no tool to write files.*
## 1. Numbers
**Wrong or misleading**
- "Nearly no error at 65": plane Couette (Thomas 2014, quoted in Farrell section 5 and Constantinou section 4). It cannot sit beside the 350 and 950 channel points.
- "One wave 150-160 long gives 0.41" ([Bretheim](https://arxiv.org/abs/1412.2299), text and Figs 1, 3): for k_x = 7 at Re_tau 180 (length about 162) the paper says only that the profile agrees with the standard log law up to z/delta ~ 0.4. Waves were chosen by friction against a correlation with kappa 0.41, B 5. "150-160" holds for Re_tau 180-340; at 110 it is about 198. Half channel, box 4 pi x 2 pi, not Farrell's setup.

**Right** ([Farrell 2016](https://arxiv.org/abs/1512.06018))
- 0.40 / 0.77 / 0.53, C = 5.1 / 14.0 / 6.6: Fig. 3, Table 1, section 5. Same box (pi h x pi h/2) and bulk Re 18511; Re_tau 939.9 / 882.4 / 970.2.
- Fit: "best fit" of U+ = (1/kappa) log y+ + C, for all three. No range, method or uncertainty stated.
- "508" is computed (the paper gives pi h/6). "2772 to about 460": six waves surviving (Table 1, Fig. 2). "Five longest at 180": Bretheim text p. 3 (lengths about 2260 to 450).
- 0.71 at 350 and 0.77 at 950: Fig. 1 of [Constantinou 2014](https://arxiv.org/abs/1401.7816). There the full-flow value at 350 is 0.44, not 0.40, and the box differs (pi x pi).
- Friction -20, +10, +15, +7%: follows from Re_tau in Table 1 of [part 1](https://arxiv.org/abs/2108.12395) (1501, 1751, 1792, 1733 against 1673). The reference is an LES. Cut lengths: 0, 4713, 1126, 218.
- Run A of [part 2](https://arxiv.org/abs/2112.01972) (TRIAZ25, section 4.3.1, Fig. 9): cut in width about 246; effect "moderate". Right.
- Couette ([Nikolaidis](https://arxiv.org/abs/1801.02093), section 2, Fig. 3): 0.0985, 0.0646, 0.0386, +0.0204 and 0.37 are right. The paper says the three state rates sum to zero; as printed they give -0.0047.
- Uniform shear and "paid back above": part 1 section 4.1 (pp. 21, 23). Right.
- Level lines crossing at y+ about 1650 and 12: arithmetic right.

## 2. Has the explanation been published?
**For**
- Farrell section 5: removing the dissipative effect of wave-wave interaction lets the kept long waves grow; the cycle readjusts, with less outer shear. Section 6: the dropped lengths carry about a third of dissipation. Section 8: less shear, larger kappa.
- Part 1 sections 4.1 and 5, part 2 section 4.1: blocked streamwise transfer piles energy at one scale, raises shear at y+ 20-30 and lowers it above.
- Nikolaidis: the excess growth on the true mean equals what is exported to other lengths (Couette, so no support under rule; "equals" is the paper's "comparable").

**Against, or limiting**
- Part 1: the error does not fall steadily as transfer is restored (-20, +10, +15, +7%). One added mode already changes much. No slopes fitted.
- Part 2, GQLZ1 (cut in width): high waves can still exchange lengths through the large ones, yet U+ is far too high (Re_tau 1816 against 1974). Indirect, my reading: an open transfer route is not sufficient.
- Published rival cause: damaged slow pressure, giving anisotropy (part 1 section 3.3, part 2 section 4.1).

**Untried, as far as found (medium-low confidence)**
- Removing or restoring only the net transfer per streamwise length (runs B and C): not found.
- Selection rule "S = min S(kx)": not found in that form. Zero exponent per length is published (Farrell section 4).
- Slopes for a moved streamwise cut: not in parts 1 or 2. Intermediate sets: Bretheim's three waves (6, 6.5, 7), standard law by eye. Bretheim 2018 (J. Turbulence, band-limited LES) not read.
- Boundary layers: nothing found (shallow).
- Kellam dissertation: not read. UNH refused (per card); the [core.ac.uk copy](https://core.ac.uk/download/250624834.pdf) returned 403 and I stopped there.
- [Chen & Garcia-Mayoral 2025](https://arxiv.org/abs/2511.05428), runs keeping chosen triads at Re_tau 180: search summary only; slope not checked.

## 3. Form 1 and the limit
- Same order in the literature: treat the smallest shell first, so each next one feels the treated ones as damping plus noise. Forster, Nelson & Stephen 1977; Yakhot & Orszag 1986; McComb iterative averaging. Search summaries only; these truncate and are not exact.
- Exact version: the Wetterich flow in a cutoff, run from small scales to large ([Canet 2022](https://arxiv.org/abs/2205.01427), section 4). Exact, but an endless hierarchy (n-point needs n+1 and n+2).
- Where it stopped: needs approximations; closed exactly only for large-wavenumber time dependence; all results so far are homogeneous isotropic (p. 3). No exact wall-bounded version found. The RG channel LES (Yakhot et al. 1989, summary only) uses an eddy viscosity.
- "Limit on every split": a telescoping sum. Nearest: [Pope 2004](https://tcg.mae.cornell.edu/pubs/Pope_NJP_04.pdf), predictions should depend minimally on filter width (summary only). Germano identity (unverified, memory). The card's one-border corollary was not found as stated.

## Read
- In full: Farrell 2016, Bretheim, Nikolaidis, parts 1 and 2. In part: Constantinou (pp. 1-10), Canet (pp. 1-3, 17-20). Search summary only: all else.

## Novelty
```
NOVELTY (explanation)
stage: before
rating: N1
confidence: medium
depth: standard
read_in_full: 5
nearest: Farrell et al. 2016, JFM 809, sections 5 and 8: losing wave-wave dissipation on kept long waves lowers shear, raises kappa
difference: names the net per-length transfer as the responsible piece and states a run that isolates it
would_change: Kellam or another run removing only that transfer would give N0; reading Farrell's passage as not about the slope would give N2

NOVELTY (form 1)
stage: before
rating: N1
confidence: low
depth: shallow
read_in_full: 0
nearest: Canet 2022, exact functional RG flow in a cutoff (with Forster et al. 1977 / Yakhot-Orszag 1986 shell elimination)
difference: sharp slices of triads with heights whole, walls, shear and rotation; nearest work not excluded
would_change: showing the sharp-slice equation is not a rearrangement of the cutoff flow, or no wall version after a deep search, would give N2
```

## papers.md, lines for the coordinator
| Constantinou2014 | Constantinou, N. C., Lozano-Durán, A., Nikolaidis, M.-A., Farrell, B. F., Ioannou, P. J. & Jiménez, J. (2014). Turbulence in the highly restricted dynamics of a closure at second order. J. Phys. Conf. Ser. 506, 012004 | arXiv:1401.7816 | prior_art (large-exact) | open |
|---|---|---|---|---|
| Hernandez2021a | Hernández, C. G., Yang, Q. & Hwang, Y. Generalised quasilinear approximations of turbulent channel flow. Part 1 (preprint 2021) | arXiv:2108.12395 | prior_art (large-exact) | open |
| Hernandez2021b | Same authors, Part 2: spanwise scale interactions (preprint 2021) | arXiv:2112.01972 | prior_art (large-exact) | open |

Existing rows to mark "read in full": Farrell2016, Bretheim2015, Nikolaidis2018.

# Second reading: runs that keep or remove chosen interactions (Cyprian; condensed by the lead)
**Outcome: undecided. No published run found isolates exchange between streamwise lengths, and none of these fits a slope.**
- [Chen & García-Mayoral 2025](https://arxiv.org/abs/2511.05428), read in full; replaces "search summary only" above. Channel, Re_tau 180, fixed pressure gradient, box 2 pi h x pi h x 2h. Kept: the terms with the largest mean energy transfer, 15, 30, 45 or 60% of all; 5% diverged. Whether kept terms conserve energy isn't stated.
  - Mean: near the full one at 30 to 60%; at 15% about 1 wall unit low at the centre (by eye). Energy moves to *short* lengths.
  - *For, weak:* the authors suggest, untested, that short waves pile up because net sinks were left out, and propose balance per wave. *Against, weak:* at 15% the balance is distorted, yet U+ goes down, opposite to the restricted model. Another set is missing, so this refutes nothing.
- [Bae, Lozano-Durán & McKeon 2021](https://arxiv.org/abs/1911.07117), main text in full: removes the forcing of the rolls (kx = 0) only. Neither for nor against.
- [Lozano-Durán et al. 2021](https://arxiv.org/abs/2005.05303), pp. 1-12: changes the linear operator, not classes of interactions. Says nothing here.

Ratings unchanged. Lines for papers.md:
| Chen2025 | Chen, J. & García-Mayoral, R. (2025). Interscale energy transfer in turbulent channels | arXiv:2511.05428 | prior_art (large-exact) | open |
|---|---|---|---|---|
| Bae2021 | Bae, H. J., Lozano-Durán, A. & McKeon, B. J. (2021). J. Fluid Mech. 914, A3 | arXiv:1911.07117 | prior_art (large-exact) | open |
| LozanoDuran2021 | Lozano-Durán, A., Constantinou, N. C., Nikolaidis, M.-A. & Karp, M. (2021). J. Fluid Mech. 914, A8 | arXiv:2005.05303 | prior_art (large-exact), read in part | open |
