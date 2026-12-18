PRIOR-ART REPORT, stage BEFORE. Item: F-a class-impossibility (κ is not fixed by the exact limits in any constant-coefficient one-point closure). Commit 9e88527. I read the F-a seed, prior_art.md (the D79, D82 and wall-offset entries) and papers.md. I did not re-run the D79 RNG check; I extended it.

**Already known?** Partly.
- **κ as a combination of coefficients is textbook (N0).**
  - k-ε: κ² = (C_ε2 − C_ε1)σ_ε√C_μ. Yakhot et al. 1991/92 write it as their eq. 44 (read).
  - k-ω: κ² = σ√β*(β/β* − α). From memory, unverified.
  - S-A: c_w1 = c_b1/κ² + (1+c_b2)/σ, so κ is an explicit input. Seen in a secondary source (arXiv 2310.09368).
- **"The constants come from experiment" is standard.** Speziale (1991, ARFM p. 124, read) says the standard k-ε constants come "for the most part" from comparisons with equilibrium boundary layers and isotropic decay.
- **Invariance leaves κ free.** Oberlack's Lie-group analysis (1996 CTR brief pp. 183-187 read; JFM 2001) gives u = (a₂/a₁) ln(x₂ + a₃/a₁) + C₂, a log form whose slope a₂/a₁ is a free group parameter.
- **No fundamental basis for κ's value.** Farrell et al. (2016) say the value of κ "does not have a similar fundamental basis" (seen in a search snippet).
- **Not found:** a statement or proof, for the whole class, that near-wall Taylor, rapid distortion, decay, realizability, the two-component limit and invariance together leave the κ combination free.

**RNG, precisely (Yakhot et al. ICASE 91-65 pp. 1-14 read; Speziale 1991 pp. 126-127 read).**
- **Premises.** These are approximate, not exact:
  - Navier-Stokes driven by a Gaussian random force, ⟨ff⟩ ∝ k^(−y), with y = d = 3 chosen to give the Kolmogorov spectrum;
  - an ε-expansion with ε = 7 − y = 4, extrapolated from small ε;
  - the correspondence principle: the forced flow is taken to match flows driven by strain or boundaries;
  - a homogeneity assumption under weak strain;
  - lowest order in the effective Reynolds number.
- **1986 version.** C_μ = 0.0837, C_ε1 = 1.063, C_ε2 = 1.7215, σ_K = σ_ε = 0.7179, all "calculated explicitly by the theory" (Speziale). Putting them into the log-layer identity gives κ ≈ 0.370 (my arithmetic). Yakhot & Orszag report 0.372 (abstract), so RNG's κ is the identity evaluated with spectral-theory constants. That the two numbers are the same calculation is unverified. C_ε1 = 1.063 lies close to the singularity C_ε1 = 1 and gives excessive shear growth (Speziale).
- **1992 version.** C_ε1 = 1.42, C_ε2 = 1.68 and α = 1.39. With these and the R term dropped, κ ≈ 0.23 (my arithmetic). The ε-expansion closure of R "was fruitless". R is therefore postulated, and its one constant β = 0.012 is "calibrated by setting the von Karman constant κ to 0.4". The authors call the constraint κ = O(1) "based on experimental data".
- **Consequence.** RNG does not fix κ from exact limits. It does fix κ ≈ 0.37 from an approximate theory with no fitted number. So the claim must be scoped to "exact limits only", or it is false as worded. Baumert's κ = 1/√(2π) is a second case, resting on the chosen ζ = 1 (prior_art.md, 12-16).

**Known criticisms.**
- Smith & Reynolds 1992 (abstract): errors in the ε-equation derivation.
- Eyink (via the Zhou review, secondary): higher-order nonlinearities are marginal at any ε.
- The ε = 4 extrapolation is questioned.
- Frewer et al. contest Oberlack's derivations (abstract).

**Untried, as far as found (low-medium confidence).** A formal constraint-counting proof over the listed limits for k-ε, k-ω, S-A and RSMs. Sub-points:
- Lumley-type realizability gives inequalities only.
- Rapid distortion fixes rapid pressure-strain coefficients (Crow's 4/15 is used in Yakhot et al.).
- Decay fixes C_ε2 only once a large-scale invariant is chosen (Saffman or Loitsyanski) (from memory).
- In-house D82 S1 already shows, for k-ω, that steady homogeneous shear plus the log layer forces κ = 0.

**Prior_art.md entry (paste):**
**F-a, κ not fixed by exact limits in constant-coefficient one-point closures (BEFORE, 2026-12-18).** N2, low-medium confidence, shallow (1 read in full: Yakhot et al. ICASE 91-65; partial: Speziale 1991, Oberlack 1996 CTR).
- **Published:** the κ-coefficient identities (N0); constants set from experiment (Speziale 1991); invariance leaves the log slope free (Oberlack 1996/2001); "no fundamental basis" for κ (Farrell et al. 2016).
- **RNG:** Y-O 1986 obtains κ 0.372 with no fitted number from approximate premises (random-force correspondence, ε-expansion at ε = 4). It is the log-layer identity with constants from spectral theory. Y-O 1992 calibrates β to κ = 0.4.
- **Scope:** the claim holds only if "exact limits" excludes approximate spectral theories and chosen premises (RNG, Baumert).
- **Not found:** a class proof against the listed limits.

**Papers to register:**
| Oberlack1996CTR | Oberlack, M. (1996). Symmetries in turbulent boundary layer flows. CTR Annual Research Briefs 1996, 183-194 (end page unverified) | https://web.stanford.edu/group/ctr/ResBriefs/1996/oberlack | prior_art (F-a): pp. 183-187 read | open |
| Oberlack2001JFM | Oberlack, M. (2001). A unified approach for symmetries in plane parallel turbulent shear flows. J. Fluid Mech. 427, 299-328 (pages unverified) | doi? | prior_art (F-a): abstract only | wanted |
| FrewerKhujadzeFoysi2014 | Frewer, M., Khujadze, G. & Foysi, H. Is the log-law a first principle result from Lie-group invariance analysis? (comment) | https://arxiv.org/abs/1412.3069 | prior_art (F-a): abstract only | open |
| Zhou2010PhysRep | Zhou, Y. (2010). Renormalization group theory for fluid and plasma turbulence. Phys. Rep. 488, 1-49 | https://www.osti.gov/servlets/purl/1213657 | prior_art (F-a): contents read | open |
| SpalartAllmaras1992 | Spalart, P. R. & Allmaras, S. R. (1992). A one-equation turbulence model for aerodynamic flows. AIAA 92-0439 | doi? | prior_art (F-a): c_w1 relation via arXiv 2310.09368 | wanted |
| Spalart2015PAS | Spalart, P. R. (2015). Philosophies and fallacies in turbulence modeling. Prog. Aerosp. Sci. 74, 1-15 (pages unverified) | doi? | prior_art (F-a): abstract only | wanted |
Update the usage column of existing rows: Yakhot1992 (pp. 1-14 read, F-a); Speziale1991ARFM (pp. 116-127 read, F-a); YakhotOrszag1986 (constants confirmed via Speziale 1991).

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Yakhot & Orszag 1986 / Yakhot et al. 1992 RNG k-ε (κ from the log-layer identity with theory constants; 1992 calibrates β to κ=0.4); Oberlack 1996/2001 (invariance leaves log slope free)
difference: a class-wide proof that the listed exact limits leave the κ combination undetermined; nearest work not excluded
would_change: a text (Pope 2000 ch. 10-11, Durbin & Pettersson Reif, Wilcox 2006 ch. 4, Spalart 2015) stating that the log layer is the only constraint fixing the κ combination would lower it to N1; RNG unscoped makes the claim as worded conflict (N4 against the claim, not the literature)
```
Title for novelty.json: "F-a: κ not fixed by exact limits in constant-coefficient one-point closures".

Files: PDFs cached in /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/ (webfetch-1797574312276-spjqna.pdf ICASE 91-65; webfetch-1797574367890-z67e19.pdf Speziale 1991; webfetch-1797574385235-gjiz26.pdf Oberlack 1996). None committed.
