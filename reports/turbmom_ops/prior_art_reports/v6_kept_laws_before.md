# Prior art: laws of random flows that the fluid's motion keeps, stage BEFORE (search by Asgerd, 30 December 2026; the report, word for word, less its lines for `papers.md`, which are filed there)
**Asgerd, prior art, version 6, stage BEFORE, at 31cbdbd.** No file in the repository changed, no check run.

## Answer
I found **no law of 3-D random flows that is proved to be carried by the motion, can be written down and sampled, has non-zero third averages and hands energy on.** One is *claimed* (Migdal, decaying turbulence only). Burgers on a line is the one solid example.

**Two disagreements with how the question is put.**
1. Read literally, it has trivial yes-answers. Any law spread over steady exact solutions is carried exactly, with third averages that need not vanish, and it hands nothing on. Every law's future also exists in a weak sense (row 4). The content is in "a class described without solving the motion, and handing energy on".
2. A kept class closes the chances only if, inside it, the n-place chances also fix the law. Keeping is not enough. Markov on a line has both.

## Table
"Own inference" means no source says it. "Walls" means shear or walls.

| # | Law | Status | Kept; third averages; hands on; fitted | Walls | Check and sampling |
|---|---|---|---|---|---|
|1| Burgers, 1-D: starts Markov in x, downward jumps only. Menon & Srinivasan 2010 (read in Ravn's check, not reread) | **Proved** that the class stays (Thm 2). Closed generator equation **derived formally**, proved later for narrower classes | Exact in the ν→0 entropy solution. Skewed, loses energy at jumps (own inference). No fitted number | None; 1-D, no pressure | Samplable. (a) possible. Already known to pass |
|2| **Migdal's Euler ensemble**: random walks on regular star polygons give the loop (circulation) functional of decaying turbulence. arXiv 2304.13719 (2023); review 2511.02165 v4 (2026, pp.1-19 read) | **Claimed.** Solves a *discretised* momentum loop equation (checked, row 3). Continuum limit open. Stability open. Disputed in part (below) | Claimed ν→0, late-time, homogeneous. Claimed parameter-free; the DNS overlay uses two scales. Third velocity averages: **not computed** | No. "it was built as a theory of homogeneous turbulence in infinite space" (p.4) | Loops can be drawn; **velocity fields cannot**. (a), (b) need a velocity law, which is missing |
|3| Rigour on row 2: Bruè & De Lellis, 2509.18992 v2 (pp.1-10, 20-23, 39-45 read) | **Proved:** discretised ensemble solves Migdal's discrete systems (Thms 10.7, 10.8). **Not proved:** that his advection discretisation approximates Navier-Stokes. **Proved obstruction** (Thm 5.1) | n/a | n/a | See below |
|4| Statistical solutions of any initial law: Hopf 1952; Vishik & Fursikov 1978 (homogeneous; secondary); Bruè & De Lellis Thm 2.4 | **Proved** existence, weak, possibly not unique | Exact. No class is singled out, so nothing closes | Thm 2.4: R^3 or torus only | Nothing new to test |
|5| **Self-similar homogeneous statistical solutions**: Foias & Temam 1983; Foias, Manley & Temam 1987 (**not read**, secondary) | Kolmogorov spectrum said to follow from such a family. **Existence unresolved** (2402.14240) | Asymptotic idea. No member known | Homogeneous only | Cannot be sampled: no member |
|6| Stationary laws by convex integration: Hofmanová, Zhu & Zhu, 2208.08290 (abstract) | **Proved** existence; Euler ones as ν→0 limits; many. Non-Gaussian cases per search snippet, third averages unchecked | Exact, stationary, partly with noise | Not found | No practical sampling |
|7| 2-D point vortices scattered uniformly, random strengths: Marchioro & Pulvirenti (as Prop. 2 of Grotto, 1901.06744, pp.1-7 read) | **Proved** the product measure of positions is kept. Grotto's strengths are ±1 symmetric | Exact Euler (weak). Skewed strengths give third averages (own inference). Stationary, hands nothing on (own inference). One-point velocity variance **infinite** (own inference) | Bounded 2-D domains in related work; no shear | Samplable. Fails finite energy at a point |
|8| Disjoint, randomly placed compact steady 3-D Euler swirls (the swirls: Gavrilov 2019; Constantin, La & Vicol 1903.11699, abstract). **The random law is my construction, in no source read** | Kept exactly, trivially | Third averages possible; hands nothing on | No | Samplable in principle; rate is zero by construction |
|9| Hopf-equation "exact solutions" for forced stationary flow: Shen & Wray 1990/91 (search summary only) | **Claimed, unverified.** No specific criticism found | Unknown | Said to allow arbitrary boundaries | Unknown |
|10| Lundgren spiral-vortex ensemble (1982; 2611.14095); multifractal fields (Robert & Vargas 2008; Chevillard et al.) | **Models.** No claim found that the motion keeps them | Some are skewed by construction | Not addressed | Samplable in part; (a) would test a claim nobody makes |

Gaussian rest laws are left out (third averages zero). Random single waves in a gradient: no source found giving a closing law that hands on; Tyra's own note says it hands nothing.

## The Euler ensemble (row 2)
- **Obstruction.** The momentum "cannot be a nonnegative measure on any reasonable space of generalized functions, unless μ_t is 'trivial'" (Bruè & De Lellis p.4). Thm 5.1 assumes smooth (C²) fields, finite moments and constant imaginary part of P, which is Migdal's form. **Own inference:** the ensemble is an ordinary probability over momenta, so under those conditions it is not the circulation law of any field with vorticity. I did not check that its N→∞ limit meets the moment conditions, and turbulence at ν→0 need not be C². Check this before using it as a law of flows.
- Their words on the advection term: "while we are unable to control these error terms, we are not able to show that they are large either" (p.5).
- Migdal's own: the continuum limit "remains an open mathematical problem" (2511.02165 p.3); "The higher moments of velocity are also calculable in Euler ensemble, though it will take some effort" (p.19). The 2024 paper 2411.01389 says "there is no cascade in decaying turbulence" (via fetch summary).
- **Outside test.** Rodhiya & Sreenivasan, 2602.12501 v2 (2026, DNS to 4096^3; read through a summarising fetch, end missing): the Saffman-type start agrees; for the Loitsianskii-type start energy decays as about t^(-10/7), not t^(-5/4), and the theory "does not apply to the LKB regime". The second-order structure index agrees for both. Migdal answers that large-scale box effects cause the gap and that enstrophy decay fits (2511.02165, Remark 2 and §4).
- I found no published rebuttal of the mathematics by an outside group.

## Burgers: why it works
As in Ravn's report: order along the line, no pressure (the solution is a minimum over starting points), and ν→0 picks downward jumps. No source shows any of these is *necessary*.

## Novelty of the question
```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 0
nearest: Foias & Temam 1983, self-similar universal homogeneous statistical solutions (after Hopf 1952); Migdal 2023 claims an answer for decaying turbulence
difference: the project asks for a class that closes n-place chances, with shear and walls; nearest work not excluded
would_change: reading Foias-Temam 1983: if it does not pose an invariant family for the real motion, towards N2
```
This rates the question, not any answer. It is one step more published than Ravn's N2: the statistical-solutions line had not been looked at.

## Searched, not reached, not known
- **Words:** Migdal Euler ensemble, loop equation, criticism, DNS test; Bruè De Lellis; Hopf equation exact solutions; non-Gaussian invariant measure or statistical solution; self-similar statistical solutions; Markov property preserved by Navier-Stokes; point-vortex invariant measure; multifractal or skewed random fields; Lundgren ensemble; Beltrami or Craik-Criminale ensembles (nothing returned); Shen & Wray; Burgers/Lévy closure. US web search, arXiv, Project Euclid, Springer.
- **Not reached:** Foias-Temam (Euclid page came back empty; Springer redirected to an authorisation page, which I did not follow); the Foias-Manley-Rosa-Temam book; Hopf 1952; Vishik-Fursikov; 2304.13719 (unreadable by the fetch tool).
- **So I don't know:** what Foias-Temam prove or assume; whether Lundgren 1972 bears on this; older Russian and French work; anything on a kept class in shear or between walls (none found).
- The fetch tool saved PDFs in its own tool-results folder, not in my scratch directory. None is in the repository and no Python was run.

## Sources
- [Migdal 2023](https://arxiv.org/abs/2304.13719), [Migdal 2024](https://arxiv.org/abs/2411.01389), [Migdal review](https://arxiv.org/abs/2511.02165), [Migdal 2026](https://arxiv.org/abs/2607.05745)
- [Bruè & De Lellis](https://arxiv.org/abs/2509.18992), [Rodhiya & Sreenivasan](https://arxiv.org/abs/2602.12501)
- [Menon & Srinivasan](https://arxiv.org/abs/0909.4036), [Grotto](https://arxiv.org/abs/1901.06744), [Hofmanová, Zhu & Zhu](https://arxiv.org/abs/2208.08290), [Constantin, La & Vicol](https://arxiv.org/abs/1903.11699)
- [Foias & Temam, CMP 90, 187](https://doi.org/10.1007/BF01205502), [max-entropy paper](https://arxiv.org/abs/2402.14240), [Shen & Wray](https://ntrs.nasa.gov/citations/19930074001), [Lundgren-ensemble preprint](https://arxiv.org/abs/2611.14095), [Robert & Vargas](https://arxiv.org/abs/0807.1042)
