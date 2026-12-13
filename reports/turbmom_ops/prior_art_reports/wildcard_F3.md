## Prior art: wildcard-F3 (stage BEFORE): only the stress direction is lagged, with a Jaumann derivative and τ_r = c_r/|S|

I could not run git, so I could not read `origin/line/wildcard`. The local `reports/turbmom_ops/lines/wildcard/STATE.md` has no F3 section, so I rated the statement given in the prompt. I did not repeat the a32 and F1/F2 checks in `/home/user/transition-research/reports/turbmom_ops/prior_art.md`.

**Already known?** The idea of "transport the direction only, with τ_r = c/|S| and an algebraic magnitude" was **not found**. Every part of it is published separately:

- **Hamlington & Dahm, AIAA 2007-5573** (read pp. 1-9 and 16-18). This is the closest work.
  - The anisotropy direction is set by an effective strain S̃ = ∫ e^{-(t-τ)/Λ_m}/Λ_m · S(τ) dτ, taken along mean pathlines. This is a Maxwell-type relaxation of S̃ toward S.
  - Closure: uu = (2/3)k I − 2k f(S̃k/ε, β) S̃/|S̃|, with Λ_m = C_Λ k/ε, C_Λ = 0.26, C_μ = 0.09, and f capped for realizability.
  - Their local form is S̃ ≈ S − C_Λ(k/ε) S^∇, where S^∇ is the Jaumann derivative (their eq. 76).
  - They say Sk/ε "could play a role in setting Λ_m", but they still use k/ε.
  - Differences from F3: history also acts on the magnitude, because f depends on S̃. The time scale is k/ε.
  - Tests: impulsive shear (Bardina), periodic shear (Yu & Girimaji), strain–relax–destrain (Chen et al.), shock–turbulence interaction.
- **Revell, Iaccarino & Wu, CTR SP 2006** (read pp. 73-77). Revell et al. 2006 IJHFF and 2011 FTC: abstracts only.
  - The lag variable is C_as = −a_ij S_ij/√(2S_ij S_ij). It is one scalar projection, which mixes magnitude and angle.
  - Transport equation: DC_as/Dt = α1(ε/k)C_as + α1*‖S‖C_as² + (α3 + α3*√(a:a))‖S‖ + α4 S·a·S/‖S‖ + α5 S·a·Ω/‖S‖ − (1/‖S‖)(DS/Dt)(a + 2S C_as/‖S‖) + diffusion.
  - Constants: −0.70, −1.90, 0.267, 0.1625, 0.75, 1.60, σ = 0.2. The equation is derived from SSG and needs an NLEVM for a_ij.
  - Closure: ν_t = k·min(1/ω; 0.31/(‖S‖F2); C_as/‖S‖).
  - Some of its relaxation terms scale with ‖S‖. The paper states that in quasi-2-D flow the alignment is a single scalar.
  - Known limits: it needs special near-wall treatment and is switched off in viscous regions.
- **Lardeau & Billard 2016**, seen through Gajetti et al. 2024 (pp. 104-107 read). The lag variable is φ = −(1/C_μ)(A:S/S̃)(ε/(kS̃)). It is a scalar with a k/ε time scale, a material derivative, and a strain-axis-rotation correction W̃ = W − (S·DS/Dt − DS/Dt·S)/S̃². Closure: ν_t = C_μ φ k T.
- **Olsen & Coakley 2001 lag model** (original not read; quoted in Lillard et al.): a lag of ν_t at rate a0·ω, a0 = 0.35.
- **Lillard et al. 2012, lagRST** (read pp. 1-6 and 33-35).
  - Equation: ∂τ_ij/∂t + ∇·(τ_ij u) = a0 ω(τ_ij,eq − τ_ij), where τ_eq is Boussinesq from k-ω or SST.
  - It lags the whole tensor with a material derivative, a0 = 0.35. A b_ij version is proposed.
  - Failures: mixing-layer spreading about half the measured rate (k-ω base); SST-based separation more than 40% too large; SWTBLI separation about 50% too long.
- **Edeling, Iaccarino & Cinnella, CTR ARB 2016** (pp. 273-278). They lag the anisotropy eigenvalues, not the eigenvectors, at rate a·ε/k with a = 0.35. This is the opposite split to F3. They cite Spalart (2015), who argued that lag is not the cause of the failures and that near-wall anisotropy is.
- **Speziale 1987**, as summarised in Speziale ARFM 1991 (pp. 120-131 read).
  - A quadratic term plus a term in the Oldroyd derivative of S: −4C_E C_μ² (k³/ε²)(S° − ⅓tr S° I), with C_D = C_E = 1.68.
  - This is a first-order history (Rivlin–Ericksen type) term, not a relaxation. The time scale is k/ε.
  - It gives normal-stress anisotropy and duct secondary flows.
- **QCR** (from the TMBWG page): QCR2000 has C_cr1 = 0.3. QCR2013 adds −C_cr2 μ_t√(2S*:S*)δ_ij with C_cr2 = 2.5. QCR2020 has C_cr1' = 0.20, C_cr2' = 1/(3a1), with wall-function multipliers. All are algebraic and have no history.
- **Viscoelastic analogy** (abstracts and secondary sources only):
  - Rivlin 1957: analogy only.
  - Crow 1968: stress tied to the deformation history through a scalar memory function, elastic response under rapid strain.
  - Lumley 1970: one time scale that never reaches equilibrium in homogeneous strain. Pope 1975 found an error in its tensor algebra.
  - Speziale & Xu 1996: relaxation of the stresses toward an EASM.
- **Inagaki & Horimoto, arXiv 2409.08471** (abstract only): a Jaumann derivative inside an ARSM for Taylor–Couette flow.

**The parallel-shear consequence.** A steady Jaumann relaxation keeps a commutator term [Ω, a] with coefficient τ_r. This is the structure of the weak-equilibrium ARSM/EARSM (Gatski & Speziale 1993, already in the register). So "misalignment = f(τ_r|Ω|)" in shear is published in form. In equilibrium shear Sk/ε is roughly constant (Hamlington Fig. 1), so c_r/|S| and C·k/ε differ there only by a constant. The two differ off equilibrium.

**Untried, as far as I can tell (low-medium confidence):**
1. Relaxing only the orientation (angle) while the magnitude stays local.
2. A relaxation time set by mean strain alone, with no k and no ε.
3. Both of these inside a mixing-length (zero-equation) magnitude.

**Unread:** Revell 2006 IJHFF and 2011 FTC full texts, Olsen & Coakley 2001, Hamlington & Dahm 2008 Phys. Fluids, Crow, Lumley, Rivlin, Yoshizawa (TSDIA; nothing checked), Speziale & Xu, Spalart 2015, the Lardeau–Billard original, the Inagaki full text, and the director/eddy-axis models of Kassinos & Reynolds (not searched).

**Sources** (open links where found)
- Hamlington & Dahm 2007, AIAA 2007-5573: https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/64fd0a95-2fb2-46e1-b8b3-e2f570b23b5a/content
- Lillard, Oliver, Olsen, Blaisdell & Lyrintzis 2012, AIAA ASM 50: https://ntrs.nasa.gov/citations/20110024207
- Revell, Iaccarino & Wu 2006, CTR SP 2006, 73-: https://web.stanford.edu/group/ctr/ctrsp06/revell.pdf
- Edeling, Iaccarino & Cinnella 2016, CTR ARB, 273-: https://web.stanford.edu/group/ctr/ResBriefs/2016/Reports/023_Edeling.pdf
- Speziale 1991, Annu. Rev. Fluid Mech. 23, 107-157: https://my.eng.utah.edu/~rstoll/LES/Handouts/Speziale_ARFM91.pdf
- Speziale 1987, JFM 178: doi:10.1017/S0022112087001319
- Lumley 1970, JFM 41, 413-434: doi:10.1017/S0022112070000678
- Rivlin 1957, QAM 15, 212-215: doi:10.1090/qam/91736
- Crow 1968, JFM 33 (pages and DOI unverified)
- QCR forms: https://tmbwg.github.io/turbmodels/spalart.html
- Inagaki & Horimoto 2024: https://arxiv.org/abs/2409.08471
- Speziale & Xu 1996, IJHFF 17, 238-244 (abstract only)

**Papers to register**
```
| HamlingtonDahm2007 | Hamlington, P. E. & Dahm, W. J. A. (2007). A new physically-based fully-realizable nonequilibrium Reynolds stress closure for turbulent flow RANS modeling. AIAA 2007-5573 | https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/64fd0a95-2fb2-46e1-b8b3-e2f570b23b5a/content | prior_art (wildcard-F3): pp. 1-9, 16-18 | open (upload) |
| Lillard2012 | Lillard, R. P., Oliver, A. B., Olsen, M. E., Blaisdell, G. A. & Lyrintzis, A. S. (2012). The lagRST model: a turbulence model for non-equilibrium flows. 50th AIAA ASM (paper no. unverified) | https://ntrs.nasa.gov/citations/20110024207 | prior_art (wildcard-F3): pp. 1-6, 33-35 | open NTRS (upload) |
| RevellIaccarinoWu2006 | Revell, A., Iaccarino, G. & Wu, X. (2006). Advanced RANS modeling of wingtip vortex flows. CTR Proc. Summer Program 2006, 73- | https://web.stanford.edu/group/ctr/ctrsp06/revell.pdf | prior_art (wildcard-F3): pp. 73-77 | open (upload) |
| Edeling2016 | Edeling, W. N., Iaccarino, G. & Cinnella, P. (2016). A return to eddy viscosity model for epistemic UQ in RANS closures. CTR Annual Research Briefs 2016, 273- | https://web.stanford.edu/group/ctr/ResBriefs/2016/Reports/023_Edeling.pdf | prior_art (wildcard-F3): pp. 273-278 | open (upload) |
| Speziale1991ARFM | Speziale, C. G. (1991). Analytical methods for the development of Reynolds-stress closures in turbulence. Annu. Rev. Fluid Mech. 23, 107-157 | https://my.eng.utah.edu/~rstoll/LES/Handouts/Speziale_ARFM91.pdf | prior_art (wildcard-F3): pp. 120-131 | wanted (copy at university course page; check licence) |
| Speziale1987 | Speziale, C. G. (1987). On nonlinear K-l and K-ε models of turbulence. J. Fluid Mech. 178, 459-475 (pages unverified) | https://doi.org/10.1017/S0022112087001319 | prior_art (wildcard-F3): via Speziale 1991 | wanted |
| Lumley1970 | Lumley, J. L. (1970). Toward a turbulent constitutive relation. J. Fluid Mech. 41, 413-434 | https://doi.org/10.1017/S0022112070000678 | prior_art (wildcard-F3): abstract | wanted |
| Crow1968 | Crow, S. C. (1968). Viscoelastic properties of fine-grained incompressible turbulence. J. Fluid Mech. 33 (pages unverified) | doi? | prior_art (wildcard-F3): abstract | wanted |
| Rivlin1957 | Rivlin, R. S. (1957). The relation between the flow of non-Newtonian fluids and turbulent Newtonian fluids. Q. Appl. Math. 15, 212-215 | https://doi.org/10.1090/qam/91736 | prior_art (wildcard-F3): secondary only | wanted |
| InagakiHorimoto2024 | Inagaki, K. & Horimoto, Y. (2024). Covariant algebraic Reynolds stress modelling of curvature effects in high-Reynolds-number Taylor-Couette turbulence. arXiv:2409.08471 | https://arxiv.org/abs/2409.08471 | prior_art (wildcard-F3): abstract | open (upload) |
| SpezialeXu1996 | Speziale, C. G. & Xu, X. H. (1996). Towards the development of second-order closure models for nonequilibrium turbulent flows. Int. J. Heat Fluid Flow 17, 238-244 | doi? | prior_art (wildcard-F3): abstract | wanted |
| Spalart2000QCR | Spalart, P. R. (2000). Strategies for turbulence modelling and simulations. Int. J. Heat Fluid Flow 21, 252-263 | doi? | prior_art (wildcard-F3): via TMBWG | wanted |
| Rumsey2020QCR | Rumsey, C. L., Carlson, J.-R., Pulliam, T. H. & Spalart, P. R. (2020). Improvements to the quadratic constitutive relation based on NASA juncture flow data. AIAA J. 58(10), 4374-4384 | doi? | prior_art (wildcard-F3): via TMBWG | wanted |
```
Rows already in the register: Gajetti2024 (now read pp. 104-107: lag variable φ and its equation), Revell2006, RevellCraftLaurence2011, HamlingtonDahm2008, LardeauBillard2016, OlsenCoakley2001.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Hamlington & Dahm 2007 AIAA 2007-5573 / 2008 PoF (exponential-memory effective strain sets anisotropy direction; Jaumann local form; Lambda_m = 0.26 k/eps)
difference: orientation-only relaxation with tau_r = c_r/|S| and a separate mixing-length magnitude not found; nearest work not excluded
would_change: Hamlington-Dahm 2008 full text or Revell thesis showing an angle-only lag or a strain-only time scale -> N1; an EARSM equivalence of the parallel-shear state -> that component N1
```

The rating covers the central claim: lag the angle only, with a strain-based time and a local magnitude. The other parts:
- A Jaumann/co-rotational relaxation of the anisotropy toward an equilibrium state is published (Hamlington & Dahm's Jaumann expansion; lagRST with a material derivative). N1.
- Misalignment in parallel shear set by τ·|Ω| has the form of weak-equilibrium ARSM/EARSM. N1, from memory, unverified for this exact form.
- The QCR-type a_eq is N0.

No source was read in full; I read the model sections of five primary sources. That is why the depth is shallow and the rating is capped at N2.