# Scout report: cross-field seeds for κ and B (2026-12-16, commit f8c155c)

Stored verbatim. Its scratch script was not kept; its numbers are screen-grade.

## Scout report: cross-field seeds for κ and B (commit f8c155c; 2026-12-16; no files edited)

I read the required files, facts 56-60, both 12-16 scout reports, the three prior-art reports and D77-D79. My one script is `/tmp/claude-0/s/755704392552/scratchpad/inner.py`. It is read-only on committed DNS, and its numbers are screen-grade.

**Bottom line.** None of S1-S8, and none of my own seeds, gives κ to ±2% or B to ±0.3 in closed form. The reason is structural, and it is the useful answer to the owner's belief. In critical phenomena, symmetry and dimension fix **exponents**. The two scale factors (here u_τ and ν/u_τ) fix the units, and every other **amplitude** is then universal but can only be computed by solving the fixed-point theory itself. This is two-scale-factor universality (Privman, Hohenberg & Aharony 1991, from memory). The log law is an exponent-zero, marginal statement. 1/κ and B are amplitudes. So "symmetric and simple" can fix the form of the law but not the two numbers. The only exact sources of amplitudes known in physics are integrable fixed points (2-D Ising, 1-D KPZ) and direct solution. NS is not integrable.

### Seeds

| # | Precise object | Kind of number | Nearest work | Paper kill test (<2 h) and verdict |
|---|---|---|---|---|
| S1 | Natural measure of NS on the constant-stress layer | Whole U⁺(y⁺): an offset; slope only at Re_τ ≳ 5000 | Kawahara & Kida 2001 (memory). Azimi & Schneider 2020, JFM 888 A15 (abstract read): an edge-tracked travelling wave becomes self-similar in inner units as Re→∞; no profile is in the abstract. | Box check done (below): it converges. **Becomes Charter 1.** |
| S2 | Rescaling map T_λν_t(y)=λ⁻¹ν_t(λy) | None | Yakhot & Orszag RNG, κ 0.372 (abstract, via prior art) | The fixed points are the whole line ν_t = c·y, so κ is exactly marginal and the map is an identity. **Dead.** RNG's 0.372 fails F1 by 5-7%. |
| S3 | H³ half-space; ln y is the Busemann function, with Δ_H(ln y) = −2 | Spectral bottoms 1 (H³) and ¼ (H²): pure numbers, not a flux-to-gradient ratio | Lie-group analyses (Oberlack, memory) | Dilations act on U through a character of the non-compact group (ℝ,+). Every slope is allowed, so κ cannot be quantised (see Charter 2). Matching ¼ or 1 to anything would be numerology. **Dead.** |
| S4 | Kosterlitz-Thouless vortex-image unbinding; universal jump 2/π | A stiffness ratio. To give B it needs Γ/ν and the core size a⁺. | Nelson & Kosterlitz 1977 (memory) | Γ/ν and a⁺ are measured inputs, and a⁺ enters ln(2y/a), so F2 kills it. 2/π compared with any wall number is numerology. **Dead.** |
| S5 | Busse multi-α bounds; wall-to-wall optimal transport | Only a constant C_f bound; no log law | Kerswell & Soward 1996; Tobasco & Doering 2017 (memory); backlog I14 | Already closed by I14: bounds miss the data by a factor of 11-16. **Dead.** |
| S6 | Directed-percolation onset | Exponents only; Re_c is not universal | Lemoult et al. 2016 and Sano & Tamai 2016, Nat. Phys. (memory) | Mapping Re_c to δ⁺ needs a chosen O(1) factor, and F2 allows ±6%. B = 5 ↔ δ⁺ ≈ 11 is numerology. **Dead.** |
| S7 | Generalised Kolmogorov (KHMH) equation in y | None | Hill 2002; Cimarelli, De Angelis & Casciola 2013 (memory) | It leaves pressure and inhomogeneous fluxes unclosed. An identity the model already satisfies fixes nothing (fact 56). **Dead.** |
| S8 | SLE₆ vorticity isolines; polymer adsorption | Exponents only; nothing with the dimensions of B | Bernard, Boffetta, Celani & Falkovich 2006 (memory) | **Dead** on kind. The SLE parameter "κ" shares only a letter with von Kármán's κ. |
| N1 | Milne/Kramers half-space problem (Wiener-Hopf; Hopf constant 0.7104, memory) | Normally an offset | Radiative transfer; gas slip | With free path κy the Knudsen number equals κ at every height. The problem stays scale-invariant, so kinetic effects only rescale the slope. The offset comes from ν alone, which gives the floor ln κ/κ = −2.3. **Dead.** |
| N2 | Sum-of-squares / auxiliary-function bootstrap | A two-sided bracket at best | Tobasco, Goluskin & Doering 2018 (memory) | Sharp bounds pick extremal trajectories, not the natural measure. **Dead** under I14. |
| N3 | Discrete scale invariance (Perry-Chong hierarchy): κ = ln λ*/ΔU⁺ per level | Slope | Perry & Chong 1982 (memory) | Both λ* and ΔU⁺ are chosen, so F1 kills it. **Dead.** |
| N4 | Poisson-Boolean percolation of attached eddies in H³ (λ_c, λ_u) | Slope, in principle | Tykesson 2007; Benjamini & Schramm 2001 (memory) | Needs the eddy radius in hyperbolic units (a chosen aspect ratio) and a circulation. **Dead** on F1. |
| N5 | Virk's maximum-drag-reduction log law ↔ lower-branch ECS | A second universal slope, about 1/11.7 | Xi & Graham 2012 (memory) | A control for any ECS route to κ, not a route itself. **Note only.** |
| N6 | Josephson-Anderson relation (drag = vorticity flux) | None: classical vorticity is not quantised, and the flux is zero in Couette | Eyink 2021, PRX (memory) | **Dead.** |

### Charter 1 (rank 1): the inner function U⁺(y⁺ ≤ 100) computed once by NS on the constant-stress (Couette) problem (S1 made concrete; owner ruling first)

- **Foundation.** The wall layer has no parameter, so its inner function is a universal output of NS. Compute it once, on the canonical zero-pressure-gradient flow, and carry it into every wall row. Do the same for a pressure-gradient family (Couette-Poiseuille). This would replace B. It does not touch κ.
- **Why it differs.** From wall-offset charter 1: it uses the natural measure, so no branch is selected. From wall-offset charter 2: it is computed offline, with no runtime cell. It targets a function, not B.
- **Numbers and labels.**
  - NS solution: exact, computed.
  - Choice of Couette as the canonical flow: chosen.
  - Box: numerical. My check: the 20π and 100π boxes agree to 0.003 at y⁺ ≤ 100.
  - Re_τ: numerical, but it needs a second committed Couette Re.
  - Hand-over height y_m⁺ ≈ 100: chosen.
  - p⁺ family: computed from Couette-Poiseuille DNS.
  - κ above y_m⁺: measured, or Baumert's 1/√(2π) if the judge rules it derived.
- **Requirements check.**
  - R1-R3: met.
  - R4: depends on the owner ruling.
  - R5: at risk (a laminar switch is needed).
  - R6-R8: met.
  - R9: met only if the table counts as a universal function, not as row data.
  - R10: at risk on APG and separated rows.
  - R11: at risk, because a wall function in 2-D is a separate code path.
- **Limits targeted.** L1-L2: the drag rows.
- **Kill test.** It must be blind: I have already seen channel, pipe and boundary-layer data at y⁺ = 100. Freeze the table first. Then predict U⁺ at y⁺ 30, 50 and 100 for `open_channel_dns`, `annulus_dns`, `rect_duct_dns` and the Couette-Poiseuille sets. It dies if any case misses by more than 0.3, or if the p⁺ correction is not computable from the Couette-Poiseuille DNS. A known risk: pipe Re_τ 500 sits +0.42 above at y⁺ = 100.
- **Cost and risk.** Hours, since the data are committed. The main risk is the ruling itself: if the owner calls a DNS-computed number "derived", this charter is nearly free. That shows the ruling decides the B problem, so it should be made explicitly. κ stays open.

### Charter 2 (rank 2): class statement, "symmetry, geometry and universality-class exponents cannot fix κ or B"

- **Foundation.** The similarity group of the overlap layer acts on U through continuous characters of (ℝ,+), which are all linear. So any construction that uses only this group, its exponents and linear exact constraints leaves 1/κ free. B is an integration constant that only ν breaks. Fixing κ needs a compact symmetry, which the wall layer does not have, or a dynamical amplitude.
- **What it covers.** S2, S3, S6, S8, N3, N4 and Lie-group methods.
- **Labels.** Every step is exact. The proof is short and Lean-checkable.
- **Requirements.** R1-R11 do not apply: this is not a rule.
- **Kill test.** One counterexample is enough: any published symmetry-only κ.
- **Novelty risk.** Probably N1, given Millikan, Barenblatt's incomplete similarity and D78(a).
- **Cost.** One session.

### Anomaly (screen-grade)

- **Inner function universal, slope not.** At Re_τ ≥ 2000, U⁺(100) is 16.36-16.49 across channels, pipes and boundary layers, and Couette at Re_τ 500 gives 16.39. Over y⁺ 5-100 the high-Re channels, pipes and Couette agree within 0.15. At the same time the local slope y⁺dU⁺/dy⁺ at y⁺ = 100 is 2.36 in channels, 2.50 in pipes and 2.33 in boundary layers, a 6% spread.
- **Low-Re offsets follow the pressure gradient.** At low Re the pressure-driven flows sit above Couette: channel 550 by +0.12, pipe 500 by +0.42. This fits Luchini 2017 (PRL 118, 224501; abstract and secondary sources only).

### Frame signs

- **F1 and F2 are not independent.** At fixed U⁺(100), δB = ln 100 · δ(1/κ). A 2% error in κ therefore moves B by 0.23, which is almost the whole ±0.3 budget. Better targets are U⁺(y⁺ ≤ 100) plus one slope with a pressure-gradient term.
- **Is κ universal to ±2% at all?** Without Luchini's term, the data say no (fact 42; Nagib & Chauhan 2008, abstract: κ depends on the flow, with a universal κ-B relation).
- **An NS-computed κ needs a half-decade plateau.** That means Re_τ ≳ 5000, so a κ computed by NS costs about as much as the Lee-Moser DNS, even in minimal boxes. Flores & Jiménez 2010 was not read in full.

**Sources:** [Azimi & Schneider (arXiv:1912.04850)](https://arxiv.org/abs/1912.04850) · [Luchini (arXiv:1612.07361)](https://arxiv.org/pdf/1612.07361) · [Nagib & Chauhan (APS abstract)](https://archive.aps.org/dfd/2008/ha/6) · [Monkewitz 2023](https://ar5iv.labs.arxiv.org/html/2303.08071) · [Flores & Jiménez 2010](https://www.bohrium.com/paper-details/hierarchy-of-minimal-flow-units-in-the-logarithmic-layer/811761548128157697-3872). Everything else above is marked as from memory.

Files: `/home/user/transition-research/reports/turbmom_ops/ideas/cross_field_2026-12-16.md`, `/home/user/transition-research/data/couette_dns_lee_moser2018/`, `/tmp/claude-0/s/755704392552/scratchpad/inner.py`.
