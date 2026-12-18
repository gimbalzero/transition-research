**Prior-art check, Charter 3 (componentwise-lossless robust marginality), stage BEFORE, commit c519564**

**Has it been done?** Not found. I found no paper that applies quadratic-constraint, structured or any other nonlinearity-aware stability test to a turbulent mean flow with an eddy viscosity in the disturbance operator, nor one that uses such a test to set κ or a spreading rate. Every QC/IQC and structured-I/O paper I found differs in one of two ways:
- it uses a laminar base flow: Kalur, Seiler & Hemati 2021; Liu & Gayme 2020 and 2021; Wei & Liu 2025;
- or it uses a turbulent mean with the molecular viscosity in the disturbance operator, the eddy viscosity serving only to build the mean, and it reports gains, not a threshold. This is Mushtaq, Luhar & Hemati 2023 (riblets, Re_τ 180, Reynolds–Tiederman ν_T with c₁, c₂ fitted, read pp. 1–5).

Wei & Liu 2025 say outright that eddy-viscosity enhancement "is not applicable for the transitional regime".

**The parts, in published form:**
- **Total lossless constraint.** Kalur et al. 2021 (read pp. 1–12) use the single constraint xᵀN(x) = 0 with one multiplier, on the 4-mode WKH model. It recovers the global-stability Re_c (20 for the W parameters, 2 for B&T); it is not a componentwise version.
- **Componentwise structure.** Liu & Gayme 2021 impose a componentwise gain structure through the structured singular value μ and small-gain theory. They use no per-component conservation constraint, and they leave the diagonal sub-block refinement open.
- **Sector bounds.** Liu & Gayme 2020 and Wei & Liu 2025 combine total lossless with componentwise sector bounds, in 9-mode models.
- **Per-component multipliers look like component-weighted energy Lyapunov functions** (my reading, not a published statement). Falsaperla, Giacobbe & Mulone 2019 use V = ½(β‖u‖² + ‖v‖² + ‖w‖²) for plane Couette and Poiseuille flow:
  - perturbations that do not depend on x are stable at every Re, against Joseph's 82.6 and Joseph–Carmi's 99.1;
  - perturbations tilted at angle φ are stable below Re_Orr/sin φ, with Re_Orr = 177.22 (Couette) and 175.31 (Poiseuille);
  - the weighted argument works there because ∂p/∂x = 0. With unequal weights the pressure term does not drop out in general.

**Do componentwise constraints tighten energy bounds, and by how much?**
- For the x-independent class: from a finite bound to no bound at all (Falsaperla et al.).
- For general 3-D disturbances: no improvement over the energy method has been demonstrated. Fuentes, Goluskin & Chernyshenko 2022 call their non-quadratic SOS Lyapunov proof for 2-D Couette (Re 252.4 against Orr's 177.2) the first global result to surpass the energy method.
- In upper-bound theory, Kerswell & Soward 1996 added a poloidal power-integral constraint, which 2-D flows cannot satisfy. Busse's momentum-transport bound was "unaltered at lowest order".
- Published fact relevant to the kill test: the energy-critical mode in Couette is the x-independent roll, and free component weights stabilise that class. A step at k_x = 0 alone may therefore give no threshold.

**Nearest relatives and their known failures:**
- **Malkus 1956**: κ within experimental error, but the intercept B is too small (abstract).
- **Malkus 1979**: a smoothness condition on the Reynolds-stress spectrum. Ierley & Malkus 1988 found the observed profiles supercritical in some sense, with wave disturbances lowering their stability by up to a factor of two (abstract).
- **Reynolds & Tiederman 1967**: the profile is stable with a margin of about 25 in Re (from the earlier report).
- **del Álamo & Jiménez 2006; Hwang & Cossu 2010; Pujals et al. 2009**: the eddy-viscosity operator is linearly stable and shows only transient growth.
- **Busse 1970 and Plasting & Kerswell 2003**: the bounds produce no log law with κ; the Couette dissipation bound tends to about 0.0086 (unverified).
- **Bertram 2015**: maximising mean-flow dissipation does not give realistic profiles.
- **Howard 1963**: not checked further.
- **D78 (our own, earlier entry)**: the energy κ_E (0.564/0.624) was not found in the literature.

**Untried:** a multiplier or weighted-energy condition with λ ∈ ℝ³ on an eddy-viscosity operator, solved for marginality to give κ or a free-layer spreading rate. Confidence is medium; the search was not systematic.

**Entry for `reports/turbmom_ops/prior_art.md`:**

> **Charter 3 (scout 12-18), componentwise-lossless robust marginality (BEFORE, 2026-12-18).** N2, medium confidence, shallow (2 read in full). The QC framework is published with a total lossless constraint on laminar bases (Kalur, Seiler & Hemati 2021: recovers the WKH Re_c), as are componentwise gain or sector structure (Liu & Gayme 2020, 2021; Wei & Liu 2025) and structured I/O on a turbulent mean with the molecular viscosity in the disturbance operator (Mushtaq, Luhar & Hemati 2023). Per-component multipliers resemble component-weighted energy functions (our reading): x-independent perturbations are then stable at every Re (Falsaperla, Giacobbe & Mulone 2019), so k_x = 0 may give no threshold. No general 3-D improvement on the energy method was found (Fuentes et al. 2022); in upper-bound theory, an extra poloidal power constraint left Busse's bound unchanged at leading order (Kerswell & Soward 1996). Not found: any such criterion with an eddy viscosity, or κ or a spreading rate obtained from one.

**Papers to register:**
```
| Kalur2021 | Kalur, A., Seiler, P. & Hemati, M. S. (2021). Nonlinear stability analysis of transitional flows using quadratic constraints. Phys. Rev. Fluids 6, 044401 | arXiv:2004.05440 | prior_art (Charter 3): read pp.1-12 | open |
| LiuGayme2020PRE | Liu, C. & Gayme, D. F. (2020). An input-output inspired method for permissible perturbation amplitude of transitional wall-bounded shear flows. Phys. Rev. E 102, 063108 (venue unverified) | https://par.nsf.gov/servlets/purl/10215696 | prior_art (Charter 3): read pp.1-4 | open |
| LiuGayme2021 | Liu, C. & Gayme, D. F. (2021). Structured input-output analysis of transitional wall-bounded flows. J. Fluid Mech. 927, A25 (vol. unverified) | arXiv:2104.00062 | prior_art (Charter 3): read ~70% | open |
| Mushtaq2023riblets | Mushtaq, T., Luhar, M. & Hemati, M. S. (2023). Structured input-output analysis of turbulent flows over riblets. AIAA Aviation, 10.2514/6.2023-3446 | https://dept.aem.umn.edu/people/mhemati/documents/MuLuHeAIAA2023.pdf | prior_art (Charter 3): read pp.1-5 | open |
| Mushtaq2023modal | Mushtaq, T., Bhattacharjee, D., Seiler, P. & Hemati, M. S. (2023). Structured input-output tools for modal analysis (details unverified) | arXiv:2303.10498 | prior_art (Charter 3): not read | open |
| WeiLiu2025 | Wei, Z. & Liu, C. (2025). Nonlinear input-output analysis of transitional shear flows using small-signal finite-gain Lp stability. arXiv:2506.08129 | arXiv:2506.08129 | prior_art (Charter 3): read ~50% | open |
| Falsaperla2019 | Falsaperla, P., Giacobbe, A. & Mulone, G. (2019). Nonlinear stability results for plane Couette and Poiseuille flows. Phys. Rev. E 100, 013113 (venue unverified) | arXiv:1807.07441 | prior_art (Charter 3): read (HTML) | open |
| Falsaperla2021 | Falsaperla, P., Mulone, G. & Perrone, C. (2021). Energy stability of plane Couette and Poiseuille flows and Couette paradox. arXiv:2105.06443 | arXiv:2105.06443 | prior_art (Charter 3): abstract | open |
| Fuentes2022 | Fuentes, F., Goluskin, D. & Chernyshenko, S. (2022). Global stability of fluid flows despite transient growth of energy. Phys. Rev. Lett. 128, 204502 | arXiv:1911.09079 | prior_art (Charter 3): abstract | open |
| KerswellSoward1996 | Kerswell, R. R. & Soward, A. M. (1996). Upper bounds for turbulent Couette flow incorporating the poloidal power constraint. J. Fluid Mech. 328, 161-176 | 10.1017/S0022112096008683 | prior_art (Charter 3): abstract | wanted |
| Bertram2015 | Bertram, J. (2015). Maximum kinetic energy dissipation and the stability of turbulent Poiseuille flow. J. Fluid Mech. 767, 342-363 | 10.1017/jfm.2015.65 | prior_art (Charter 3): abstract | wanted |
```

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 2
nearest: Kalur, Seiler & Hemati 2021 (total lossless QC, laminar base) with Falsaperla, Giacobbe & Mulone 2019 (component-weighted energy)
difference: applies a componentwise multiplier condition to an eddy-viscosity operator as a marginality rule for κ or spreading rate; nearest work not excluded
would_change: a paper applying energy, weighted-energy or QC marginality to an eddy-viscosity mean profile to get κ would lower the rating to N1; reading Malkus 1979 and Ierley & Malkus 1988 in full is the most likely place for it
```

I committed nothing and edited no files. The two PDFs I read are cached outside the repo, at `/root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797572613747-pzx81s.pdf` (Kalur et al. 2021) and `.../webfetch-1797572666126-5ud8be.pdf` (Mushtaq et al. 2023, riblets). Both are open copies and can go to Drive.
