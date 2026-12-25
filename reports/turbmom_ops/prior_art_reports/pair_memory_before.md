**Tilda, prior art, BEFORE.** Read in full: Kraichnan 1987 only. Read in part: Krommes 2002 review (printed pp. 85-87, 119-125, 137-140, 159-165, 181-182, 187-188, 197-199) and Nivarti et al. (pp. 1-8). The rest is abstracts, search snippets or memory. No scores or sealed files opened.

**1-2. Published joint or pair memories** (pages are Krommes's)
- **Exact form (MSR, Bethe-Salpeter), pp. 162-164.** Σ = ½γKγ, where K is the joint two-body function. DIA is exactly the choice I=0, K=(GG)_sym: the product. No constants. The full form keeps DIA's invariants; that does not show a truncation does.
- **Vertex renormalization** (Kraichnan 1961), pp. 85-87, 160. Random oscillator at infinite Kubo number, zero-frequency response: first correction 1.27, exact 1.25, DIA 1.0. Higher polynomial orders are ill-behaved. No order is invariant under random uniform carrying. On random advection the first correction reduces the spurious effect without removing it (p.140). No shear-flux or Kolmogorov-constant result found.
- **Decimation** (Kraichnan 1985), pp. 197-199. A constraint gives closures invariant under random carrying. Very complex and little studied.
- **White-in-time passive scalar** (Kraichnan 1968, 1994), pp. 123-124. The pair equation closes exactly, with relative diffusivity: a true pair memory, in that limit only.
- **Clumps** (Dupree 1972), pp. 119-125. Two-point relative diffusion for stirred pairs. Krommes argues its predicted fluctuation enhancement is generally wrong.
- **CE2/GCE2** (Nivarti, Marston, Tobias). GCE2 is an exact closure of generalised quasilinear dynamics: pairs carried by the same realised low modes. No ensemble memory over stirrers. Rank instability.
- **Steady random flow** (Dentz & Tartakovsky 2008, snippet): a four-point closure where two-point ones fail; exact transversally.
- **Lagrangian closures and test-field model.** These still multiply memories. Test-field constant A=1.064 (p.188). LRA Kolmogorov constant about 1.73 (repo record). LHDIA about 1.77 (memory, unverified).

**3. Already reported?**
- **Failure with shared stirrers: yes.** Kraichnan 1964, as given on p.139: for one random uniform stirrer the exact triple average is 1, but DIA's product of three averages decays. Eulerian DIA then gives k^-3/2.
- **Eddy viscosity: yes, for Eulerian factoring.** Kraichnan 1987, section 5: splitting covariance from mean Green function fails for broad spectra because the factors' convection effects are correlated.
- **The same section leaves a gap.** He calls Lagrangian factoring plausible and writes that it "would be interesting to see how good" it is with exact Lagrangian averages. I found no such test, but did not search citing papers.
- **That a joint average repairs it:** exact by construction for uniform or white-in-time stirrers. I found no statement for frozen or finite-time non-uniform stirrers in shear.
- **Large Kubo number:** DIA's oscillator autocorrelation time is within about 20% (p.137), and it decays where the exact response does not.

**What differs here.** Your W already undoes the stirrers' carrying, so the uniform-sweeping explanation does not by itself cover W to B (+19 to +45%). Your factoring (two weak waves' memories) is also not Kraichnan's (response times covariance). W is not LRA's memory, so the result does not show that LRA or the test-field model fails.

**4. Untried (low confidence)**
- Kraichnan's proposed exact-input test of Lagrangian factoring.
- A Bethe-Salpeter or first-vertex correction applied to shear momentum flux.
- A self-consistent pair-memory closure for Navier-Stokes shear flow, with realisability and energy checks.

**Criticisms to expect:** four-point cost, no realisability guarantee for truncated vertex closures (unverified), and no invariance from Eulerian vertex corrections.

**Sources**
- Kraichnan, R. H. (1987), Complex Systems 1, 805. https://wpmedia.wolfram.com/uploads/sites/13/2018/02/01-4-14.pdf
- Krommes, J. A. (2002), Phys. Rep. 360, 1; preprint https://bp-pub.pppl.gov/pub_report/2001/PPPL-3546.pdf
- Kraichnan (1961), J. Math. Phys. 2, 124, doi:10.1063/1.1724206 (not read)
- Kraichnan (1964), Phys. Fluids 7, 1723 (memory for venue; content via Krommes)
- Kraichnan (1985), decimation (via Krommes)
- Nivarti, Marston & Tobias, https://arxiv.org/pdf/2303.07204
- Dentz & Tartakovsky (2008), Phys. Rev. E 77, 066307 (snippet)

**Papers to register**
- | Kraichnan1987 (update) | Eddy viscosity and diffusivity | https://wpmedia.wolfram.com/uploads/sites/13/2018/02/01-4-14.pdf | prior_art (pair memory BEFORE): read in full | open |
- | Krommes2002 | Krommes, J. A. (2002). Phys. Rep. 360, 1-352 | https://bp-pub.pppl.gov/pub_report/2001/PPPL-3546.pdf | same: sections read | open |
- | Nivarti2023 | Nivarti, G. V., Marston, J. B. & Tobias, S. M. DSS using generalised cumulant expansions | https://arxiv.org/abs/2303.07204 | same: pp. 1-8 | open |
- | Kraichnan1961 | J. Math. Phys. 2, 124 | 10.1063/1.1724206 | same: not read | wanted |
- | Kraichnan1964K41 | Phys. Fluids 7, 1723 (unverified) | — | same: not read | wanted |
- | DentzTartakovsky2008 | Phys. Rev. E 77, 066307 | 10.1103/PhysRevE.77.066307 | same: snippet | wanted |

**5. Novelty.** The finding is rated on its central claim, that the product fails and a joint average repairs it. The narrower measurement (carrying undone, non-uniform stirrers, weak-shear flux) would be N2 on its own. I give the lower rating.

```
NOVELTY (finding)
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Kraichnan 1987, section 5 "Breaking the averages" (with his 1964 random-advection argument)
difference: non-uniform stirrers, carrying already undone, weak-shear momentum flux measured against exact (that part N2; nearest work not excluded)
would_change: a full search of work citing Kraichnan 1987; up to N2 if the claim is restricted to carrying-compensated memories and nothing turns up

NOVELTY (closure with a pair memory)
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: MSR Bethe-Salpeter / vertex renormalization (Kraichnan 1961; Martin, Siggia & Rose 1973; review 2002)
difference: a computable pair memory from the exact linear propagator under an independent stirrer copy, for shear momentum flux, was not found (that construction N2; nearest work not excluded)
would_change: a published shear-flow closure with that pair propagator would settle N1 or N0 for the construction
```
