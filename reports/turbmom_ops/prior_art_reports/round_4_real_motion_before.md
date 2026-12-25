# Prior art before round four: closures that carry real motion

Stored verbatim (prior-art agent, 2026-12-25, session branch).

---

**Philippa, prior art BEFORE, round four.** I read repo files and the web only; I committed nothing and opened no scores, sealed files or injection/suction data. "Full" means read; "part" means pages read; "snippet" means a search summary.

**Short answer:** I found no model in the three classes that gives the wall-flow slope and mean with nothing fitted or chosen. Where the slope comes out right, a number was picked. Where nothing was picked, it failed.

## 1. Putting back the dropped wave-wave action
- **Restricted nonlinear (RNL), nothing added:** slope constant 0.71 at Re_τ 350 and 0.77 at 950, B 11.1 and 14.0 (Farrell group, quoted in Bretheim, full). This is a published failure.
- **Keeping fewer waves (Bretheim et al. 2014, full; half channel, Re_τ 110-340):** 0.41 and B 5.0 are reached, but the single wave is chosen at each Re by matching an empirical skin-friction law. That is a fit. The chosen wavelength is about 150-200 wall units. Cost is about 1/100 of DNS. Gayme & Minnick 2020 (part) tie the choice to a dissipation-spectrum peak, taken from data.
- **Generalised quasilinear, moving the cut** (Hernández, Yang & Hwang, parts). Both studies are LES with a subgrid constant (Vreman, 0.03), so they are not constant-free. Friction changes below are my arithmetic (Re_τ squared) from their tables. Part 1 states fixed mass flux; for Part 2 I assumed it.
  - Streamwise cut, small box, LES Re_τ 1673: no extra waves -20%; 1 wave +10%; 5 waves +15%; 25 waves +7%. **Not monotonic.**
  - Spanwise cut, large box, LES Re_τ 1974: 1 wave -15%; 5 waves -3%; 25 waves -2%; 64 waves 0%.
  - They quote no slope constant. In the figures, the coarsest cuts put the mean well above LES.
  - With a high enough cut the modelled waves die to zero, so the model becomes a truncated simulation.
- **Modelled remainder:** eddy viscosity and/or forcing (Hwang & Eckhardt 2020; Holford et al. 2023), with constants or forcing fitted. Already covered in `forced_linear_response_I10.md`.
- **Amplitude set by marginal stability** (Michel & Chini line, snippet): a derived quasilinear reduction with no fitted amplitude, seen for stratified flows, not wall flows. Malkus's channel version failed (`stability.md`).

## 2. Carrying draws or a few real swirls
- **Log-lattice channel** (Elnahhas & Moin 2024, body read; Re_τ 180 and 395; golden-ratio spacing; 26×13 wall-parallel modes against 770×290). The strength of the nonlinear term is left arbitrary by the construction.
  - At strength 1 the flow rate is far too high and streamwise fluctuations are 1.65 times DNS.
  - At strength φ² the flow rate is close, but the slope constant comes out about φ² times too large (about 1.0).
  - A published failure. Their fix, reweighting the couplings, is proposed there. A conference abstract (snippet) says it recovers the constant, with weights chosen to mimic wave packets.
- **Reduced wave-vector sets** (isotropic only, snippets): Kolmogorov constant about ten times too large in the Uhlig-Eggers self-similar set; fractal decimation makes the spectrum shallower and suppresses intermittency. I found no sheared use.
- **Minimal boxes** (full Navier-Stokes, nothing fitted): healthy up to a height of about 0.3-0.4 of the box width; above that the mean is too high (Flores & Jiménez 2010 and followers, secondary only; the open copy refused the fetch). The width is a choice. I found it used as a diagnostic, and as a patch coupled to LES (Carney et al. 2020; Sandham et al. 2017, snippets), not as a parameter-free closure.
- **Random coupling** is DIA; see `pair_memory_before.md` and `PRIORART_channel_closure.md`. **Stochastic Lagrangian and one-dimensional-turbulence models** carry fitted constants (from memory, unverified).

## 3. Self-similar families closed by scale similarity
- **Attached exact states** (Yang, Willis & Hwang 2019, part): travelling waves self-similar across sizes. High Re needs a raised Smagorinsky constant and damping with A+ = 25. They derive no slope constant and sum no hierarchy.
  - A single state is **not** the mean: at width 0.5h, U+ reaches about 60-70 against about 27 in the full simulation (their fig. 11, by eye).
  - Agreement appears only against a simulation whose outer fluctuations are artificially damped.
- **Vortex-wave arrays** (Hall 2018, page summary): arrays can support a logarithmic mean. I saw no constant.
- **Uniform-momentum-zone theory** (Montemuro et al. 2020, snippet): asymptotic self-sustaining structure; I saw no constant.
- **Hierarchy-of-layers theory** (Klewicki, Fife, snippets): a slope constant of φ⁻² = 0.382 is reported under an assumed exact similarity of adjacent layers. **This needs reading before any card claims a similarity-derived constant.**
- **Attached-eddy and resolvent hierarchies:** weights or eddy shape come from data (partly from memory).

## 4. Untried (low to medium confidence: not found, which is not proof of absence)
- The wave-wave term derived from the exact equations on top of kept streaks in a wall flow, with no cut, eddy viscosity or fitted forcing.
- A generalised quasilinear cut study with no subgrid constant. Kellam's 2019 dissertation may hold one (not read).
- A ladder of minimal boxes, each fed by the next, closed by similarity alone, giving a mean profile.
- A sum of exact states whose weights follow from a stated condition.

**Criticisms to expect:** the answer depends on which waves are kept; quasilinear models damage the slow pressure and cascade (GQL Part 1); exact states cover a small set of motions; box or lattice spacing acts as a hidden constant.

## Ratings
A card that only band-limits RNL or moves a GQL cut is **N0**. The ratings below are for the "nothing fitted or chosen by data" versions. Nearest work is not excluded for any of them.

```
NOVELTY (1: restore the dropped wave-wave action, no fitted number)
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Hernandez, Yang & Hwang 2021 (GQL channel); Bretheim et al. 2014 (band-limited RNL)
difference: a derived replacement for the dropped term, with no cut or subgrid constant; nearest work not excluded
would_change: Kellam 2019 or a marginality-closed quasilinear channel solve -> N1

NOVELTY (2: closure carrying a few real swirls or draws, wall flow)
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Elnahhas & Moin 2024 (log-lattice channel); Flores & Jimenez 2010 (minimal boxes)
difference: couplings and box fixed by the equations, used to close the mean; nearest work not excluded
would_change: a reweighted-lattice paper with derived weights giving the constant -> N1

NOVELTY (3: self-similar family closed by similarity alone)
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Yang, Willis & Hwang 2019; Klewicki/Fife layer hierarchy (2005-2014)
difference: actual solutions summed to a mean with no measured weight; nearest work not excluded
would_change: Klewicki's derivation or Hall 2018 in full -> N1
```

The Elnahhas brief and both GQL papers were read in large part, not to the end, so I count only Bretheim as read in full.

## Papers to register
Farrell2016, Bretheim2015, HwangEckhardt2020 and Holford2023b are already there.

| key | reference | link | read | access |
|---|---|---|---|---|
| Hernandez2021a | Hernández, Yang & Hwang (2021). GQL channel, Part 1 | [arXiv:2108.12395](https://arxiv.org/abs/2108.12395) | pp.1-20 | open |
| Hernandez2021b | same, Part 2 | [arXiv:2112.01972](https://arxiv.org/abs/2112.01972) | pp.1-14 | open |
| ElnahhasMoin2024 | Turbulent channel flow with logarithmic scale-local interactions. CTR Annual Research Briefs, 157- | [CTR](https://web.stanford.edu/group/ctr/ResBriefs/2024/15_Elnahhas.pdf) | pp.157-168 | open |
| GaymeMinnick2020 | A coherent structure based approach to modeling wall-turbulence | [NSF PAR](https://par.nsf.gov/servlets/purl/10136694) | pp.1-9 | open |
| Yang2019 | Yang, Willis & Hwang. Exact coherent states of attached eddies. JFM 862, 1029 | [White Rose](https://eprints.whiterose.ac.uk/id/eprint/139818/) | parts | open |
| Hall2018 | Vortex-wave interaction arrays: a sustaining mechanism for the log layer. JFM | [Cambridge](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/vortexwave-interaction-arrays-a-sustaining-mechanism-for-the-log-layer/FCBDBCB65D7FEC942B23428F51BE1BD6) | page summary | wanted |
| Montemuro2020 | Montemuro, White, Klewicki & Chini. SSP theory for uniform momentum zones. JFM | [Cambridge](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/selfsustaining-process-theory-for-uniform-momentum-zones-and-internal-shear-layers-in-high-reynolds-number-shear-flows/81AF163DD000DCD612E528A3E8A4B94C) | snippet | wanted |
| Klewicki2009 | On the logarithmic mean profile. JFM | [doi](https://doi.org/10.1017/S002211200999084X) | snippet | wanted |
| FloresJimenez2010 | Hierarchy of minimal flow units in the logarithmic layer. Phys. Fluids 22, 071704 | none obtained | secondary | wanted |
| CampolinaMailybaev2024 | Logarithmic lattice models for flows with boundaries | [arXiv:2405.04112](https://arxiv.org/abs/2405.04112) | not read | open |
| Carney2020 | Carney, Engquist & Moser. Near-wall patch representation. JFM | [arXiv:1910.06957](https://arxiv.org/abs/1910.06957) | snippet | open |
