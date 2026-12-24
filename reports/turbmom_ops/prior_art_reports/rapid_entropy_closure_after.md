# Prior art, stage AFTER: maximum-entropy closure of the rapid pressure term (v2_rapid_law.md at b6967a18)

**Verdict: N2.** I found no maximum-entropy or Bingham closure for the rapid pressure-strain term, the spectrum tensor, structure tensors or eddy axes. The problem, the count and the baseline are all published.

**Caveat on the item:** with no shell, I read `v2_rapid_law.md` at b6967a18 from the public repository URL, through a fetch tool that summarises. Check anything wording-sensitive. I did not read `requirements.md`.

**1. Closest work**
- **Kassinos and Reynolds (TF-61 1994; Proc. R. Soc. 1995; JFM 2001).** Same state variables (R, D, Q*) and same fourth-rank tensor M. Their general linear model is your "five = 0". Constants are fitted, with no entropy argument.
- **Kommalapati, Miller, Koumoutsakos and Moser (arXiv 2612.27604, 16 Dec 2026, one week old).** M splits exactly into parts fixed by R, D, Q* plus one fully symmetric, traceless fourth-rank remainder. A zero remainder recovers Kassinos-Reynolds. They **learn** the remainder from rapid-distortion data with neural networks. You pick it by entropy, with no data.
- **Miller et al. (arXiv 2511.09769).** The same problem with equivariant networks.

**2. The count**
- **General flow:** "only the nine l = 4 components" remain to be predicted (Miller, p. 20). Published as stated.
- **Plane flow:** five follows from the nine by mirror symmetry (my arithmetic). I did not see "five" printed.
- "Stress alone is not enough" is Kassinos and Reynolds' own result.

**3. Tests and known failures**
- **Errors in the rapid term (Kommalapati, 32 held-out cases):** median about 4% learned, 26-35% linear, 83-108% LRR and SSG. LRR and SSG get only the stress there, the same unevenness as yours.
- **Linear model:** follows rapid distortion only to St of about 1 in irrotational strain.
- **Eddy-axis models:** weak when rotation dominates, and in strongly stabilised rotating shear.
- **Slow strain (Kassinos and Reynolds 1995 brief):** their extended model fails in plane strain and axisymmetric expansion. In the DNS, stress and dimensionality anisotropy separate far from their rapid-distortion equality. So a closure tested only in linear theory from isotropy may not carry over.
- **Realizability:** Mishra and Girimaji (2014) reportedly find the 1994 model violates it in shear (search snippet, unverified).
- **Bingham for directions alone:** from isotropy, linear kinematics gives an angular central Gaussian, not a Bingham distribution (the Jeffery-equation result; applying it to wave directions is my inference, unverified). Your energy-weighted closure is a different object, but expect the question.

**4. Equations for D in steady shear**
- **No constant-free or strictly one-constant D equation found.**
- **Nearest (1995 brief):** the eddy-axis tensor a, with D = q²(I − a)/2, relaxes to isotropy with one coefficient, α(1−φ)(1−a²). Consistency with k-ε gives α = 2/(5 Cμ). They adopt α = 1.8 and also use C_e = −0.35, C_φ = 1.3, C_γ = 2.8 and rapid constants 5.9, 2.0, 7.0, 2.5, calibrated in homogeneous shear.
- **Q-model (Poroseva et al. 2000):** D comes from the Q equation, with slow constants 8.5, 0.2, 0.1, 0.5.

**Untried, as far as I can tell (medium-low confidence):** the entropy choice of the remainder, scored against rapid distortion. TF-61 is the main gap. The 1995 brief says it holds a "fully realizable" closure for the fourth moment of eddy axes, and it exceeded the fetch size limit.

**What I read**
- **In full:** Kommalapati 2026; Kassinos and Reynolds, CTR Brief 1995 ([NTRS](https://ntrs.nasa.gov/citations/19960022305)); [Poroseva et al. 2000](https://web.stanford.edu/group/ctr/ResBriefs00/poroseva.pdf).
- **In part:** [Miller](https://arxiv.org/abs/2511.09769) (pp. 1-22); [Kassinos 2026](https://arxiv.org/abs/2605.17644) (pp. 1-8, no entropy idea seen).
- **Search snippets or abstracts only:** Chaubal and Leal 1998 (Bingham closure, J. Fluid Mech.); Mishra and Girimaji 2014 and 2017; Mons, Cambon and Sagaut 2016.
- **Not read:** [TF-61](https://web.stanford.edu/group/tfsa/TF_reports/TF-061_Kassinos.pdf), the 1995 Proc. R. Soc. paper, the 2001 JFM paper, Haire 2003, Langer 2003. [Briard 2018](https://hal.science/hal-02112204) was refused by the site's bot check; I did not work around it.

**Papers to register**
```
| Kommalapati2026 | Kommalapati, S., Miller, A., Koumoutsakos, P. & Moser, R. (2026). Nonlinear structure tensor closure modeling for RANS in rapidly distorted turbulence | https://arxiv.org/abs/2612.27604 | prior_art (V2 rapid law): read in full | open |
| Miller2026 | Miller, A., Kommalapati, S., Moser, R. & Koumoutsakos, P. Structure tensor RANS turbulence models with equivariant neural networks | https://arxiv.org/abs/2511.09769 | prior_art (V2 rapid law): pp. 1-22 | open |
| Poroseva2000 | Poroseva, S. V., Kassinos, S. C., Langer, C. A. & Reynolds, W. C. (2000). CTR Annu. Res. Briefs, 279-290 | https://web.stanford.edu/group/ctr/ResBriefs00/poroseva.pdf | prior_art (V2 rapid law): read in full | open |
| KassinosReynoldsTF61 | Kassinos, S. C. & Reynolds, W. C. (1994). A structure-based model for the rapid distortion of homogeneous turbulence. Stanford TF-61 | https://web.stanford.edu/group/tfsa/TF_reports/TF-061_Kassinos.pdf | prior_art (V2 rapid law): not read | wanted |
```
Kassinos1995 is already listed as "abstract only"; it is now read in full.

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Kassinos & Reynolds structure-tensor linear model (1994/1995), and Kommalapati et al. 2026, which learns the same undetermined remainder of M from rapid-distortion data
difference: the remainder is chosen by maximum entropy of the eddy distribution given R, D, Q*, with no fitted constant (Bingham-type closure, published for liquid crystals, not found for rapid pressure)
would_change: TF-61 or a spectral/particle closure using a maximum-entropy or Bingham distribution would lower it to N1
```

**Other parts:**

| Part | Rating |
|---|---|
| R, D, Q* and M as the unknown; stress alone insufficient | N0 |
| "five = 0" baseline | N0 |
| Nine open numbers in general | N0 |
| Five in plane flow | N1 |
| One-constant return to isotropy for D | N1 (the 1995 eddy-axis return term in another variable) |

There is no earlier entry for this item in `novelty.md`, so there is no before-rating to compare.

Nothing was committed or edited, and nobody was contacted.

## Added by the coordinator, 2026-12-23: the main unread source, TF-61

The file downloaded here (427 pages). Its text layer, which is a scan with reading errors, has no "entropy", "Bingham", "most probable" or "least biased". Sections 5.6 and 5.7 were read in part, the rest only searched.
It closes the fourth moment of the eddy axis with the most general form in the tensor a (six coefficients, three set by the trace condition, the others by realizability and limits), not by entropy (section 5.7.4), and it warns that this form isn't right for all three particle vectors at once (appendix H.7).
So the source named as most likely to lower the rating doesn't. **The rating stays N2, confidence medium.** Still not read: Proc. R. Soc. 1995, JFM 2001, Haire 2003, Langer 2003.
