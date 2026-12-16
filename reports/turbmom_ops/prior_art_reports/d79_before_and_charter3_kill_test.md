PRIOR-ART REPORT, stage BEFORE. Items: scout_2026-12-16 Charter 1 (Idea A, planned D79) and Charter 3 kill test (Idea B). Commit 4247ccf. Caveat: I had no shell, so I could not confirm that the working tree is at 4247ccf. I read the scout file, papers.md, novelty.md, and first_principles/PRIORART_*.md. prior_art.md has no earlier check of RNG constants, theory-set two-equation constants or Bae et al.

## Idea A: k-ω constants fixed by canonical limits taken from theory

**Already known?** Mostly yes, in parts.
- **Fixing two-equation constants from canonical limits** (decay sets the destruction ratio, homogeneous shear sets the a₁ and Sk/ε fixed point, the log layer sets the remaining constant through κ² = (β/β* − α)σ√β*) is the textbook method. Sources: Launder & Spalding; Wilcox; Pope §10.4. This is unverified from memory, because I did not open the books. Rubinstein (2011) states it directly: the ε-equation constants "are determined by comparison with numerical or experimental data in self-similar flows, usually self-similar decaying turbulence and homogeneous shear flow".
- **Taking constants from a theory and using κ as the single input that fixes the last one** is the RNG k-ε route. Yakhot, Thangam, Gatski, Orszag & Speziale (ICASE 91-65, 1991; Phys. Fluids A 4, 1992), read pp. 4-15:
  - C_ε1 1.42, C_ε2 1.68 and α_K = α_ε 1.39 come from RNG; C_μ ≈ 0.085; the fixed point is η₀ = 4.38.
  - The one undetermined constant, β = 0.012, "is calibrated by setting the von Karman constant κ to 0.4" through κ² = (C*_ε2 − C_ε1)√C_μ/α_ε (their eq. 44).
  - Homogeneous shear gives λ = 0.142. The model was tested on homogeneous shear and the backstep only, with wall functions using κ 0.4 and B 5. Channel drag was not tested.
  - Yakhot & Orszag (1986) had derived κ = 0.372 directly (abstract level). Smith & Reynolds (1992) found "problems in the dissipation rate derivation" (abstract).
- **"Wilcox's β*/β is the Saffman value" is published in effect.** Baumert (2009), read in full: "Wilcox' model is tuned to m = 6/5 = 1.2, which agrees with … Oberlack's (2002) result for the free decay in the Euler equation". The step from Oberlack's result to Saffman's invariant rests only on a search snippet (unverified).
- **A parameter-free k-ω-type closure exists.** Baumert (2009, 2012) says it is "structurally fully identical" to Wilcox's k-ω and gives κ = (2π)^(-1/2) ≈ 0.399 and decay as t⁻¹. I found no channel-drag test of it.
- **EDQNM homogeneous-shear states are published**: Mons, Cambon & Sagaut 2016; Briard et al. 2016 (abstracts only). I found no work that sets k-ε or k-ω constants equal to an EDQNM shear asymptote. Two works derive two-equation models from spectral closures (Heisenberg-type, not EDQNM): Rubinstein et al. 2004 ("non-standard values" of C_ε1, C_ε2; abstract) and Woodruff & Rubinstein 2006 (not read). Canuto & Dubovikov (1996) claim a shear-flow coefficient with no free parameters (abstract).

**Known criticisms.**
- Rubinstein (2011) says the homogeneous-shear eddy-viscosity coefficient "will be different from that in steady state turbulence" because the spectrum shape differs. He also says each self-similar state "requires a separate analysis".
- Speziale & Bernard (1992) argue that the asymptotic decay is t⁻¹, not 6/5 (abstract).
- Fixing the EDQNM constant to a Kolmogorov constant is standard practice. Using LRA's K_o in its place is the scout's variant.

**What is untried, as far as I found (medium confidence):**
- A homogeneous-shear asymptote from a constant-free EDQNM fixing β/α and β* in k-ω;
- that combined with an invariant-based β*/β;
- a channel or pipe drag test of any fully theory-set two-equation model.

## Idea B: Bae, Lozano-Durán, Bose & Moin 2019 (read in full, arXiv HTML v1)

**Numerical choices.**
- No coefficient is matched to data. The dynamic model (WSIM) is "free from a priori tunable RANS parameters".
- Choices made by the authors:
  - Test-filter ratio Δ_R = (2·1·2)^(1/3) ≈ 1.6. Varying it over 1.4-1.8 changed the error by less than 1%.
  - Test-filter shape is Simpson's rule, one-sided at the wall. A trapezoidal filter raised the error from 2.5% to 32%.
  - Least squares over the off-diagonal tensor components.
  - The slip length is clipped to zero when the SGS wall stress exceeds u_τ². With the AMD model this reverted the wall to no-slip.
  - The SGS model is dynamic Smagorinsky. Its averaging and clipping are not stated in the text I read.
- The static-slip sections did match DNS: optimal slip lengths fitted to DNS wall stress, and boundary-layer slip from White's C_f correlation. WSIM replaces these.

**Accuracy.**
- The channel is driven at constant pressure gradient, so u_τ is imposed and no u_τ error is reported.
- The reported metric is the L2 error E of the mean velocity from the second grid point to 0.2δ:
  - WSIM: about 2-6% for Re_τ < 8000 on grids G0-G2 (Δ/δ = 0.08, 0.05, 0.025);
  - equilibrium wall model (EQWM): about 2-3%;
  - WSIM rises to about 15% at Re_τ ≈ 20 000.
- There is no per-case table, and no number for G0 at Re_τ ≥ 2000 (G0 at 4200 appears only in Figure 13a).
- Boundary layer: C_f within 4% for Re_θ > 6000.

**Verdict on the frozen rule.**
- **Tuning criterion: not killed.**
- **Accuracy criterion: killed.** A 2-6% mean-velocity error is roughly 2-6% in u_τ at fixed bulk velocity (my reading), above the 1.5% threshold.

**Later work.**
- Raje & Duraisamy (JFM 2025, arXiv:2405.15899) state that the slip length depends on Re_τ, grid, SGS model and discretisation.
- Lozano-Durán & Bae (2019, JCP 392) report mean-velocity error scaling as about (Δ/L)¹Re_τ⁰, with the exact wall stress supplied.
- Bae & Lozano-Durán (arXiv:2208.02354) cite the 2019 paper only for code validation.

**Not read in full:**
- Woodruff & Rubinstein 2006, JFM 565, 93 (DOI not verified);
- Canuto & Dubovikov 1996, Phys. Fluids 8, 587 (10.1063/1.868843, unverified);
- Rubinstein, Clark, Livescu & Luo 2004 (public.lanl.gov could not be reached from this session; it must be allowed in the network settings);
- Speziale & Bernard 1992 (ICASE 91-58 on NTRS);
- Clark 1999;
- Oberlack 2002;
- Wilcox 1988 (AIAA J. 26) and Wilcox 2006 (book).

---

### Novelty blocks

**Idea A**
```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Yakhot, Thangam, Gatski, Orszag & Speziale 1991/1992 RNG k-ε (constants from theory, β=0.012 set by κ=0.4); Baumert 2009 (Wilcox's β*/β = 6/5 matches Oberlack's theoretical decay exponent)
difference: homogeneous-shear constants (β/α, β*) taken from a constant-free EDQNM (λ from LRA K_o) inside the k-ω skeleton; log-layer and decay-invariant steps are N0/N1
would_change: a paper setting two-equation constants from an EDQNM/closure homogeneous-shear asymptote (Woodruff & Rubinstein 2006, Clark 1999, Canuto & Dubovikov 1996 II) would lower it to N1
```
The three sources read in full are Baumert 2009, Rubinstein 2011 and Smith 1988; I also read ICASE 91-65 pp. 4-15. Rating by part: the log-layer κ relation is N0; using κ as the one input that fixes the last constant is N1 (RNG); Wilcox's β*/β as the 6/5 value is N1 (Baumert); the EDQNM shear source is N2. Title for novelty.json: "D79 k-omega constants from canonical limits computed by constant-free theory (kappa measured)".

**Idea B**
```
NOVELTY
stage: before
rating: N0
confidence: high
depth: shallow
read_in_full: 1
nearest: Bae, Lozano-Durán, Bose & Moin 2019 JFM 859 dynamic slip wall model (WSIM) with dynamic Smagorinsky
difference: none
would_change: none expected; it is the published method itself
```
Title for novelty.json: "Charter 3 dynamic-SGS LES with dynamic slip wall (kill test)".

### prior_art.md summaries
- **A (D79):** Fixing two-equation constants by decay, homogeneous shear and the log layer is the textbook route. RNG k-ε (Yakhot et al. 1992) already took its constants from theory and set its last constant (β = 0.012) by κ = 0.4. It was tested on homogeneous shear and the backstep, never on channel drag. Baumert (2009) already notes that Wilcox's decay exponent of 6/5 matches Oberlack's theoretical value, and gives a parameter-free k-ω-like closure with κ = 0.399. Rubinstein (2011) warns that the homogeneous-shear coefficients differ from those of other flow classes. Not found: a k-ω whose shear constants come from a constant-free EDQNM. N2, medium confidence.
- **B (Charter 3):** Bae et al. (2019) is the method itself (N0). No constant is fitted. The chosen test filter, Δ_R and clipping are listed above, and the filter shape alone moves the error from 2.5% to 32%. The channel runs at constant pressure gradient. The mean-velocity error is 2-6% for Re_τ < 8000 on all grids and about 15% at Re_τ 20 000, and there is no G0 number at Re_τ ≥ 2000. The tuning criterion does not kill it; the accuracy criterion does (above 1.5%). Raje & Duraisamy (2025) report that the slip length depends on Re_τ, grid, SGS model and discretisation.

### papers.md rows
| YakhotOrszag1986 | Yakhot, V. & Orszag, S. A. (1986). Renormalization group analysis of turbulence. I. Basic theory. J. Sci. Comput. 1, 3-51; also Phys. Rev. Lett. 57, 1722 | 10.1007/BF01061452 ; 10.1103/PhysRevLett.57.1722 | prior_art (D79): abstract only (κ 0.372, C_μ 0.0837) | wanted |
| Yakhot1992 | Yakhot, V., Thangam, S., Gatski, T. B., Orszag, S. A. & Speziale, C. G. (1992). Development of turbulence models for shear flows by a double expansion technique. Phys. Fluids A 4, 1510; ICASE 91-65 (NASA CR-187611) | https://ntrs.nasa.gov/citations/19910021152 | prior_art (D79): pp. 4-15 read (β = 0.012 calibrated to κ = 0.4) | open NTRS (upload) |
| SmithReynolds1992 | Smith, L. M. & Reynolds, W. C. (1992). On the Yakhot-Orszag renormalization group method for deriving turbulence statistics and models. Phys. Fluids A 4, 364 (pages unverified) | 10.1063/1.858310 ; https://ntrs.nasa.gov/citations/19920038609 | prior_art (D79): abstract only | wanted |
| Smith1988CTR | Smith, L. M. (1988). Renormalization group analysis of turbulence. CTR Annual Research Briefs 1988, 29-32 | https://ntrs.nasa.gov/citations/19890013450 | prior_art (D79): read in full | open NTRS (upload) |
| Baumert2009 | Baumert, H. Z. (2009). Primitive turbulence: kinetics, Prandtl's mixing length, and von Kármán's constant. arXiv preprint | https://arxiv.org/abs/0907.0223 | prior_art (D79): read in full | open |
| Baumert2012 | Baumert, H. Z. (2012). Universal equations and constants of turbulent motion. Physica Scripta (volume unverified) | https://arxiv.org/abs/1203.5042 | prior_art (D79): abstract only | open |
| Rubinstein2011 | Rubinstein, R. (2011). 'Non-equilibrium' turbulence and two-equation modeling. TSFP-7, Ottawa | https://ntrs.nasa.gov/citations/20110014260 | prior_art (D79): read in full | open NTRS (upload) |
| WoodruffRubinstein2006 | Woodruff, S. L. & Rubinstein, R. (2006). Multiple-scale perturbation analysis of slowly evolving turbulence. J. Fluid Mech. 565, 93 | doi? | prior_art (D79): not read | wanted |
| Rubinstein2004JT | Rubinstein, R., Clark, T. T., Livescu, D. & Luo, L.-S. (2004). Time-dependent isotropic turbulence. J. Turbul. 5, N11 | https://public.lanl.gov/livescu/frames/Rubinstein_etal_JoT04.pdf | prior_art (D79): search snippet only | wanted |
| SpezialeBernard1992 | Speziale, C. G. & Bernard, P. S. (1992). The energy decay in self-preserving isotropic turbulence revisited. J. Fluid Mech. 241, 645-667; ICASE 91-58 | 10.1017/S0022112092002180 | prior_art (D79): abstract only | wanted |
| CanutoDubovikov1996 | Canuto, V. M. & Dubovikov, M. S. (1996). A dynamical model for turbulence I-III. Phys. Fluids 8, 571-586, 587-598, 599-613 | doi? | prior_art (D79): abstracts only | wanted |
| Oberlack2002 | Oberlack, M. (2002). On the decay exponent of isotropic turbulence. Proc. Appl. Math. Mech. (PAMM) 1, 294-297 | doi? | prior_art (D79): via Baumert 2009 | wanted |
| Bae2019 | Bae, H. J., Lozano-Durán, A., Bose, S. T. & Moin, P. (2019). Dynamic slip wall model for large-eddy simulation. J. Fluid Mech. 859, 400-432 | 10.1017/jfm.2018.838 ; https://arxiv.org/abs/1810.04214 | prior_art (Charter 3 kill test): read in full | open |
| LozanoDuranBae2019 | Lozano-Durán, A. & Bae, H. J. (2019). Error scaling of large-eddy simulation in the outer region of wall-bounded turbulence. J. Comput. Phys. 392, 532-555 | https://arxiv.org/abs/1806.01914 | prior_art (Charter 3): abstract only | open |
| BaeLozanoDuran2022 | Bae, H. J. & Lozano-Durán, A. Numerical and modeling error assessment of large-eddy simulation using direct-numerical-simulation-aided large-eddy simulation (venue unverified) | https://arxiv.org/abs/2208.02354 | prior_art (Charter 3): summary read | open |
| RajeDuraisamy2025 | Raje, P. & Duraisamy, K. (2025). A new dynamic slip approach for wall-modelled large eddy simulations in a consistent discontinuous Galerkin framework. J. Fluid Mech. | https://arxiv.org/abs/2405.15899 | prior_art (Charter 3): search snippet only | open |
