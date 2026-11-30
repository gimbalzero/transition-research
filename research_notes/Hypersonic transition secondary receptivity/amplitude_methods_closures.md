# Amplitude-based transition methods, breakdown criteria, and computational routes to secondary receptivity in hypersonic boundary layers

Scope note: these notes cover (1) amplitude methods and where empirical inputs enter, (2) nonlinear input-output / harmonic-resolvent methods, (3) secondary instability of saturated Mack-mode states and cost, (4) definitions of transition onset, (5) ML surrogates. A "draft review" file was not found on disk (the project folder contained only empty reports/ and research_notes/ folders), so the flags in section "Verification flags" check the attributions as they were given in the research brief.

## 1. Amplitude methods (Mack, Marineau, Balakumar & Chou, Fedorov/Tumin receptivity, Crouch, Herbert): thresholds and where empirics enter

### Takeaway
Hypersonic amplitude methods work as A_T = C_R · A_freestream(f) · e^N, and transition is declared when A reaches a breakdown threshold. Three inputs are empirical or set case by case: the freestream disturbance spectrum, the receptivity coefficient C_R, and the breakdown amplitude A_T. Linear PSE predicts measured second-mode growth well, to within about ±0.5 in N. The "threshold" is not universal. On sharp cones, saturation amplitudes are a fairly stable 20–30% of edge pressure when Me > ~5.8, but they fall to ~11% at Me ≈ 5.3 and to a few percent below that. Initial amplitudes, and so N_T, change with unit Reynolds number and tunnel size.

### Cited Findings
**Mack's amplitude method and Marineau's wind-tunnel methodology**
- Marineau's wind-tunnel prediction methodology is "based on Mack's amplitude method" (Mack 1977, NASA-CP-153203, "Transition and Laminar Instability"). It uses "linear stability computations, tunnel noise measurement, and experimentally determined correlations for the second-mode breakdown amplitudes and receptivity coefficients to predict the start of BLT" — [Marineau et al., "Compilation and Analysis of Second-Mode Amplitudes on Sharp Cones in Hypersonic Wind Tunnels," SAND2017-13093C / AIAA SciTech 2018 (NATO AVT-240)](https://www.osti.gov/servlets/purl/1485024). The original methodology paper is E. C. Marineau, "Prediction Methodology for Second-Mode-Dominated Boundary-Layer Transition in Wind Tunnels," AIAA J. 55(2):484–499, 2017 — [doi:10.2514/1.J055061](https://arc.aiaa.org/doi/10.2514/1.J055061). The journal version of the compilation is "Analysis of Second-Mode Amplitudes on Sharp Cones in Hypersonic Wind Tunnels," J. Spacecraft Rockets 56(2), 2019 — [doi:10.2514/1.A34286](https://arc.aiaa.org/doi/10.2514/1.A34286). Its volume and pages come from search listings; I did not read the full text.
- Model equations in the compilation: A = A0·e^N; A0 = C_R·Γ0, where Γ0 is the freestream noise amplitude integrated over the second-mode bandwidth Δf = w·f0. The noise PSD is taken as a power law, φ ∝ f^-m with m ≈ 3.5, and the nozzle-wall turbulent boundary-layer thickness scales as δn/Ln ~ (Re/m·Ln)^-1/5. Together these give A0 ~ (Re/m·Ln)^-1 — [Marineau et al. 2017/2018](https://www.osti.gov/servlets/purl/1485024).
- Dataset: 11 tunnels at Mach 5–14, Re/m from 1.5 to 16×10^6 /m, Tw/T0 from 0.1 to 0.8. Measured and PSE N-factors agree within ±0.5, except within ±1 for one condition — [same](https://www.osti.gov/servlets/purl/1485024).
- **Breakdown amplitudes (A = p'rms / p_edge)**: Amax = 27.8% ± 1.8% at Me ≈ 10, 26.3% ± 4.1% at Me ≈ 8, 23.6% ± 4.5% for Me 6–7, and 11% ± 1.8% at Me ≈ 5.3. Amax drops sharply below Me ≈ 5.8, and HWT-5 at Me ≈ 4.5 gave only a few percent. Amax occurs "slightly downstream" of the start of transition, which was taken at the heat-transfer minimum — [same](https://www.osti.gov/servlets/purl/1485024).
- A Fedorov & Kozlov compilation (AIAA 2011-3925) shows a linear relation between Me and maximum amplitude: ~6% at Me ≈ 4.6 and ~24% at Me ≈ 6.8 — cited in [Marineau et al.](https://www.osti.gov/servlets/purl/1485024).
- Tunnel noise lowers Amax: quiet BAM6QT values exceed noisy values at similar Me. Under quiet flow, BAM6QT amplitudes are ~450× smaller than under noisy flow. The smaller HWT-14 gives amplitudes 3–5× larger than Tunnel 9 at comparable Re/m. VKI amplitudes are ~5× larger than Tunnel 9 — [same](https://www.osti.gov/servlets/purl/1485024).
- Correlated vs. measured amplitudes: the standard error is ~25% for amplitudes between 4% and saturation. Because growth is exponential, the authors expect ~10% error in N_T or S_T — [same](https://www.osti.gov/servlets/purl/1485024).
- N_T rises with Re/m within a single tunnel, because A0 ∝ (Re/m)^-1. This is the main reason a fixed N_T fails even inside one facility — [same](https://www.osti.gov/servlets/purl/1485024).
- The authors flag a measurement caveat: Amax falls with Re/m at Mach 10, possibly a sensor artifact. The PCB-132 sensing area spatially averages short wavelengths, and its upper bandwidth limit is uncertain — [same](https://www.osti.gov/servlets/purl/1485024).

**Balakumar & Chou (NASA LaRC)**
- P. Balakumar & A. Chou, "Transition Prediction in Hypersonic Boundary Layers Using Receptivity and Freestream Spectra," AIAA J. 56(1):193–208 (online Sept 2017, issue Jan 2018) — [doi:10.2514/1.J056040; open text at PMC8051174](https://pmc.ncbi.nlm.nih.gov/articles/PMC8051174/).
- Method: the measured Tunnel 9 freestream pressure spectrum (high-frequency shape f^-3.5) is split into narrow bins. Each bin becomes a slow acoustic wave imposed at the outer boundary of a 2D axisymmetric Navier-Stokes simulation (WENO/TVD) of a 7° cone at Mach 10. Transition is declared where wall p_rms/P_s reaches a **threshold of 0.10 or 0.20** — [PMC8051174](https://pmc.ncbi.nlm.nih.gov/articles/PMC8051174/).
- Receptivity coefficients from the DNS (wall pressure at the neutral point / freestream acoustic pressure): ~3.75–4.5 for sharp cones, rising slightly with Re/m; ~1.2–1.5 for blunt cones, about 3× lower — [same](https://pmc.ncbi.nlm.nih.gov/articles/PMC8051174/).
- Predicted vs. measured onset in cm (thresholds 0.10/0.20 vs. measured): sharp cones 60/76 vs 84, 28/36 vs 36, and 17/21 vs 25. Blunt cones 92/96 vs 68 and 90/93 vs 68, a late prediction of roughly 20–30%. The paper's text says sharp-cone predictions are "within 10%", but its own table does not support this for every case. The paper also contradicts itself on whether computed wall p_rms is twice or half the measured value — [same](https://pmc.ncbi.nlm.nih.gov/articles/PMC8051174/).
- The thresholds were taken from experiment, not derived from physics. The simulations used only 2D planar acoustic waves at zero incidence — [same](https://pmc.ncbi.nlm.nih.gov/articles/PMC8051174/).

**Fedorov / Tumin receptivity theory**
- A. V. Fedorov, "Receptivity of a high-speed boundary layer to acoustic disturbances," JFM 491:101–129 (2003). It combines leading-edge receptivity with the multiple-modes method and agrees with the Mach 6 experiments of Maslov et al. — [doi:10.1017/S0022112003005263](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/receptivity-of-a-highspeed-boundary-layer-to-acoustic-disturbances/6A4BC581BD42A382A439F3C7CEBE14CC). A secondary source quotes a wall-pressure-based receptivity coefficient of ~0.5 near the neutral point; I did not verify this in the primary text — [search listing, AIAA J. 10.2514/1.J056145](https://arc.aiaa.org/doi/10.2514/1.J056145).
- Review: A. Fedorov, "Transition and Stability of High-Speed Boundary Layers," Annu. Rev. Fluid Mech. 43:79–95 (2011) — [doi:10.1146/annurev-fluid-122109-160750](https://www.annualreviews.org/content/journals/10.1146/annurev-fluid-122109-160750). Companion paper: Fedorov & Tumin, "High-speed boundary-layer instability: old terminology and a new framework," AIAA J. 2011 (per citing papers).
- Zhong & Wang, "Direct Numerical Simulation on the Receptivity, Instability, and Transition of Hypersonic Boundary Layers," Annu. Rev. Fluid Mech. 44:527–561 (2012) — [doi:10.1146/annurev-fluid-120710-101208](https://www.annualreviews.org/doi/10.1146/annurev-fluid-120710-101208).

**Crouch variable-N and Herbert**
- Crouch's variable-N / amplitude approach combines receptivity, linear growth and an amplitude correlation. Secondary sources quote the correlation N_TS = −8.43 − 2.4 ln(Tu). Mack's N_crit = 7.6 corresponds to Tu = 0.125%. The receptivity correlations were fitted to experiment — [search summary of Crouch & Ng, "Variable N-Factor Method for Transition Prediction in Three-Dimensional Boundary Layers"](https://www.semanticscholar.org/paper/Variable-N-Factor-Method-for-Transition-Prediction-Crouch-Ng/d722f4b5823a12d8811b8f20581f16b92bc1704b). This is a low-speed method; I found no hypersonic calibration of it.
- T. Herbert, "Secondary Instability of Boundary Layers," Annu. Rev. Fluid Mech. 20:487–526 (1988) — [doi:10.1146/annurev.fl.20.010188.002415](https://www.annualreviews.org/content/journals/10.1146/annurev.fl.20.010188.002415). It is the foundational Floquet framework: fundamental (K), subharmonic (H) and detuned modes.

**DNS anchor for the breakdown amplitude**
- Schuabb, Duan, Casper, Wagnild, Choudhari & Paredes, "Hypersonic boundary-layer transition over a circular cone in a Mach 8 digital wind tunnel," JFM 1017, A33 (2025) — [doi:10.1017/jfm.2025.369](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/hypersonic-boundarylayer-transition-over-a-circular-cone-in-a-mach-8-digital-wind-tunnel/CE1CAA5174C271E43F1B80E8664926CA). The DNS includes the nozzle-radiated noise, with pre-shock p'rms/p∞ ≈ 0.04. Its predicted second-mode breakdown amplitude "is consistent with sharp-cone data from several conventional tunnels." Most amplification of freestream disturbances happens across the shock. N ≈ 7.0–7.6 at the breakdown region. The DNS split the domain into 5 overlapping streamwise boxes; the grid sizes are in Table 2, which I could not access.
- Paredes, Choudhari & Li, "Mechanism for frustum transition over blunt cones at hypersonic speeds," JFM 894, A22 (2020) — [doi:10.1017/jfm.2020.261](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/mechanism-for-frustum-transition-over-blunt-cones-at-hypersonic-speeds/11B5BB8ABE3E6C4B58F6ED559C7BE69E). NPSE and DNS reproduce the measured transition location on the AFRL Mach-6 blunt cone when the initial amplitude of an oblique non-modal pair is ~0.15% of U∞. This is a case-specific calibrated amplitude, not a universal value.

### Inferences
- Where empiricism enters:
  - (i) The freestream spectrum is measured, or modeled as f^-3.5. In flight it is essentially unknown.
  - (ii) C_R comes from DNS, from theory (Fedorov), or is backed out from data. It differs by ~3× between sharp and blunt cones.
  - (iii) A_T is set to 10–20% of p_surface (Balakumar & Chou) or to the saturation amplitude Amax(Me) (Marineau). Both values come from the same family of wind-tunnel PCB data.
  - (iv) The heat-flux "onset" definition chooses which point counts as transition (section 4).
- The fairly constant Amax(Me) for Me > 5.8 is the strongest empirical support for an amplitude threshold. It is still a *saturation* amplitude, measured at or after onset, not a criterion derived from breakdown physics. Below Me ≈ 5.8, and on blunt cones where non-modal or entropy-layer paths act, it breaks down.
- A physics-based replacement for A_T would come from secondary instability: the primary amplitude at which secondary N-factors (computed on the NPSE-saturated state) reach a critical value. Li et al. (section 3) proposed exactly this.

### Gaps
- I could not access the full text of Marineau 2017 (AIAA J.) for its explicit A_T and C_R correlation coefficients.
- I found no published threshold variability for flight (HIFiRE-1/5, BOLT). All Amax statistics are from wind tunnels.
- I did not verify primary values of Fedorov/Tumin receptivity coefficients for hypersonic cones beyond the ~0.5 figure from a secondary source.

## 2. Nonlinear input-output / harmonic resolvent: can it compute energy transfer into secondary modes?

### Takeaway
Yes. Harmonic-balance nonlinear input-output analysis (Rigas, Sipp & Colonius 2021) and harmonic resolvent analysis (Padovan, Otto & Rowley 2020) compute triadic energy transfer explicitly. They have recovered K/H-type secondary routes and early breakdown in incompressible flat-plate boundary layers. However, I found no published hypersonic (Mack-mode) application of fully nonlinear harmonic-balance input-output analysis. The hypersonic input-output work (Kamal et al.; Cook & Nichols) is linear receptivity analysis.

### Cited Findings
- **Rigas, Sipp & Colonius**, "Nonlinear input/output analysis: application to boundary layer transition," JFM 911, A15 (2021) — [doi:10.1017/jfm.2020.982 (Caltech record)](https://authors.library.caltech.edu/records/tjqwh-gvh20). Some citing papers give the article number as A13, but the Caltech record says A15.
  - It extends resolvent analysis to triadic interactions by harmonic balance over a finite set of frequencies and spanwise wavenumbers, with gradient ascent on the forcing to maximize drag.
  - It recovers K-type and H-type scenarios: oblique and planar TS waves, streaks, and breakdown.
  - "Nonlinearity redistributes energy between linear mechanisms and higher harmonics." With few harmonics it reaches early turbulence, with hairpins and quasi-streamwise vortices.
  - It does not report thresholds or cost.
- Later work describes this as the harmonic-balanced Navier-Stokes (HBNS) formulation, and says it covers transition "up to before the skin friction maximum" — [search summary citing Lin & Schmidt, JFM 1033 R4 (2026)](https://arxiv.org/abs/2510.27046).
- **Harmonic resolvent**: Padovan, Otto & Rowley, JFM (2020). It linearizes about a time-periodic base flow; its singular vectors give cross-frequency amplification — [Cambridge listing](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/analysis-of-amplification-mechanisms-and-crossfrequency-interactions-in-nonlinear-flows-via-the-harmonic-resolvent/49CEFC0FDF1E6F395E4CD97001832B5F). An efficient time-stepping version is Farghadan et al. / Towne et al., "Efficient harmonic resolvent analysis via time stepping," TCFD (2024) — [doi:10.1007/s00162-024-00694-1](https://link.springer.com/article/10.1007/s00162-024-00694-1). A compressible application, to cavity cross-frequency interactions — [arXiv:2406.07705](https://arxiv.org/pdf/2406.07705).
- **Mach-6 energy-transfer decomposition (preprint)**: Li, Chen, Wen & Guo, "Nonlinear dynamics involving multiple modes in high-speed transitional boundary layer," arXiv:2603.16079 (Mar 2026), not peer reviewed — [arXiv](https://arxiv.org/abs/2603.16079).
  - Method: a resolvent-based input-output decomposition with nonlinear forcing that quantifies energy transfer among modes and identifies the leading triadic forcing for each higher-order mode.
  - Findings: above a threshold amplitude, second-mode saturation and secondary growth of the first mode appear. Secondary/tertiary interplay begins "earlier than traditional secondary instability analysis would predict."
- **NOWNS (nonlinear one-way Navier-Stokes)**: Sleeman, Lakebrink & Colonius, AIAA J. (2025) — [doi:10.2514/1.J064909; arXiv:2409.17274](https://arxiv.org/abs/2409.17274). Conference version AIAA 2024-3530.
  - Validation: Blasius 2D/3D disturbances against NPSE and DNS. It converges at stronger nonlinearity than NPSE, and it handles an oblique-breakdown case where NPSE failed.
  - Cost: cheaper than global solvers and more expensive than PSE, with no quantitative figures given. No hypersonic NOWNS application was found.
- **Linear hypersonic input-output (receptivity, not nonlinear)**:
  - Kamal, Rigas, Lakebrink & Colonius, OWNS input/output of a Mach-6 cooled-wall boundary layer, AIAA 2022-3556 — [doi:10.2514/6.2022-3556](https://arc.aiaa.org/doi/10.2514/6.2022-3556).
  - Kamal, Lakebrink & Colonius, "Global receptivity analysis: physically realizable input–output analysis," JFM 956, R5 (2023). It restricts forcing to realizable freestream plane waves via a scattering formalism — [doi:10.1017/jfm.2023.48](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/global-receptivity-analysis-physically-realizable-inputoutput-analysis/844B1C5D9B4398885936B791965634D8).
  - Kamal et al., "Optimal Receptivity of Hypersonic Boundary Layers with Wall-Cooling," AIAA 2025-1336 — [doi:10.2514/6.2025-1336](https://doi.org/10.2514/6.2025-1336).
  - Towne, Rigas, Kamal, Pickering & Colonius, "Efficient global resolvent analysis via the one-way Navier–Stokes equations," JFM (2022) — [Cambridge](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/efficient-global-resolvent-analysis-via-the-oneway-navierstokes-equations/279B603FEEB9A10F3C463221A86D03D4).
- **Hierarchical input-output (H-IO)** is by **Cook & Nichols**, "Three-dimensional receptivity of hypersonic sharp and blunt cones to free-stream planar waves using hierarchical input-output analysis," Phys. Rev. Fluids 9, 063901 (2024) — [doi:10.1103/PhysRevFluids.9.063901; arXiv:2306.03248](https://arxiv.org/abs/2306.03248).
  - It is *linear*. It builds on Kamal et al.'s realizable forcing and solves the 3D problem "at a fraction of the cost" of inverting the full 3D resolvent.
  - On the Mach 5.8 sharp cone, the optimal slow-acoustic incidence is ~10°. On blunt cones it finds an oblique first mode (10 kHz) and an entropy-layer mechanism (40/70 kHz).
- **Stochastic receptivity**:
  - Ran, Zare, Hack & Jovanović, "Stochastic receptivity analysis of boundary layer flow," Phys. Rev. Fluids (2019), incompressible — [arXiv:1807.07759](https://arxiv.org/abs/1807.07759).
  - The compressible (supersonic, adiabatic) extension is by **Alizard, Gibis, Selent, Rist & Wenzel**, Phys. Rev. Fluids 7, 073902 (2022). Temperature fluctuations play an active role in amplifying oblique patterns — [doi:10.1103/PhysRevFluids.7.073902](https://journals.aps.org/prfluids/abstract/10.1103/PhysRevFluids.7.073902).
- **Structured input-output (energy-conserving nonlinearity)**: Frank-Sapir & Gluzman (Technion), AIAA 2025-2195. In plane Poiseuille and Blasius flow, linear mechanisms supply amplification, while nonlinear terms conserve energy and redistribute it among oblique modes at higher Re — [doi:10.2514/6.2025-2195](https://arc.aiaa.org/doi/10.2514/6.2025-2195). See also the compressible structured I/O framework, [arXiv:2407.14986](https://arxiv.org/pdf/2407.14986).
- Blanco, Hanifi, Henningson & Cavalieri, JFM 979, A31 (2024). LES-based input-output treats the nonlinear terms as forcing and separates linear (inflow) from nonlinear (triadic volumetric) receptivity pathways, for free-stream turbulence at low speed — [arXiv:2402.10306](https://arxiv.org/abs/2402.10306).

### Inferences
- For "secondary receptivity" (how strongly a saturated Mack wave plus background noise forces the 3D secondary modes), the most direct tools are:
  - (a) harmonic-balance/HBNS in the Rigas et al. style, with a 2D/axisymmetric Mack fundamental plus a few harmonics and oblique (1, ±n) modes;
  - (b) the harmonic resolvent about the NPSE/DNS Mack-saturated periodic state. Its cross-frequency gains are, in effect, a forced-response generalization of Floquet analysis.
  
  Neither has been demonstrated for hypersonic Mack-mode breakdown in the sources I found. That gap is a research opportunity.
- Resolvent-based triadic-forcing diagnostics in the arXiv:2603.16079 style can be applied as post-processing of a short DNS window. This is the lowest-risk way to measure energy transfer into secondary modes.

### Gaps
- I found no published cost figures (DOF counts, memory, wall time) for HBNS on compressible boundary layers.
- I could not confirm a 2024 "Kamal et al. hierarchical input-output" paper (see Verification flags).

## 3. Secondary instability of Mack-mode-saturated states (Floquet/BiGlobal, NPSE+SIT, DNS): findings and cost

### Takeaway
The established route for a small team is NPSE (or a short DNS) for the 2D/axisymmetric Mack wave and its harmonics, followed by a planar Floquet (2D partial-differential eigenvalue) secondary-instability analysis with Gaster conversion. This was demonstrated by Li, Choudhari, Chang & White (2012). Fundamental resonance usually dominates once primary amplitudes are large, about u'rms ≳ 1–10% of U∞. Subharmonic modes dominate at small amplitude. DNS (Hader & Fasel 2019; Schuabb et al. 2025) confirms fundamental breakdown on cones. I found no explicit cost numbers in the sources I could access.

### Cited Findings
- **Li, Choudhari, Chang & White, "Secondary Instability of Second Mode Disturbances in Hypersonic Boundary Layers,"** NATO RTO-MP-AVT-200 (2012), NASA NTRS 20120010339 — [PDF](https://ntrs.nasa.gov/api/citations/20120010339/downloads/20120010339.pdf).
  - Method: the base state is the NPSE (LASTRAC) solution including all dominant harmonics and the mean-flow distortion. A planar PDE-based eigenvalue solver (from Li & Choudhari's crossflow secondary instability work, TCFD 25:65–84, 2011) gives temporal eigenvalues, which are converted to spatial ones by Gaster's transformation. Spot checks against spatial solutions were satisfactory.
  - Purdue Mach-6 compression cone at 300 kHz: the primary peaks at ~15% of U∞ and then decays rapidly, with the upper neutral branch moving upstream as amplitude grows.
  - With Ainit = 1e-5, the fundamental secondary reaches N ≈ 13.5 at azimuthal wavenumber n ≈ 60, and the subharmonic ≈ 11. The peak fundamental growth rate is ~2× the primary's peak.
  - Near the subharmonic neutral point, the primary u'rms is ≈ 1.1%.
  - Primary growth over one wavelength is under 10%, which supports freezing the primary for Floquet analysis.
  - NPSE with an inserted subharmonic agrees with linear SIT until the secondary overtakes the primary near x = 0.42 m. Wall shear rises at x ≈ 0.40–0.44 m depending on the secondary's initial amplitude.
  - HIFiRE-1 flight case: DNS of a 475 kHz mode (N_lin = 18.3) shows peak amplitude near x = 0.85 m; at x = 0.846 m the primary u'rms is 7.8%. The subharmonic S1 dominates locally there.
  - The authors propose secondary-mode N-factors as "a more robust harbinger of the onset of transition" than primary N-factors. This is a physics-based candidate transition functional.
- Ng & Erlebacher, Phys. Fluids A 4(4):710 (1992), and El-Hady, AIAA J. 29(5) (1991) / Phys. Fluids A 4 (1992): the earliest compressible secondary instability work, using a linear primary eigenfunction only — cited in [Li et al. 2012](https://ntrs.nasa.gov/api/citations/20120010339/downloads/20120010339.pdf).
- **Hader & Fasel**, "Direct numerical simulations of hypersonic boundary-layer transition for a flared cone: fundamental breakdown," JFM 869:341–384 (2019) — [doi:10.1017/jfm.2019.202](https://www.researchgate.net/publication/332657615_Direct_numerical_simulations_of_hypersonic_boundary-layer_transition_for_a_flared_cone_fundamental_breakdown). Fundamental resonance, an axisymmetric second mode plus an oblique pair at the same frequency, produces the hot streaks seen in BAM6QT. Follow-up control work: JFM 991, R3 (2024), blowing/suction strips.
- **Asymptotic theory of fundamental resonance**: Song, Dong & Zhao, arXiv:2312.03247 (2023). Fundamental resonance is a triad of a planar fundamental, an oblique mode at the same frequency, and a streak, closed by a viscous wall layer. It was validated against NPSE and SIT — [arXiv](https://arxiv.org/abs/2312.03247). A 2024 published version appears in an IMECH repository listing, but I did not confirm the venue.
- Wall-cooling SIT at Mach 6 (Phys. Fluids 34, 044105, 2022): "the fundamental resonance always dominates the secondary instability when the primary amplitude of Mack mode disturbances is large, resulting in steady streaky structures." I did not confirm the authors — [search summary](https://pubs.aip.org/aip/pof/article-abstract/34/4/044105/2845020/Wall-cooling-effects-on-secondary-instabilities-of).
- Global/BiGlobal fundamental resonance on a yawed cone, Phys. Rev. Fluids 8, 033903 (2023). Fundamental resonance occurs before combination resonance — [APS](https://journals.aps.org/prfluids/abstract/10.1103/PhysRevFluids.8.033903).
- Li, Choudhari & Paredes have applied spatial BiGlobal/Floquet analysis to saturated crossflow and streak states on Mach-6 cones. Depending on vortex amplitude, the high-frequency secondaries are either modified Mack modes or genuine secondary instabilities. Non-parallel effects are strongly destabilizing — [NTRS 20200009466](https://ntrs.nasa.gov/api/citations/20200009466/downloads/20200009466.pdf).

### Inferences
- **Cost estimates** (my estimates; the sources give none):
  - Planar Floquet SIT on an NPSE base state has roughly 5 variables × N_y (~100–200) × N_harmonics (~10–30) ≈ 5×10^3–3×10^4 complex unknowns per (n, ε) problem. With sparse shift-invert Arnoldi this takes seconds to minutes on a workstation. A full sweep (many stations × ~10–20 azimuthal wavenumbers × 2–3 detunings) is hours to a day on a single node.
  - NPSE for a 2D primary costs minutes per run.
  - DNS that resolves breakdown is the opposite extreme. Schuabb et al. needed 5 streamwise boxes and reduced azimuthal resolution near the pole.
  - A "short DNS window" (a few Mack wavelengths, spanwise-periodic, inflow taken from NPSE) is intermediate: likely 10^7–10^8 points and 10^4–10^5 core-hours. This is an estimate, not sourced.
- The key physical fact for transition functionals: the primary amplitude at which secondary instability takes over is roughly 1–10% u'rms in the cases above, and it depends on case, frequency and wall cooling. The secondary-mode growth depends on the frozen primary's amplitude and on the seed amplitude of the secondary mode, the "secondary receptivity." The second input is essentially unconstrained in current methods. Li et al. note that stationary vorticity can directly seed fundamental modes, so receptivity can decide between fundamental and subharmonic routes.

### Gaps
- I found no published cost or DOF tables for hypersonic Floquet/BiGlobal SIT or for HBNS.
- I could not identify the "Chen/Zhong" and "Ma/Zhong" secondary instability papers the brief mentions (see flags). Chen, Zhu & Lee's JFM paper "Interactions between second mode and low-frequency waves in a hypersonic boundary layer" (NPSE plus Floquet) is a possible match for "Chen" — [Semantic Scholar](https://www.semanticscholar.org/paper/Interactions-between-second-mode-and-low-frequency-Chen-Zhu/a7633842b713e17ee310cc641007a593a1542a12).

## 4. Definitions of transition onset and their sensitivity

### Takeaway
"Onset" is defined in several inconsistent ways: the heat-flux/Stanton minimum, the first gauge clearly above the laminar correlation, the intersection of laminar and transitional fits, a rise in intermittency from zero, or a sharp rise in mean wall shear in computations. Saturation amplitude (Amax) sits slightly downstream of the heat-flux-minimum onset. The choice of definition therefore shifts calibrated thresholds by a fraction of the transition length.

### Cited Findings
- Tunnel 9 and AVT-240: start of transition taken at the location of minimum heat transfer, with Amax "slightly downstream of R_T" — [Marineau et al.](https://www.osti.gov/servlets/purl/1485024).
- Other definitions found in hypersonic literature, from search summaries of the original papers:
  - The minimum-heat-transfer location (VKI cone studies) — [Grossir et al. via ResearchGate](https://www.researchgate.net/publication/281546489_Flow_characterization_and_boundary_layer_transition_studies_in_VKI_hypersonic_facilities).
  - The most upstream gauge "significantly above the laminar Eckert correlation" (68% confidence) — [Phys. Fluids 36, 034102 (2024)](https://pubs.aip.org/aip/pof/article/36/3/034102/3268267/Displacement-of-hypersonic-boundary-layer).
  - The intersection of laminar and transitional lines (Mach 5 blunt plate) — [JFM 1005, A5 (2025), arXiv:2407.21629](https://arxiv.org/pdf/2407.21629).
  - Intermittency from heat flux exceeding the laminar prediction by more than 40%, with onset where intermittency departs from zero — [Jewell et al., Caltech T5](https://shepherd.caltech.edu/EDL/publications/reprints/jewell_issw28.pdf).
  - Heat flux combined with schlieren-derived intermittency, used because thermocouples were sparse — [Sci. Rep. 2025](https://www.nature.com/articles/s41598-025-22323-5).
  - The heat-flux maximum is generally taken as the end of transition.
- Computations: Li et al. use the sharp rise of mean wall shear as an onset indicator, while noting it "does not necessarily indicate the onset of transition, but certainly signifies the onset of strongly nonlinear behavior" — [NTRS 20120010339](https://ntrs.nasa.gov/api/citations/20120010339/downloads/20120010339.pdf).
- DNS shows Stanton and skin-friction overshoot in the breakdown region exceeding van Driest II turbulent levels — [Schuabb et al. 2025](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/hypersonic-boundarylayer-transition-over-a-circular-cone-in-a-mach-8-digital-wind-tunnel/CE1CAA5174C271E43F1B80E8664926CA). Peak heating location is therefore not a turbulent-correlation point.

### Inferences
- With a growth rate dN/dR ≈ 0.003–0.0055 (Marineau Fig. 4), a shift of ΔR ≈ 100–200 between "minimum Stanton" and "first gauge above laminar" changes the inferred N_T by ~0.3–1. This is comparable to the ±0.5 PSE-versus-measurement agreement, so the onset definition is a first-order uncertainty in any calibrated threshold.
- Physics-based candidate functionals, in order of increasing fidelity:
  - (a) Amax(Me) saturation amplitude;
  - (b) the primary amplitude at which secondary N reaches a critical value (Li et al.);
  - (c) the location where secondary energy reaches the primary energy (NPSE crossover, ~x = 0.42 m in Li et al.);
  - (d) a wall-shear or Stanton rise in NPSE/NOWNS/DNS above a laminar-plus-mean-distortion reference.

### Gaps
- I found no systematic study that quantifies how different onset definitions shift calibrated A_T or N_T across facilities.

## 5. Machine-learning surrogates for N-factors (brief)

### Takeaway
Physics-informed CNN/RNN surrogates (Zafar, Xiao, Choudhari, Paredes, Venkatachari et al.) replace LST/PSE growth-rate calculations and extend to hypersonic blunt cones. They speed up the N-factor stage, but they do not supply receptivity or breakdown physics.

### Cited Findings
- Zafar et al., "Convolutional neural network for transition modeling based on linear stability theory," Phys. Rev. Fluids (2020). The CNN maps boundary-layer profiles to local growth rates, which are integrated into N — [arXiv:2005.02599](https://arxiv.org/pdf/2005.02599).
- Zafar et al., "Recurrent neural network for end-to-end modeling of laminar-turbulent transition," Data-Centric Engineering (2021). It predicts the N envelope and transition location directly. A secondary source reports a database of ~33,000 boundary-layer flows from 53 airfoils — [Cambridge DCE](https://www.cambridge.org/core/journals/data-centric-engineering/article/recurrent-neural-network-for-endtoend-modeling-of-laminarturbulent-transition/950BB11138DA5FB005B11FE51EC7E2A4).
- Paredes, Venkatachari, Choudhari, Li, Chang, Zafar & Xiao, "Toward Transition Modeling in a Hypersonic Boundary Layer at Flight Conditions," AIAA 2020-0103. A physics-informed CNN for blunt-cone entropy-layer cases generalizes to nose radii and half-angles outside training — [NTRS 20200002932](https://ntrs.nasa.gov/api/citations/20200002932/downloads/20200002932.pdf).
- Surrogate N-factors for the MF-1 blunt cone (2022): mean growth-rate error 8.0% and N-envelope error ~6.6% — [Adv. Aerodyn. 4 (2022), doi:10.1186/s42774-022-00120-2](https://link.springer.com/article/10.1186/s42774-022-00120-2).
- Liu, Yang, Xu, Cheng & Wu, AIAA J. 63 (2025). ML forward/inverse prediction of second-mode spectra on a Mach-6 cone gives amplitude errors within 20% — [doi:10.2514/1.J063776](https://arc.aiaa.org/doi/10.2514/1.J063776).
- Related: "Hypersonic Transition Model for Second-Mode Instability," J. Spacecraft Rockets [doi:10.2514/1.A36280](https://arc.aiaa.org/doi/10.2514/1.A36280), and "Toward a Practical Method for Hypersonic Transition Prediction Based on Stability Correlations," AIAA J. [doi:10.2514/1.J059407](https://arc.aiaa.org/doi/10.2514/1.J059407). I could not read the content; AIAA returned 403.

### Inferences
- ML surrogates speed up the linear stage of any amplitude method. The open problems, C_R, A_T and secondary receptivity, are not learned by these models, because no training data exist for them.

### Gaps
- I did not verify "Crouch" ML work. Crouch is associated with variable-N and receptivity correlations, not with neural-network N-factor surrogates in the sources I found.

## Verification flags (claims in the brief I could not verify, or that appear wrong)

- **"Kamal et al. hierarchical input-output 2024"**: likely misattributed. The hierarchical input-output (H-IO) method for hypersonic cones is by **Cook & Nichols**, Phys. Rev. Fluids 9, 063901 (2024) ([arXiv:2306.03248](https://arxiv.org/abs/2306.03248)). It builds on Kamal, Lakebrink & Colonius, JFM 956 R5 (2023), "Global receptivity analysis: physically realizable input–output analysis." Kamal's work is linear (OWNS input-output, realizable receptivity), not hierarchical or nonlinear. I found no 2024 Kamal "hierarchical" paper.
- **"Ran et al."** for compressible input-output receptivity: Ran, Zare, Hack & Jovanović (PRF 2019) is *incompressible* stochastic receptivity. The compressible extension (PRF 7, 073902, 2022) is by **Alizard, Gibis, Selent, Rist & Wenzel**, not Ran.
- **Nonlinear input-output "can compute energy transfer into secondary modes"**: verified for incompressible boundary layers (Rigas et al. JFM 911 A15, 2021). There is no hypersonic Mack-mode demonstration that I could find. The 2026 Mach-6 work (arXiv:2603.16079) is a non-peer-reviewed preprint.
- **"Marineau wall-pressure amplitude thresholds ~ some % of edge pressure"**: the 20–30% values are *maximum/saturation* amplitudes, found slightly *downstream* of onset. They depend on Me, at ~11% for Me ≈ 5.3. They are not onset thresholds. Balakumar & Chou's 10%/20% thresholds are normalized by *surface* pressure. On a sharp cone, surface and edge pressure are essentially the same, but the two papers' definitions should not be mixed for blunt bodies.
- **"Balakumar/Chou"**: verified. AIAA J. 56(1):193–208 (online 2017, issue 2018). Note the internal inconsistencies in the paper on accuracy and on the wall-p_rms ratio.
- **Li & Choudhari**: verified as Li, Choudhari, Chang & White (2012, NATO AVT-200 / NTRS 20120010339). One NATO listing orders the authors Chang, Choudhari, Li, White.
- **"Chen/Zhong" and "Ma/Zhong" secondary instability on Mack-saturated states**: not verified. Ma & Zhong's well-known papers (JFM 2003, 2005) concern receptivity and DNS of hypersonic boundary layers, not Floquet analysis of saturated states. "Chen" may refer to Chen, Zhu & Lee (JFM 2017, NPSE plus Floquet, second-mode/low-frequency interaction), but this is unconfirmed.
- **Herbert**: Herbert (1988), Annu. Rev. Fluid Mech. 20:487–526, is the secondary-instability reference. Li et al. 2012 miscite it as "J. Fluid Mech., Vol. 20."
- **Fedorov 2011 and Zhong & Wang 2012 Annual Reviews**: verified (43:79–95 and 44:527–561).
- **Rigas et al. article number**: A15 per the Caltech record; some sources give A13.
