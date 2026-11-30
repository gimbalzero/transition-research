# Secondary-instability receptivity and calibration-free breakdown prediction in high-speed boundary layers (status as of 2026-11-22)

## Q1. What does Song, Dong & Zhao (JFM 2026) actually compute, where does calibration enter, and what does it say about secondary-instability (SI) receptivity?

### Takeaway
The paper exists and the citation checks out: Q. Song, M. Dong, L. Zhao, J. Fluid Mech. 1040 (2026) A29, doi:10.1017/jfm.2026.11882 (arXiv:2511.09004, Nov 2025). It is a three-stage hybrid method (SF-HLNS receptivity of streaks, then NPSE nonlinear streak evolution, then bi-global SI growth integrated to an N factor). The SI threshold N_tr is calibrated against one experimental case. The authors state outright that direct calculation of SI receptivity "remains infeasible" and name it as their own next step. **The case studied is a Mach 5 blunt flat plate in a conventional (noisy) tunnel. It is not a cone and not Mach 6.**

### Cited Findings
- Bibliographic: Qinyang Song, Ming Dong, Lei Zhao; arXiv v1 12 Nov 2025; journal ref J. Fluid Mech. 1040 (2026) A29; DOI 10.1017/jfm.2026.11882 — [arXiv abs](https://arxiv.org/abs/2511.09004)
- Method: SF-HLNS (shock-fitting harmonic linearised Navier–Stokes) gives the linear receptivity of non-modal perturbations (streaks) to slow-acoustic forcing through the bow shock. NPSE carries the streaks to nonlinear saturation. Bi-global stability analysis (BSA) of the streaky base flow gives SI growth rates. These are integrated from the SI neutral point, N = ∫ −α_i dx, and transition is placed where max over frequency of N reaches N_tr — [arXiv HTML](https://arxiv.org/html/2511.09004v1)
- Verbatim on SI receptivity: "Since direct calculation of the receptivity of the secondary instabilities in a streaky boundary layer remains infeasible, we assume, on the basis of nearly identical wind-tunnel background noise levels for different runs, that the SI-mode receptivity efficiency is comparable across all nose-radius cases." — [arXiv HTML](https://arxiv.org/html/2511.09004v1)
- Calibration: "the threshold of N factor N_tr is calibrated using the experimental data (Borovoy et al., 2022) for a moderate-bluntness configuration (case C), yielding values of 5 and 10 for Q=1.75% and Q=3.5%, respectively." A ±20% change in N_tr is reported to leave predictions "in reasonable agreement". — [arXiv HTML](https://arxiv.org/html/2511.09004v1)
- Future work, verbatim from the conclusions: "The second uncertainty, related to the threshold, calls for a dedicated investigation of the receptivity of the secondary instabilities, which represents a clear direction for our subsequent work." — [arXiv HTML](https://arxiv.org/html/2511.09004v1)
- They attribute the remaining discrepancies to "slight variations in SI receptivity that is not accounted for in the model, or ... uncertainties in the estimated spectral distribution of the background noise." — [arXiv HTML](https://arxiv.org/html/2511.09004v1)
- Calibration also enters through the freestream input:
  - The UT-1M tunnel's noise spectrum "were not reported in the literature", so it was estimated from other conventional tunnels (Wagner et al. 2018; Duan et al. 2019; Liu et al. 2022).
  - The noise level Q = 1.75% or 3.5% is assumed, giving ε = 0.0002 or 0.0004.
  - The broadband spectrum is represented by a single stationary (ω=0) mode with the spanwise wavenumber that maximises receptivity. The authors call this estimate "rather preliminary".
  
  — [arXiv HTML](https://arxiv.org/html/2511.09004v1)
- Flow conditions: M = 5, Re∞ = 5.80×10^7 /m, T0 = 464 K. Five nose-radius cases (A–E) were taken from Borovoy et al. 2022 (AIAA J. 60(1), 497–507), a blunted-plate experiment showing transition reversal. Case A never reaches N_tr. Agreement holds for Re ≳ 0.7×10^5 (the reversal regime). — [arXiv HTML](https://arxiv.org/html/2511.09004v1)
- The DNS cited for context is Guo, Hao & Wen 2025, "Transition reversal over a blunt plate at Mach 5", JFM 1005 A5. It is used in the introduction, not for validation. — [arXiv HTML](https://arxiv.org/html/2511.09004v1); [arXiv 2407.21629](https://arxiv.org/pdf/2407.21629)
- Companion series from the same group:
  - Part I: Zhao & Dong, JFM 2025, vol. 1013 A44, doi:10.1017/jfm.2025.10231 (SF-HLNS) — [arXiv 2503.08431](https://arxiv.org/abs/2503.08431)
  - Part II: Dong, Sun, Song & Zhao, asymptotic theory, arXiv June 2026, listed as under review at JFM — [arXiv 2606.26976](https://arxiv.org/abs/2606.26976)
  - Part III: Zhao, Sun, Song & Dong, effects of wall temperature and nose bluntness, arXiv Oct 2026 — [arXiv 2610.04410](https://arxiv.org/abs/2610.04410)
  
  None of the three treats SI receptivity. Part III describes itself as "a key step toward a physics-based transition prediction framework".

### Inferences
- "Remove the critical N factor by computing SI receptivity directly" is an open gap, and the Song/Dong/Zhao paper itself says so. As of this search, the group has not posted a follow-up that does it. Parts II and III (2026) cover the primary (streak) receptivity only.
- The Dong group (Chinese Academy of Sciences / Tianjin University; exact affiliations not checked) is clearly closest. They have the hypersonic streak-receptivity tool (SF-HLNS) and the NPSE+BSA chain, they have publicly committed to the SI-receptivity step, and Dong already did an incompressible SI-receptivity study in 2018 (see Q2).
- Possible errors in the draft review:
  - Describing this paper as a cone or Mach 6 study would be wrong. It is a Mach 5 blunt plate.
  - Describing it as calibration-free would be wrong. N_tr is fitted to one experimental case, and the noise amplitude is assumed.

### Gaps
- I could not read the version of record (JFM 1040 A29) to check whether its wording differs from arXiv v1.
- Google Scholar citations of the paper could not be listed (the Semantic Scholar API was rate-limited). Known citers are the group's own Parts II and III.

## Q2. Prior work on receptivity of secondary instabilities: has anyone computed initial SI amplitudes from freestream forcing?

### Takeaway
Yes, but only for incompressible flow, and with a DNS-based receptivity coefficient rather than a general theory: Zhang, Dong & Zhang (Phys. Fluids 2018). In compressible and hypersonic streak work (Ricco, Wu, Xu, Marensi, Dong), receptivity is computed for the primary streaks and Görtler vortices. Their secondary modes are treated only through linear growth rates, Floquet or bi-global analysis, or N-factor correlations. **Any claim in the draft that "no one has ever computed SI receptivity" is too strong. "Not done for high-speed or hypersonic boundary layers" is accurate.**

### Cited Findings
- Zhang, Dong & Zhang 2018, "Receptivity of secondary instability modes in streaky boundary layers", Phys. Fluids 30, 114102, doi:10.1063/1.5046136 (Tianjin University):
  - Problem statement: "one process still remains unclear, namely, the mechanism that the secondary instability modes are excited by in the early stage of bypass transition."
  - Method: boundary-region and edge-layer equations give the boundary-layer response to low- and high-frequency freestream vortical disturbances. These are used as inflow perturbations to DNS.
  - Receptivity mechanism: "the interaction between the high-frequency FSVDs and the non-parallel streaky disturbance that generates the secondary instability modes when the latter first becomes unstable."
  - Model: "A simplified model is established by selecting a steady base flow according to the group velocity of the excited secondary modes, which is confirmed to be an efficient means to determine the receptivity coefficient."
  
  — [Crossref record/abstract](https://api.crossref.org/works/10.1063/1.5046136); [AIP](https://pubs.aip.org/aip/pof/article/30/11/114102/259652/Receptivity-of-secondary-instability-modes-in)
- Xu, Ricco, Marensi & Wu, "Instability of streaky high-supersonic boundary layers over cooled walls", arXiv:2611.00846 (Oct/Nov 2026), Mach 5:
  - It uses a "receptivity–instability framework", but the receptivity covers only streak generation by free-stream vortical disturbances. The secondary modes get linear growth rates on a frozen streaky base flow, with onset defined by a growth-rate threshold (ω_i = 5×10^-4) rather than by amplitude.
  - It finds a new "valley" varicose mode that is unstable for Tu ≳ 0.03% at T_w = 0.17 T_ad. It makes no N-factor or transition prediction.
  
  — [arXiv abs](https://arxiv.org/abs/2611.00846); [HTML](https://arxiv.org/html/2611.00846v1)
- Xu, Ricco & Marensi 2024, "Excitation and stability of nonlinear compressible Görtler vortices and streaks induced by free-stream vortical disturbances", JFM 1000 A93, doi:10.1017/jfm.2024.1064. It covers receptivity of the primary vortices, and its secondary modes get growth rates only. — [arXiv 2411.15478](https://arxiv.org/abs/2411.15478)
- Earlier foundations (from search results, not read in full):
  - Xu, Zhang & Wu 2017, "Nonlinear evolution and secondary instability of steady and unsteady Görtler vortices induced by free-stream vortical disturbances", JFM 829, 681–730
  - Marensi, Ricco & Wu 2017, "Nonlinear unsteady streaks engendered by the interaction of free-stream vorticity with a compressible boundary layer", JFM 817, 80–121
  - Wu & Choudhari 2003, "Linear and nonlinear instabilities of a Blasius boundary layer perturbed by streamwise vortices. Part 2", JFM
  
  — [CUP (Xu et al. 2017)](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/nonlinear-evolution-and-secondary-instability-of-steady-and-unsteady-gortler-vortices-induced-by-freestream-vortical-disturbances/D4879A85E810FB5D3D78FEEE5C8DFA2B); [CUP (Wu & Choudhari 2003)](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/linear-and-nonlinear-instabilities-of-a-blasius-boundary-layer-perturbed-by-streamwise-vortices-part-2-intermittent-instability-induced-by-longwavelength-klebanoff-modes/4868A402C8DEF27AB6469419FB83F728)
- Faúndez Alarcón, Cavalieri, Hanifi & Henningson 2024, "Role of streak secondary instabilities on free-stream turbulence-induced transition", JFM 988 A6, doi:10.1017/jfm.2024.433 (incompressible, Tu = 3.45% DNS):
  - Secondary instabilities with N-factors in [2.5, 4] correlate with more than 65% of spot nucleation events.
  - N is integrated from first detection, so the initial amplitude is not modelled. The paper notes that in e^N "the receptivity phase controlling this initial amplitude is often ignored."
  
  — [CUP](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/role-of-streak-secondary-instabilities-on-freestream-turbulenceinduced-transition/056A954FEBADBF1F98A6B5AB6DB74443)
- Song & Deguchi 2026, "Beyond secondary instability: on the emergence of finite-amplitude waves in Görtler vortices", JFM 1034 A45, doi:10.1017/jfm.2026.11518:
  - The Parabolised Coherent Structures method adds vortex–wave interaction and reproduces the wave amplitudes of Swearingen & Blackwelder (1987).
  - The abstract does not address how the waves are excited (receptivity).
  - It cites Zhang, Dong & Zhang 2018.
  
  — [arXiv 2601.18017](https://arxiv.org/abs/2601.18017)
- d'Eprémesnil, Caillaud, Lehnasch, Olazabal & Jordan 2026 (arXiv:2601.02341) ran a resolvent receptivity analysis of a 7° blunt cone at Mach 6. With an isothermal wall, stationary streaks are the most amplified response. This is primary receptivity only. — [arXiv](https://arxiv.org/abs/2601.02341)
- Mack-mode secondary instability:
  - Floquet secondary instability theory (SIT, Herbert-type) is the standard tool for secondary growth on finite-amplitude second modes (pressure gradient, nonequilibrium and similar studies).
  - These studies prescribe the primary amplitude parametrically and do not compute the receptivity of the secondary (oblique/3-D) waves.
  
  — [Pressure-gradient SIT study (ResearchGate)](https://www.researchgate.net/publication/348883981_Pressure_gradient_effects_on_the_secondary_instability_of_Mack_mode_disturbances_in_hypersonic_boundary_layers); [PoF 2021 nonequilibrium SIT](https://pubs.aip.org/aip/pof/article/33/3/034132/1064326/Secondary-instability-of-the-hypersonic-high)

### Inferences
- Methodologically, the 2018 Zhang–Dong–Zhang "group-velocity-selected steady base flow" model is the obvious seed for a hypersonic SI-receptivity calculation, and it comes from the same group (Dong). This strengthens the case that the Dong group is closest.
- For the Mack-mode route, receptivity of the 3-D secondary (oblique) waves is arguably a different problem. In fundamental or subharmonic resonance, the oblique waves are themselves primary modes that freestream noise excites linearly. Their "initial amplitude" is a primary-receptivity question, so oblique-mode receptivity plus nonlinear PSE or DNS could in principle avoid a fitted threshold. For streak breakdown (bypass), the SI modes have no linear counterpart upstream, so a genuinely new receptivity calculation is needed.

### Gaps
- I did not find any compressible or hypersonic paper (2018–Nov 2026) that computes SI receptivity coefficients on streaks or on Mack-mode-distorted flows. This is negative evidence from a limited search (about 15 tool calls). Chinese-language journals and conference papers (for example in Acta Mechanica Sinica or the Chinese Journal of Aeronautics) were not searched.
- Dong & Wu, Ricco and Goldstein asymptotic papers that might touch SI excitation were not read in full.

## Q3. Second-mode breakdown at Mach 6: DNS studies, and what sets the secondary amplitude

### Takeaway
In the "controlled" DNS literature (Fasel group, Franko & Lele, Unnikrishnan & Gaitonde), the amplitudes of the primary second mode and of the secondary oblique waves are inputs chosen by the investigator. Sivasubramanian & Fasel explicitly ran low-resolution scans "to find parameters that produce strong nonlinear interactions". Only "digital wind tunnel" DNS with realistic broadband freestream noise (Schuabb, Duan, Paredes et al. 2025, Mach 8) let breakdown amplitudes emerge without user-set modal amplitudes.

### Cited Findings
- Sivasubramanian & Fasel 2015, "Direct numerical simulation of transition in a sharp cone boundary layer at Mach 6: fundamental breakdown", JFM 768, 175–218, doi:10.1017/jfm.2014.678 (Purdue BAM6QT conditions). They first ran several low-resolution cases to find parameters that give strong nonlinear interactions, then resolved the breakdown. They conclude that fundamental breakdown may be a viable path to turbulence. — [CUP](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/direct-numerical-simulation-of-transition-in-a-sharp-cone-boundary-layer-at-mach-6-fundamental-breakdown/6E0313A1E4D4EF051F16DD4C4A2C52CA)
- Hader & Fasel 2019, "Direct numerical simulations of hypersonic boundary-layer transition for a flared cone: fundamental breakdown", JFM 869, 341–384, doi:10.1017/jfm.2019.202 (BAM6QT conditions):
  - Fundamental resonance (an axisymmetric second mode plus a pair of same-frequency oblique waves) produces streamwise "hot" streaks, consistent with Purdue temperature-sensitive paint (TSP) measurements.
  - The earlier AIAA work (Hader & Fasel 2017) found much larger secondary growth for fundamental than for subharmonic resonance.
  
  — [ResearchGate](https://www.researchgate.net/publication/332657615_Direct_numerical_simulations_of_hypersonic_boundary-layer_transition_for_a_flared_cone_fundamental_breakdown); [ResearchGate AIAA 2017](https://www.researchgate.net/publication/312111633_Fundamental_Resonance_Breakdown_for_a_Flared_Cone_at_Mach_6)
- Meersman, Hader & Fasel (2018, AIAA) compared flared and straight cones. The flared cone shows stronger linear growth and stronger fundamental resonance. — [UA experts](https://experts.arizona.edu/en/publications/hypersonic-boundary-layer-transition-comparison-of-the-fundamenta/)
- Franko & Lele 2013, "Breakdown mechanisms and heat transfer overshoot in hypersonic zero pressure gradient boundary layers", JFM 730, 491–532 (Mach 6 flat plate). Of the three routes simulated, only first-mode oblique breakdown gave a clear skin-friction and heat-transfer overshoot. Second-mode fundamental resonance gave a heat-flux peak where the second mode peaked. — [search summary; Franko Scholar](https://scholar.google.com/citations?user=IDdcCtsAAAAJ&hl=en); [later discussion, arXiv 2111.05633](https://arxiv.org/pdf/2111.05633)
- Unnikrishnan & Gaitonde 2020, "Linear, nonlinear and transitional regimes of second mode instability", JFM, doi:10.1017/jfm.2020.781:
  - The 2-D second mode saturates and forms rope-like superharmonic structures.
  - A second downstream growth region of the fundamental, not predicted by linear theory, amplifies oblique waves into lambda and then hairpin vortices.
  - Bispectra point to fundamental resonance as dominant.
  
  — [arXiv 2007.06726](https://arxiv.org/abs/2007.06726)
- Li, Chen, Wen & Guo 2026 (arXiv:2603.16079) studied Mach 6 with two primary instabilities introduced together (a scenario "conventional secondary stability analysis" handles poorly). Their input–output energy-transfer framework finds that secondary/primary interaction starts before transition onset, earlier than traditional analysis predicts. — [arXiv](https://arxiv.org/abs/2603.16079)
- Schuabb, Duan, Casper, Wagnild, Choudhari & Paredes 2025, "Hypersonic boundary-layer transition over a circular cone in a Mach 8 digital wind tunnel", JFM 1017 A33, doi:10.1017/jfm.2025.369:
  - Broadband slow-acoustic disturbances were reconstructed from a precursor DNS of the Sandia HWT-8 nozzle. The simulation runs through receptivity, second-mode growth, breakdown and turbulence.
  - The predicted transition location agrees with Pate's correlation and the measured pressure-fluctuation peaks.
  - The second-mode breakdown amplitude is consistent with sharp-cone data from several tunnels.
  - Whether the higher-wavenumber structures (m ≳ 10) are secondary instabilities of the second-mode "ropes" or multiple oblique breakdown is left to "further research".
  
  — [CUP](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/hypersonic-boundarylayer-transition-over-a-circular-cone-in-a-mach-8-digital-wind-tunnel/CE1CAA5174C271E43F1B80E8664926CA)
- Paredes, Choudhari & Li 2020, "Mechanism for frustum transition over blunt cones at hypersonic speeds", JFM (NPSE+DNS, 7° blunt cone, AFRL Mach 6). Oblique non-modal disturbances interact nonlinearly to form stationary streaks, whose (subharmonic sinuous) breakdown triggers transition. The initial disturbance amplitudes are parametric. — [CUP](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/mechanism-for-frustum-transition-over-blunt-cones-at-hypersonic-speeds/11B5BB8ABE3E6C4B58F6ED559C7BE69E)

### Inferences
- In controlled DNS, what decides breakdown is the user-chosen pair (primary second-mode amplitude, oblique-wave amplitude). Results are reported as mechanism studies, not as onset predictions.
- A "digital wind tunnel" (facility-noise DNS) is effectively the brute-force calibration-free route. It avoids SI receptivity modelling by resolving everything, at very large cost, and so far only for nearly sharp cones in conventional (noisy) tunnels.

### Gaps
- I did not verify specific Chen/Lee or Zhong papers on second-mode breakdown amplitude selection (Zhong's group work is mostly primary receptivity, e.g. Zhong JFM 2003/2006, He & Zhong AIAA J 2021). How the Hader & Fasel and Franko & Lele forcing amplitudes were chosen (beyond the Sivasubramanian & Fasel abstract statement) was not read from full text.
- A NASA report on secondary instability of second-mode disturbances (NTRS 20120010339, likely Li/Choudhari et al.) could not be text-extracted.

## Q4. 2024–2026 papers or preprints claiming physics-based (non-calibrated) transition onset for hypersonic cones

### Takeaway
I found no 2024–2026 paper that predicts hypersonic-cone transition onset with no calibrated threshold, using a reduced-order (non-DNS) method. The closest are:
- amplitude-method approaches that replace N_tr with a threshold amplitude, which is itself empirical (Balakumar & Chou)
- facility-noise DNS (Schuabb et al. 2025)
- the Dong group's own statements that their receptivity work is "a step toward" a physics-based framework

### Cited Findings
- Balakumar & Chou, "Transition Prediction in Hypersonic Boundary Layers Using Receptivity and Freestream Spectra", AIAA J. 2018, doi:10.2514/1.J056040:
  - Method: measured AEDC Tunnel 9 spectra are imposed in axisymmetric Navier–Stokes simulations, and onset is taken where p_rms/P_s = 0.10 to 0.20 (an empirical threshold).
  - Receptivity coefficient: about 3.75–4.5 (sharp cones) and 1.2–1.5 (blunt cones).
  - Accuracy: sharp-cone error is about 0–30% depending on threshold. Blunt-cone onset is overpredicted by about 32–41%. Secondary instability is not modelled.
  
  — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8051174/)
- A 2024 SciTech paper (first author Vogel, per the NTRS filename; not otherwise verified) on linear-stability-based, CFD-integrated prediction replaces constant N with a data-driven N correlation. It reports 6.9% RMS error on held-out data, but this is still calibrated. — [NTRS PDF](https://ntrs.nasa.gov/api/citations/20230015955/downloads/Vogel_SciTech_0124_v2pt0.pdf); [doi:10.2514/6.2024-1159](https://doi.org/10.2514/6.2024-1159)
- PRF 9, 063901 (2024) (authors not verified; the ADS bibcode gives only a first-author initial "C"): hierarchical input–output receptivity of sharp and blunt cones (Mach 5.8) to free-stream planar waves. It suggests a route to "transition prediction from first principles" but does not deliver onset predictions. — [ADS](https://ui.adsabs.harvard.edu/abs/2024PhRvF...9f3901C/abstract); [arXiv 2306.03248](https://arxiv.org/pdf/2306.03248)
- Machine-learning approaches (e.g. arXiv 2507.19120, a dataset of about 3000 simulations; a structural-ensemble-dynamics stress-length model in PoF 38, 015185, 2026) claim "no empirical parameters" in the sense of no user-set N. They are data-trained, though, not physics-derived. — [arXiv 2507.19120](https://arxiv.org/pdf/2507.19120); [PoF](https://pubs.aip.org/aip/pof/article-abstract/38/1/015185/3378341/Machine-learning-enhanced-structural-ensemble?redirectedFrom=fulltext)
- Schuabb et al. 2025 (Mach 8, digital wind tunnel) reports agreement with measured transition location without stated tuning of a transition criterion. It is a full DNS. — [CUP](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/hypersonic-boundarylayer-transition-over-a-circular-cone-in-a-mach-8-digital-wind-tunnel/CE1CAA5174C271E43F1B80E8664926CA)
- Zhao, Sun, Song & Dong (Part III, arXiv:2610.04410, Oct 2026) describes its work as "a key step toward a physics-based transition prediction framework". This states intent, not a result. — [arXiv](https://arxiv.org/abs/2610.04410)

### Inferences
- As of 2026-11-22, the claim "direct calculation of SI receptivity to remove N_tr is an open gap" holds for high-speed and hypersonic flows. The leading paper in the area states it, and no 2026 preprint found closes it.
- Who is closest:
  - **Ming Dong / Lei Zhao / Qinyang Song (Chinese Academy of Sciences and Tianjin University affiliations; the paper's funding lists CAS and NSFC).** They have the SF-HLNS + NPSE + BSA chain, prior incompressible SI-receptivity work (2018), and an explicit commitment in JFM 2026.
  - **Xu, Ricco, Marensi & Wu (Sheffield / Imperial).** They have a compressible streak receptivity–instability framework, but their SI analysis is linear growth only.
  - **Duan, Paredes, Choudhari et al. (Ohio State / NASA).** Their DNS-based route sidesteps the problem rather than modelling it.

### Gaps
- No complete Google Scholar or Semantic Scholar citation list for the Song/Dong/Zhao paper was obtained, so a 2026 citing paper attempting SI receptivity could have been missed.
- AIAA SciTech 2026 and Aviation 2026 proceedings were not searched systematically.
- I did not see the user's draft review itself. The checks above cover only the claims stated in the assignment (authorship, title, venue, year of Song/Dong/Zhao, which are all correct), plus the likely mischaracterisations flagged: cone/Mach 6 versus Mach 5 blunt plate, "calibration-free", and "nobody has computed SI receptivity".
