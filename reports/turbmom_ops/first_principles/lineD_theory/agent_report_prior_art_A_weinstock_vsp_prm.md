# Subagent report, stored verbatim: prior art A (Weinstock 2013, Van Slooten & Pope, Kassinos & Reynolds PRM/IPRM)

Line D, 2026-12-13. Delegated reading task; the text below is the subagent's report, unedited. Local paths are in the
session scratchpad (outside the repository); the PDFs are not committed.

---

LITERATURE CHECK FOR E1-E5 (renewal/RDT sandbox). Files are under /tmp/claude-0/s/089091506907/scratchpad/papers/prior_a/. I edited nothing in the repository.

OVERALL VERDICT (for the pages I actually read)
- E1 (whole-mode Poisson replacement giving a renewal integral R/q^2 = s∫G e^{-(s+λ)β}dβ): ABSENT from VSP97, VJP98, KR96, KR97 and Campos16. In all of these the non-rapid part is continuous (drift, Wiener diffusion, effective gradient). The one possible overlap is Weinstock 2013, which I could not read. Its abstract describes linear RDT plus a spectral Rotta relaxation whose "solution [is] expressed in terms of the RDT solution", and it predicts exponential energy growth with "the nonlinear growth rate determined". A Rotta relaxation toward isotropy applied on top of the RDT propagator gives a Duhamel integral weighted by exponential memory over the RDT response, which is structurally close to E1. Treat this as an unresolved novelty risk until the full text is read.
- E2 (rate chosen to maximise growth, or any extremum principle): ABSENT everywhere. Every constant is fitted or chosen "for convenience".
- E3 (direction-dependent rate built from n·R·n): ABSENT in that form. KR96, KR97 and Campos16 have a direction-dependent slow rate built from circulicity, C_r ∝ n·f·n. VSP97 (MIso, Lang, SLang) has a direction-dependent drift built from n·b·n. Details below.
- E4 (rate carried unchanged through a change of mean flow; curved or S-bend shear): ABSENT. None of these papers tests curved, S-bend or Holloway–Tavoularis flows. Frame-rotating shear and elliptic flows were tested with one fixed constant set, but no paper states a principle of carrying the rate.
- E5 (size-carrying version with rates from an analytical closure, LRA/K_o, rebirth at r·k): ABSENT in VSP, KR and Campos, which keep direction only (magnitude integrated out). PARTLY in two other sources:
  - Weinstock 2013, secondary source only: a wavenumber-resolved spectral model. Zhu (2023, Atmosphere 14, 1215, p.8) says the return-to-isotropy rate φ^(RTI)(k,t) is "borrowed from Weinstock's model [22,23], in which only isotropic EDQNM is employed for the nonlinear closure". This means the relaxation rate comes from an analytical closure. I could not verify the form, any Kolmogorov constant, or whether there is a rebirth or cascade step.
  - Kassinos (2026), found on the side (see item 4).

1. WEINSTOCK 2013, JFM 727, 256-281 (DOI 10.1017/jfm.2014.13)
- Access: NO lawful open copy found. Unpaywall and OpenAlex say "closed" with no repository copy. A search of the NOAA repository found nothing (its search page returned 403 to the sandbox; a site-restricted web search returned no Weinstock items). Weinstock 1981 (JFM 105, 369) and 1982 (JFM 116, 1) are also closed. I did not read any of their pages.
- Erratum (JFM 851, 739, 2018): open (bronze). I read the whole page. It only reassigns the DOI (the paper had shared one with Guardone et al. 2014). It contains no physics.
- What I know, all of it secondary or abstract-grade:
  - Abstract, quoted from the Cambridge abstract page: a "simplified two-point closure"; the "principal simplification is to model the nonlinear pressure–strain rate as first-order in the spectral anisotropy: a spectral Rotta-equation. This simplified equation and its solution are expressed in terms of the RDT solution"; "turbulence energy grows exponentially with time, with the spectrum simultaneously moving to smaller and smaller wavenumbers. The nonlinear growth rate is determined"; it "applies to all scales and times, including an exact expression for RDT"; it is compared with laboratory experiments and DNS.
  - Zhu 2023 (open, MDPI; I read only §4.1, pp.7-8): the ZCG model's RTI rate is taken from Weinstock, using isotropic EDQNM.
  - Zhu, Cambon, Godeferd & Salhi 2019 (hal-02906456) and Mons, Cambon & Sagaut 2016 (hal-01276637): files are listed by the HAL API, but HAL's anti-bot page (Anubis) blocked every fetch. Not read. Briard et al. 2016 (hal-01429646) was blocked the same way.
- E1-E5 from the abstract only: E1 possible PARTLY (relaxation, not jump replacement; wavenumber-resolved; the exact integral form is unknown). E2 not stated. E3 not stated (relaxation is "first-order in spectral anisotropy"). E4 not stated. E5 possible PARTLY (EDQNM-derived rate per the secondary source).
- Constants, shear numbers (b_ij, growth rate, P/ε) and admitted failures: unknown.

2. VAN SLOOTEN & POPE 1997, Phys. Fluids 9, 1085-1105
- Pages: I read all 21 pages (1085-1105) through the PDF text layer, including §IV.C homogeneous shear, rotating shear, axisymmetric strain and elliptic flow, §V inhomogeneous extension, §VI conclusions, App. A (synthetic field) and App. B (general decay model). Garbled equations on p.1092 and Table I on p.1094 were checked from page images. I did not inspect the other figure images; I read their captions only.
- (i) Model:
  - Linear part (exact RDT): the "u-e RDT Model" is (34a) du*_i = −∂_s⟨U_r⟩ u*_s(δ_ir − 2e*_i e*_r)dt and (34b) de*_i = −∂_s⟨U_r⟩ e*_r(δ_is − e*_i e*_s)dt. The conditional stress L*_ij(η) corresponds to the directional spectrum G_ij(e) (38). The wavenumber magnitude is integrated out (13).
  - Slow part: Ito diffusion SDEs (50) for u* and e*, under constraints of unit |e|, u⊥e, joint-normal isotropic limit and dk/dt = −ε.
  - Iso model (54b): de*_i = −(a_e ε/k)e*_i dt + (a_e ε/k)^{1/2}[δ_il − e*_i e*_l]dW_l. This is "a random walk of e* on the unit sphere", a continuous isotropic diffusion of wave-vector direction. The u equation (54a) is Langevin-like with an orthogonality-preserving noise term.
  - MIso (57) and Lang (59): add the drift −(γε/k)[δ_ij − e*_i e*_j]b_jl e*_l dt in the e equation and +(γε/k)[b_ij − b_mn b_mn δ_ij]u*_j dt in the u equation.
  - SLang (61): adds a γ2 drift built from d^a_ij.
  - Return-to-isotropy tensors: (55), (58), (60) (Lang: φ = (2+3a_u)b − 4γ[...]) and (62).
- (ii) Constants: fitted so that the asymptotic stress-anisotropy invariants of homogeneous shear match TK89/RMR. In the authors' words, "governed by convenience rather than the desire for optimal values … not unique."
  - Lang: a_e=0.03, a_u=2.1, γ=2.0. SLang: a_e=0.2, a_u=2.1, γ1=2.4, γ2=0.2. Iso: a_e=a_u=0.3. MIso: a_e=0.65, a_u=1.7, γ=2.5.
  - Time scale k/ε, with ε from the standard equation (63). C_ε1=1.5625 and C_ε2=1.9 are chosen to give (P/ε)∞ = 1.6.
- (iii) Homogeneous shear, Table I (b∞11, b∞12, b∞22, b∞33, (P/ε)∞, (Sk/ε)∞):
  - TK: .18±.04, −.16±.01, −.11±.02, −.06±.03, 1.47±.14, 4.60±.14
  - RMR: .215, −.158, −.153, −.062, 1.80, 5.7
  - Iso: .223, −.156, −.203, −.020, 1.6, 5.12
  - MIso: .195, −.170, −.132, −.063, 1.6, 4.72
  - Lang: .194, −.165, −.131, −.063, 1.6, 4.83
  - SLang: .185, −.173, −.118, −.067, 1.6, 4.62
  - Other flows: rotating-frame shear Ω^f/S = 0, 0.25, 0.5 against Bardina LES (Fig.5): qualitatively right, 0.25 grows fastest. Axisymmetric contraction and expansion (Tucker; Lee-Reynolds DNS). Elliptic flow, E=1.1. No curved or S-bend flows.
- (iv) E1 ABSENT: no jump or replacement, no renewal integral. The nearest analogue is the continuous isotropic diffusion of e* (54b) at rate a_e ε/k.
  E2 ABSENT.
  E3 ABSENT as a rate. The closest term is the e* drift −(γε/k)(δ−ee)·b·e (57b, 59b), which equals −(γε/2k)×(surface gradient of e·b·e) on the sphere: a direction-dependent drift driven by n·b·n, not a replacement rate.
  E4 ABSENT. E5 ABSENT (directional spectrum only).
- (v) Failures the authors admit: k grows "much faster" than DNS in shear (Fig.2; blamed on the dissipation model); rotating shear is "quantitatively poor"; elliptic-flow growth is "far lower" than DNS; axisymmetric expansion anisotropy has the wrong trend with strain rate (return-to-isotropy model); Iso "not recommended" because of its shear 22/33 split.

3. VAN SLOOTEN, JAYESH & POPE 1998, Phys. Fluids 10, 246-265
- Pages: I read all 20 pages (text layer).
- What it adds: WVM (38a-c) with the VSP97 Lang model (a_u, a_e, γ) = (2.1, 0.03, 2.0), plus a projection vector Q. The time scale comes from a stochastic turbulent frequency, eq. (33), with the gamma-distribution OU-type SDE, C3=1.0 and C4=σ²=0.25. S_ω (27) uses C1=0.08 (0.06 for WVM) and C2=0.92. The conditional-mean frequency Ω uses C_Ω=0.6893.
- Pressure-transport force (47) with C_pt = 0.12 for WVM, fitted to the mean-velocity profile.
- Test: temporal mixing layer only. Growth rate r: DNS 0.014, experiments 0.014–0.022, WVM 0.0114, rising to 0.0128 with the pressure-transport model. No homogeneous-shear numbers.
- Failures admitted: WVM growth rate too low; the pressure-transport model acts as dissipation, not transport; the "expected benefits of the WVM have not been demonstrated".
- E1-E5: all ABSENT.

4. KASSINOS & REYNOLDS: PRM / IPRM
- CTR ARB 1996, pp.31-51 (NTRS 19970011284 lists no PDF; I used the copy at web.stanford.edu/group/ctr/ResBriefs96/kassinos.pdf). I read all 21 pages; pp.39-41 (the equations) from page images.
  - (i) PRM, exact RDT: (17) Ṅ = −G_ki N_k; (22) V̇ = −G_ik V_k − P N_i; (21) P = −2G_km V_m N_k/N²; cluster form (24) and (29).
  - IPRM slow part (30)-(32): an "effective gradient" G^n_ij = G_ij + (C^n/τ) r_ik d_kj and G^v_ij = G_ij + (C^v/τ) r_ik d_kj, acting on N and V. On top of this, "slow rotational randomization": a Wiener rotation of V about n, −C1 V dt − C2 V ε_ipq dW_p n_q, energy-conserving with C1 = C2².
  - (37): C_r = C1 = C2² = (8.5/τ) Ω* f_pq n_p n_q, with Ω*_i = ε_ipq r_qk d_kp. In the authors' words, it "vanishes whenever the large-scale circulation is confined in the plane normal to n."
  - Slow pressure (38) comes from the constraint V·N = 0.
  - (ii) Constants: C^n = 2.2, C^v = 1 ("C^n = 2.2C^v = 2.2") and 8.5 are calibrated. τ is chosen so that ε^PRM = ε (41), τ = (q²/ε) C^v r_ik d_km r_mi. ε comes from the model equation (40) with C0 = −11/3, Cs = −3, CΩ = 0.01 (as printed).
  - (iii) Homogeneous shear, Sk0/ε0 = 2.36, against Rogers & Moin DNS. Table 1 equilibrium, IPRM vs TK89 (r_ij = R_ij/R_kk): r11 .59 vs .51±.04; r22 .16 vs .22±.02; r33 .25 vs .27±.03; r12 −.16 vs −.16±.01; Sk/ε 5.97 vs 4.60±.50; P/ε 1.86 vs 1.47±.14.
  - Rotating shear (Fig.4, Bardina LES): fastest growth correctly at Ω^f = S/2, weak decay at Ω^f = S, decay at −S; growth rates too low, especially at 0.5S. Also axisymmetric contraction and expansion, plane strain (Lee-Reynolds), and elliptic flow (predictions only; the DNS comparison was postponed).
  - (iv) E1 ABSENT. E2 ABSENT (the Ω^f = S/2 maximum is a prediction, not a selection). E3 PARTLY: the rate in (37) depends on direction through n·f·n (circulicity). It is not n·R·n, it rotates V about a fixed n rather than replacing the mode, and it carries a fitted 8.5/τ times the effective rotation Ω*. Note that for homogeneous turbulence f = δ − r − d, so n·f·n = 1 − n·r·n − n·d·n. E4 ABSENT. E5 ABSENT.
  - (v) Failures admitted: r11 overpredicted and r22 underpredicted; the ε growth in AXL is too weak (blamed on eq. 40); rotating-shear growth rates too low.
- CTR ARB 1997, pp.179-193: I read all 15 pages through the text layer only (heavily garbled; no images). Same IPRM: (19) effective gradients, (23) C_r = 8.5 ... f_pq n_p n_q. ε constants C0 = 3.67, Cs = 3.0, CΩ = 0.01. Adds a one-point R-D model. Tests are irrotational strain only; no shear numbers. E1-E5 are the same as for the 1996 brief (E3 PARTLY, the rest ABSENT).
- CTR ARB 1995 (eddy-axis model) and 1998 (stropholysis): downloaded and keyword-scanned only, not read. The 1995 "most energetic state … f/S = 0.5" passage is a bifurcation prediction, not a selection rule.
- Stanford report TF-61 (1994/95): no open copy found. KRR 2001 (JFM 428): closed (Unpaywall).
- Found on the side, and a real prior-art risk for E5: Kassinos (2026), arXiv:2605.17644v2, "Ray–Column IPRM", accepted by Phys. Fluids. It is a size-carrying IPRM: the spectral vector is split into orientation and radial wavenumber bands, and slow and terminal coefficients come from structure tensors aggregated per band. The abstract states that "cascade modeling is left outside the present reference closure". Tested on strain, homogeneous shear (Fig.3, P/ε and Sk/ε), elliptic and rotating shear. I read only the abstract, pp.3, 18-19 and 25-31, plus a keyword scan: no LRA, Kaneda, Kolmogorov constant, replacement, renewal, maximisation or curvature terms were found. E5 is PARTLY: scale is carried, but the rates do not come from an analytical closure and there is no rebirth at r·k. A full read is recommended.

5. CAMPOS, DURAISAMY & IACCARINO 2016, PRFluids 1, 064404
- Access: the APS accepted-manuscript link returned a Cloudflare browser check. I used the OSTI copy instead (LLNL-JRNL-733859, 51 pages).
- Pages: I read pp.1-38 (all main text plus App. A). Apps. B-E (pp.38-51) were keyword-scanned only.
- (i) An Eulerian PDF form of the IPRM, with the same physics as KR96:
  - (11)-(14) effective gradients.
  - (12) and (20)-(22): rotational-randomization diffusion.
  - (15): C1 = (8.5/τ) O^(rd) f_pq κ_p κ_q/κ², with O^(rd)_i = ε_ipq r_qk d_kp.
  - (24): the modeled R_ij equation, unclosed through M and L.
  - (49)-(53): L_ij(λ, θ) on the unit sphere, solved with radial basis functions.
- (ii) Constants (A20-A24): C^(n) = 2.2, C^(v) = 1; ε equation C1 = 1.5, C2 = 11/6, C3 = 0.01. τ = (k/ε)·2C^(v) r_ik d_kj r_ji (28).
- (iii) Pure shear runs to St = 30 (Fig.10), but no tabulated b_ij, growth rate or P/ε. Also axisymmetric expansion and plane strain (vs Lee-Reynolds) and elliptic flow (W/S = 2.6). No curved flows.
- (iv) E1 ABSENT; E2 ABSENT; E3 PARTLY (same n·f·n rate as KR96); E4 ABSENT; E5 ABSENT (the radial integral is removed explicitly).
- (v) Failures admitted: the Eulerian RBF solution blows up at large St (axisymmetric expansion beyond about St 10; plane strain at about St 7); 11.9-57.5% of eigenmodes are unstable; particle solutions are noisy; replacing u* in the noise term by k "decreased physical accuracy".

TABLE OF PAPERS (citation | URL used | local path | pages read / total | open?)
| Paper | URL used | Local path | Pages read / total | Open? |
|---|---|---|---|---|
| Weinstock 2013 JFM 727:256 | cambridge.org abstract page | – | abstract only / 26 | No (closed) |
| Weinstock 2018 erratum JFM 851:739 | cambridge.org …S0022112018005505a.pdf | prior_a/weinstock_erratum2018.pdf | 1/1 | Yes (bronze) |
| Weinstock 1981 JFM 105; 1982 JFM 116 | – | – | 0 | No |
| Zhu et al. 2019 JFM 866 (hal-02906456); Mons et al. 2016 (hal-01276637); Briard et al. 2016 (hal-01429646) | hal.science | – | 0 (HAL anti-bot blocked) | Yes, but unreachable here |
| Zhu 2023 Atmosphere 14:1215 | mdpi.com | prior_a/mdpi2023.pdf | pp.7-8 and refs / 19 | Yes |
| Van Slooten & Pope 1997 PoF 9:1085 | local copy; also tcg.mae.cornell.edu/pubs/VanSlooten_P_PF_97.pdf | papers/vsp1997.pdf; prior_a/VanSlooten_P_PF_97.pdf | 21/21 | Yes (author site) |
| Van Slooten, Jayesh & Pope 1998 PoF 10:246 | tcg.mae.cornell.edu/pubs/VanSlooten_P_PF_98.pdf | prior_a/VanSlooten_P_PF_98.pdf | 20/20 | Yes |
| Kassinos & Reynolds CTR ARB 1996 pp.31-51 | web.stanford.edu/group/ctr/ResBriefs96/kassinos.pdf (no PDF on NTRS) | prior_a/kr_ctr1996.pdf | 21/21 | Yes |
| Kassinos & Reynolds CTR ARB 1997 pp.179-193 | …/ResBriefs97/kassinos.pdf | prior_a/kr_ctr1997.pdf | 15/15 (text layer only) | Yes |
| Kassinos & Reynolds CTR ARB 1995; 1998 | …/ResBriefs95, 98 | prior_a/kr_ctr1995.pdf, prior_a/kr_ctr1998.pdf | keyword scan only / 16, 13 | Yes |
| Kassinos & Reynolds TF-61; KRR 2001 JFM 428 | – | – | 0 | Not found / closed |
| Campos, Duraisamy & Iaccarino 2016 PRFluids 1:064404 | osti.gov/servlets/purl/1399708 (APS link blocked by Cloudflare) | prior_a/campos_osti.pdf | 38/51 (Apps B-E scanned only) | Yes (OSTI) |
| Kassinos 2026 arXiv:2605.17644 (Ray–Column IPRM) | arxiv.org/pdf/2605.17644 | prior_a/arxiv_2605.17644.pdf | about 10 / 51 | Yes |

All local paths are under /tmp/claude-0/s/089091506907/scratchpad/papers/ (the prior_a/ subfolder unless noted).

These need to go on the Drive "Wanted papers" doc (no lawful copy reachable): Weinstock 2013, 1981 and 1982; KRR 2001; TF-61. Zhu 2019 and Mons/Briard 2016 are open on HAL but must be fetched from a normal browser.
