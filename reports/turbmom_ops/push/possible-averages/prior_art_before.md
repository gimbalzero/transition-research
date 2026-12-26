*(Stored word for word by Serafina, 2026-12-26; the agent has no write tool.)*

**Crispin, prior art, BEFORE: possible averages (commit 3236781).** No scores, closed files or excluded branches opened. "Inf." marks my own inference (unverified).

**Three points that change the question**
1. **Possible averages and uniform-carrying invariance do not exclude each other in pair closures, as published.** Kraichnan's test-field model (TFM) is invariant, and he proved it realizable by a Langevin model for Hermitian linear damping (Krommes pp.187-188).
2. **A Lagrangian-derived one-time closure is published as realizable.** Markovianized LRA (MLRA): invariant, no adjustable parameter, "satisfies the requirement of realizability", equal to LRA in steady turbulence (Gotoh, Rogallo & Herring 1992, pp.139, 142, crediting Gotoh et al. 1988, not read).
3. **For two-time Lagrangian closures it is open.** Zhou 2009, p.33: not known to be exact closures or to have Langevin representations; no evidence they are non-realizable, no proof they are.

**1. Processes and what they break** (D2 and D5 as published; a dash means not assessed)

| Closure; process | Breaks | Where |
|---|---|---|
| DIA; N coupled copies, frozen random signs, N to infinity | D3, so D5 (k^-3/2) | Krommes pp.131, 138-139 |
| DIA; Langevin with Gaussian auxiliary field (Leith 1971; Kraichnan 1970) | D3, D5 | Krommes pp.132-133 |
| Large-N spherical model (Mou & Weichman 1993; Eyink 1994); same DIA | D3, D5 | Krommes p.132; Eyink abstract |
| Markovian random coupling, white in time (Frisch, Lesieur & Brissaud 1974) | D4: constant trio time | Eyink & Frisch p.7 |
| EDQNM; white noise times sqrt(theta) | D4 if the rate has a constant; D3 if the rate is DIA's; with waves theta can be negative (D0) | Krommes pp.183-184, 201-203 |
| TFM and inhomogeneous TFM (1972: mean shear, any walls) | D4: A = 1.064, matched to DIA; D0 fails with waves (Bowman & Krommes 1997) | Krommes p.188; 1972 abstract |
| Realizable Markovian closure; Langevin, coloured noise | D3; D0 is obtained by clipping | Krommes p.204; stored report |
| Decimation (Kraichnan 1985; Williams et al.); representative random force under constraints | No closed theory for NS. A constraint gives D3; complexity is great | Krommes pp.197-199 |
| QDIA (Frederiksen); generalized Langevin | D3 unless a cutoff alpha is added (then D4); D1: topography on periodic domains, no walls found | Review 2024, pp.19-20; stored |
| Shell large-N (Pierotti 1997) | D1 walls; D3 not posed (inf.) | Eyink & Frisch p.8 |
| CE2/S3T with noise; quasilinear plus noise | D2, D4 | Memory and stored reports (unverified) |
| Langevin/PDF with structure (Van Slooten & Pope 1997; Durbin & Speziale 1994) | D4: model constants; one-point | Abstracts/search only |
| Helical or fractal decimation | A modified fluid, not a closure | Memory, unverified |

**2. Is there a clash theorem?** I found none, and none for "Lagrangian closure makes averages impossible".
- Eyink & Frisch p.7: no random coupling model has been found for Lagrangian variants of DIA.
- Krommes p.182: no realizable primitive amplitude representation of LHDIA is known.
- Frederiksen et al. 2024, p.19: quasi-Lagrangian closures are not guaranteed realizable.
- Zhou p.32: Lagrangian variables "appear to lose" stochastic representations.
- **Contrary claims.** Pandya 2004 offers model equations for McComb's LET and Herring's SCF, and says one is available for Kaneda's theory, citing Kaneda 1981 (not read). In the two constructions, noise strengths are fitted back from the closure and I see no proof that they are non-negative; LET's "damping" is written with a second time t'. So they do not establish D0 (inf.). LET is also noted there as not invariant.
- LHDIA, SBALHDIA: no process found. Belinicher-L'vov: none found (search only).
- Inf.: a theorem covering one-time, scalar-memory box closures would conflict with TFM and MLRA. It would need a premise such as D1(b), anisotropy, or two times. Also, D3 for the averaged equations and D3 for each draw of the model process are different demands; Langevin models with an independent auxiliary field seem to give only the first.

**3. White-in-time pair equations, and the trio time**
- With exact shear or walls: TFM 1972 is written for them; I found no solved wall case. Inhomogeneous EDQNM (Bertoglio & Laporta, SCIT) and shear EDQNM (Cambon school) use constants (search only and stored reports). I did not search exhaustively.
- Ways with **no number** (none shown with exact shear or walls):
  - DIA response, solved with R: not invariant.
  - MLRA: LRA's Lagrangian response; isotropic.
  - LMFA (Bos & Bertoglio 2013): rate = E/F, with F the velocity-displacement correlation; C_K about 1.7. Its choices: exponential time shape, representative, displacement decay rate. Its scalar constant is about half the measured one.
  - Kitamura 2020: from short-time behaviour (abstract only).
- TFM's A is computed by a matching choice, so D4 would have to name it.
- Inf.: LMFA-type theta = 1/(eta_k+eta_p+eta_q) >= 0 fits the Leith Langevin form. I did not see the paper state realizability.

**4. Exact shear in the three-swirl memory with possible averages**
- **As literally asked, it exists:** DIA for shear flow (Kraichnan 1964, Phys. Fluids 7, 1048, not read) with its random-coupling model. It fails D3 and D5; this is the brief's Known item 1.
- Together with D3 and D4: not found. Nearest: TFM 1972 (walls, shear, invariant, one chosen number, scalar trio times).
- D5 for LRA (1.72; skewness 0.61) is the brief's figure; I did not recheck the skewness.

**Untried, as far as found (medium-low):** a process whose exact averages carry exact non-normal linear motion inside an invariant, number-free trio memory.

**Sources**
- Krommes 2002, Phys. Rep. 360: https://bp-pub.pppl.gov/pub_report/2001/PPPL-3546.pdf
- Eyink & Frisch, "Robert H. Kraichnan": https://arxiv.org/abs/1011.2383
- Zhou, review preprint 2009: https://www.osti.gov/servlets/purl/1213657
- Frederiksen, Kitsios & O'Kane 2024: https://arxiv.org/abs/2407.10085
- Gotoh, Rogallo & Herring 1992, RIMS Kokyuroku 800: https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/a0de9af8-c615-45dc-a033-c4c80b8b8a62/content
- Bos & Bertoglio 2013, J. Turbul. 14: https://arxiv.org/abs/1301.5519
- Pandya 2004 (preprints): https://arxiv.org/abs/cond-mat/0401303 and https://arxiv.org/abs/cond-mat/0401227
- Kraichnan 1972, JFM 56, 287: https://doi.org/10.1017/S0022112072002873 (abstract)
- Frisch et al. 1974, JFM 65, 145: https://doi.org/10.1017/S0022112074001303 (abstract)

**Papers to register** (papers.md; update existing rows where present)
- | Pandya2004LET | Model representation for LET theory | arXiv:cond-mat/0401303 | prior_art (possible averages): read in full | open |
- | Pandya2004SCF | Model representation for SCF theory | arXiv:cond-mat/0401227 | same: read in full | open |
- | BosBertoglio2013 | LMFA, J. Turbul. 14 | arXiv:1301.5519 | same: read in full | open |
- | EyinkFrisch2011 | Robert H. Kraichnan (year from memory) | arXiv:1011.2383 | same: pp. 6-10, 18-24 | open |
- | Zhou2010 | RG theory for turbulence, Phys. Rep. (venue unverified) | osti.gov/servlets/purl/1213657 | same: pp. 30-37 | open |
- | FrischLesieurBrissaud1974 | JFM 65, 145 | 10.1017/S0022112074001303 | same: abstract | wanted |
- Updates: Krommes2002 (also pp. 131-133, 138-140, 181-188, 197-204); GotohRogalloHerring1992 (p. 139 rechecked).

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Kraichnan 1972 inhomogeneous test-field model (walls, shear, invariant, Langevin-realizable family, one matched number); with MLRA, Gotoh et al. 1988, for no number in box turbulence
difference: D0-D5 together, with exact non-normal linear motion also inside the trio memory (D1b) and no chosen number, was not found, and no clash theorem was found
would_change: Kaneda 1981 or Gotoh, Kaneda & Bekki 1988 showing a process for LRA/MLRA with shear, or a solved number-free inhomogeneous TFM, would move toward N1
```

Parts:
- "Invariance and possible averages exclude each other in pair closures", if claimed: N4 (conflicts with TFM and MLRA as published).
- Exact shear in the trio memory with possible averages, alone: N0/N1 (DIA with random coupling).
- D0, D3, D4 in box turbulence: N0/N1 (MLRA as reported by Gotoh et al.).
- A clash theorem including D1(b): nothing found; not rated above N2 for the item.
