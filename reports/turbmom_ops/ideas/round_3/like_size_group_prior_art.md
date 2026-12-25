# Prior art: the like-sized group and the counting demand (Leander, 2026-12-25; answer stored word for word, title added)

**Leander, stage BEFORE** (checkout wt_launch). "Read" below means pages I read myself. "Snippet" means a search result only. [M] means memory, unverified.

## 1. Like-sized group
**Already known?** The logic is, as Kraichnan's **constrained decimation** (1985): keep a sample of modes with exact interactions, replace the rest by stochastic forcing bound by statistical constraints. I did not find your choice of sample (one size band, larger swirls as mean flow, scale similarity as the constraint).

| Work | Kept; closure; fitted | Result; widening; why limited |
|---|---|---|
| Decimation ([Zhou](https://www.osti.gov/servlets/purl/1832324), pp. 91-92) | sample; constrained forcing | Recovers DIA and RG as cases; higher constraints *expected* to converge. "Difficult and subtle". Model-system test good only at modest decimation ([Williams](https://core.ac.uk/download/235406643.pdf), snippet) |
| Reduced wave-vector set ([Grossmann & Lohse](https://arxiv.org/abs/chao-dyn/9312001), full) | 80 vectors per octave, self-similar copies; others zero; no model constant | Kolmogorov scaling, but structure-function constant b about 70 against 8.4: sparseness blocks transfer. No shear |
| Self-similar subgrid ([Biferale et al. 2019](https://arxiv.org/abs/1901.08310), full) | resolved modes; -5/3 imposed in top band; small viscosity optimised | Intermittency exponents; no Kolmogorov constant or shear |
| Isolated scale ([Hwang & Cossu 2010](https://arxiv.org/abs/1004.4177), full; [Hwang 2015](https://doi.org/10.1017/jfm.2015.24) [M for DOI]) | large motions; smaller as Smagorinsky viscosity, C_s raised from 0.05 | Channel motions self-sustain; box at least 3h by 1.5h; all quenched at C_s=0.4. A diagnostic, not a closure |
| Generalised quasilinear ([Hernández et al.](https://arxiv.org/abs/2108.12395), pp. 1-6, 24-28) | low modes nonlinear, high linearised; LES constant 0.03 | A few more low modes greatly improve channel statistics; tends to the LES as widened |
| Off-wall/isolated log layer ([Mizuno & Jiménez 2013](https://doi.org/10.1017/jfm.2012.571) [M for DOI], snippet; [Kwon & Jiménez](https://arxiv.org/abs/2102.04316), machine summary) | rescaled plane, or imposed stress with C_s=0.1 | Length rescaling needed; mixing length not linear in the isolated case |
| Closures ([Eyink & Frisch](https://arxiv.org/abs/1011.2383), pp. 1-12) | no modes kept | ALHDIA C=1.77 (best 1.58), no constant; EDQNM needs one; DIA gives k^-3/2 |
| RG (snippets) | shells eliminated | Yakhot-Orszag 1.617, McComb 1.60; foundations disputed (Eyink 1994) |

Dynamical mean-field or cluster embedding: two searches found nothing beyond DIA read as a mean field.

**Untried:** a similarity-closed band with no constant, giving shear stress. Low-medium confidence.

## 2. Counting demand
**Uniform velocity:** published as **random Galilean invariance** (Kraichnan 1964/65), which DIA fails: N0.
**With gradients:** the "resolved or modelled" demand is the **[Germano identity](https://doi.org/10.1017/S0022112092001733)** (1992), imposed on subgrid models by [Germano et al. 1991](https://doi.org/10.1063/1.857955) (both [M]/abstract; the open copy refused access). With the outer average taken over the slice's histories, E_a[R_a]=R-Q is that identity, and (*) is its time derivative rearranged (my reading). Not found: its use as a pass/fail test on one-time statistical closures. Unread neighbour: Krommes & Kim 2000, Phys. Rev. E 62, 8508, disparate scales with random shear [M].

NOVELTY (item 1)
stage: before
rating: N2
confidence: low
depth: standard
read_in_full: 3
nearest: Kraichnan, constrained decimation, 1985
difference: kept set is one size band, larger as mean flow, closed by similarity across size, applied to shear
would_change: Kraichnan 1985/1988 or Kraichnan & Chen 1989 (unread) decimating by scale similarity would make it N1

NOVELTY (item 2)
stage: before
rating: N1
confidence: low
depth: shallow
read_in_full: 0
nearest: Germano identity, 1992 (uniform case: Kraichnan's random Galilean invariance, 1964/65)
difference: statistical form over slice histories, used as a test rather than to set a coefficient
would_change: showing that (*) does not follow from the identity (a judge's matter) would make it N2

## Papers to register
| Key | Citation | ID/URL | Use | Access |
|---|---|---|---|---|
| Kraichnan1985dec | Kraichnan, Decimated amplitude equations in turbulence dynamics, in Theoretical Approaches to Turbulence, Springer | 10.1007/978-1-4612-1092-4_5 | not read | wanted |
| KraichnanChen1989 | Is there a statistical mechanics of turbulence? Physica D 37, 160 | 10.1016/0167-2789(89)90126-7 | not read | wanted |
| GrossmannLohse1993 | Universality in fully developed turbulence | arXiv:chao-dyn/9312001 | read in full | open |
| Biferale2019 | Biferale, Bonaccorso, Buzzicotti, Iyer, PRL 123, 014503 | arXiv:1901.08310 | read in full | open |
| HwangCossu2010 | Self-sustained process at large scales, PRL 105, 044505 | arXiv:1004.4177 | read in full | open |
| Hernandez2022 | Hernández, Yang, Hwang, generalised quasilinear channel, part 1, JFM 936 | arXiv:2108.12395 | part read | open |
| EyinkFrisch2010 | Robert H. Kraichnan (review) | arXiv:1011.2383 | pp. 1-12 | open |
| Zhou2021 | Turbulence theories and statistical closure approaches, Phys. Rep. | https://www.osti.gov/servlets/purl/1832324 | pp. 91-92 | open |
| KwonJimenez2021 | An isolated logarithmic layer, JFM | arXiv:2102.04316 | summary only | open |
| Germano1992 | Turbulence: the filtering approach, JFM 238, 325 | 10.1017/S0022112092001733 | not read | wanted |
