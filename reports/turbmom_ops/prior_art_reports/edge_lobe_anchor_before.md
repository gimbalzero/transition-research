PRIOR-ART REPORT  stage=BEFORE  item=edge-lobe-anchor

Sources read: the inventor report at `/home/user/transition-research/reports/turbmom_ops/ideas/inventor/2026-12-18_label_free_edge.md`, plus prior_art.md (entries F2, principle edge reference, D85 part A) and papers.md. Nothing in the repository was edited.

**Already known?**
- **Part 1 (lobe-end anchor, LEA).** The organising idea is mostly published, as Bradshaw's interaction hypothesis:
  - Bradshaw, Dean & McEligot (1973), for ducts.
  - Morel, Torda & Bradshaw (1973; read pp. 549–564). They say there are two "simple" layers, the boundary layer and the mixing layer. Every other thin shear flow (jet, wake, wall jet) is two simple layers that adjoin at the velocity extremum.
  - In that paper the mixing layer's δ spans its whole width, between the points where τ = 0.05 τ_m. One length constant, L/δ = 0.09, serves both the mixing layer and the jets/wakes (Figs 1–2).
  - So "the anchor is where the one-signed stress layer begins (wall, axis, or the other side of a mixing layer)" is that classification under a new name.
  - Not found: using the lobe end as the anchor of a c-stretched 1%-velocity edge in an algebraic mixing length. Also not found: splitting at the stress zero rather than at the velocity extremum, which matters only in the wall jet.
  - Wei & Knopp (2023, JFM 958 A9) use an outer length δe − y_m, anchored on the point of maximum stress, with δe at 1% of max |uw|. I have this second-hand only.
- **Part 2 (quiescence detector Q).** Each ingredient is published separately:
  - A stress-level edge at uw = 0.01 |uw|max: Wei & Knopp 2023, which Lozier et al. 2025 describe as extendable to wakes and mixing layers.
  - Inviscid-region detection by Bernoulli reconstruction, "parameter-free" and applied to internal flows: Griffin, Fu & Moin 2021. In a channel it returns the centreline as the edge. Q deliberately declares no stream there.
  - Detection of inviscid versus viscous/turbulent regions by unsupervised learning on strain/rotation invariants: Otmani et al. 2022.
  - Not found: a sum of the normalised stress and its normal derivative used to tell a symmetry line or channel centre from a free stream.

**In what form**
- Morel, Torda & Bradshaw: a1 = 0.15 and L/δ = 0.09, with δ the distance between the τ = 0.05 τ_m points. The diffusion function G(y/δ) is correlated with dδ/dx, which is an input.
- Rudy & Bushnell 1973: one constant per class (already stored).
- Baldwin–Lomax: C_cp 1.6, C_kleb 0.3, C_wk 0.25, A+ 26. In wakes the exponential is set to zero, and y is said to be measured from the wake centreline. That is unverified; a forum thread reports disagreement on it.

**Known failures**
- The interaction is stronger in free flows than in ducts: centreline stress is about 0.55 τ_m in jets against about 0.1 τ_m in ducts (MTB 1973). Further failures are in Dean & Bradshaw 1976 and Weir, Wood & Bradshaw 1981 (stored under F2).
- Baldwin–Lomax F_max has multiple peaks. The rule is to take the peak furthest from the wall, and it becomes ambiguous in and after separation. Holding y_max is a workaround (Sakowski et al. 1992, read in full; Visbal & Knight 1984).
- Every threshold edge (1% stress, vorticity, diagnostic plot) is called arbitrary. They are also sensitive to free-stream turbulence and noisy tails (Griffin 2021; Lozier 2025).
- Vorticity-integral edges fail in channels and pipes (Griffin 2021).

**Untried, as far as I found** (low–medium confidence; shallow search):
- LEA as a c-stretch anchor with one c across the wall layer, jet, wake and mixing layer.
- Q's stress-gradient term as a stream/axis discriminator.
- Either one applied to a step under a top wall.

I did not obtain Stock & Haase 1989 (AIAA J 27(1):5–14, doi:10.2514/3.10087). From memory, and unverified, it gives δ ≈ 1.936 y_max. Nor did I obtain Degani & Schiff 1986, whose first-peak cutoff (unverified) is a precedent for picking the connected structure.

**Sources**
- Morel, Torda & Bradshaw 1973, NASA Free Turbulent Shear Flows, pp. 549–559: https://ntrs.nasa.gov/citations/19730019437 (read)
- Sakowski et al. 1992, NASA TM-105810: https://ntrs.nasa.gov/citations/19930000899 (read)
- Griffin, Fu & Moin 2021, PRF 6, 024608: https://arxiv.org/abs/2010.14656 (ar5iv text via a summarising tool, not read in full)
- Lozier et al. 2025, arXiv:2502.00157 (review section via a summarising tool)
- Wei & Knopp 2023, JFM 958 A9: https://elib.dlr.de/194437 (secondary only)
- Otmani et al. 2022, arXiv:2207.02929 (title only)
- Baldwin–Lomax constants via CFD-Online (secondary)

**Papers to register**
- Update MorelTordaBradshaw1973: "prior_art (edge-lobe-anchor BEFORE): pp. 549–564 read; δ between τ = 0.05τ_m points; L/δ 0.09 for mixing layers and jets/wakes; split at the velocity extremum with overlap".
- Update Sakowski1992: "edge-lobe-anchor: F_max multiple peaks, take the furthest".
- `| Lozier2025 | Lozier, M., Deshpande, R., Zarei, A., Lindić, L., Abu Rowin, W. & Marusic, I. (2025). Defining the mean turbulent boundary layer thickness based on streamwise velocity skewness. arXiv:2502.00157 (JFM, details unverified) | https://arxiv.org/abs/2502.00157 | prior_art (edge-lobe-anchor): review section via summary | open arXiv (upload) |`
- `| Otmani2022 | Otmani et al. (2022). Towards a robust detection of viscous and turbulent flow regions using unsupervised machine learning. arXiv:2207.02929 (authors/venue unverified) | https://arxiv.org/abs/2207.02929 | prior_art (edge-lobe-anchor): title only | open arXiv |`
- `| StockHaase1989 | (Stock, H. W. & Haase, W., unverified) (1989). Determination of length scales in algebraic turbulence models for Navier-Stokes methods. AIAA J. 27(1), 5–14 | 10.2514/3.10087 | prior_art (edge-lobe-anchor): record only | wanted |`
- Note for the register: Wei2023 and WeiKnopp2023 are duplicate rows.

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 2
nearest: Morel, Torda & Bradshaw 1973 (NASA Free Turbulent Shear Flows) — Bradshaw interaction hypothesis: flows are one-signed "simple" layers (boundary layer, mixing layer), jets/wakes split at the extremum, one L/δ = 0.09
difference: lobe end used as the anchor of a c-stretched 1%-velocity edge in an algebraic length, split at the stress zero without overlap; nearest work not excluded
would_change: a published algebraic model anchoring its edge/length at the zero-stress point or the far edge of a mixing layer (toward N0); evidence that the stress-zero vs extremum split or the stretch is materially new (toward N2)
```

Part 2, rated separately:
```
NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 2
nearest: Griffin, Fu & Moin 2021 (PRF) — parameter-free inviscid-region edge for internal and external flows; Wei & Knopp 2023 1%-of-max stress edge
difference: normalised stress plus stress-gradient sum separating symmetry lines/channel centres from free streams; nearest work not excluded
would_change: a zonal Euler/Navier–Stokes or RANS edge sensor using |∇·τ| with τ (e.g. Brezzi–Canuto–Russo-type viscous-region detection) (toward N1)
```
