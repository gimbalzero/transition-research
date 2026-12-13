# Subagent report, stored verbatim: prior art B (Cambon-school EDQNM, Mons et al. 2016, LRA for shear)

Line D, 2026-12-13. Delegated reading task; the text below is the subagent's report, unedited. Local paths are in the
session scratchpad (outside the repository); the PDFs are not committed.

---

## Prior-art report: E1–E5 against the Cambon-school anisotropic EDQNM and LRA work on homogeneous shear

**Bottom line.** None of the pages I read contains E1 (renewal by whole-mode replacement), E2 (rate chosen by maximum growth), E3 (damping set by n·R·n) or the E5 mechanism (an LRA response-function integral used as the replacement rate, with rebirth at r·k). Two points are close enough to matter for a novelty claim:
- **"No fitted constant" predictions of homogeneous shear already exist.** Anisotropic EDQNM fixes its one constant A = 0.36 from the Kolmogorov constant and predicts γ ≈ 0.33 and S* = 2SK/ε → 20, independent of initial conditions. These values are 2–3 times the measured γ, and the authors say so. So E5's claim must be "parameter-free *and* close to the data", not just "parameter-free". (Ref 2016 p.17–19; Ref 2018 p.6–9; Ref 1 p.10, p.27.)
- **Growth rate fixed by a largest eigenvalue.** Ref 2018 obtains γ from the most amplified eigenvalue of the linear operator combined with self-similarity, γ_th = 2λ_max(σ)/(σ+3). This is selection among modes, not optimisation over a free closure rate. It is the nearest thing to E2.

Mean-gradient history tests (time-varying strain cycles, strain release) with unchanged constants do exist (Ref 1). No curved or S-bend shear test appears in anything I read.

All PDFs are in `/tmp/claude-0/s/089091506907/scratchpad/papers/prior_b/` (shown as `prior_b/`; page renders of Ref 6 in `cr_png/`). Nothing in the repository was touched. Page numbers below are the preprint's own numbers unless stated.

---

### Ref 1. Mons, Cambon & Sagaut 2016, JFM 788, 147 (HAL preprint)
**(i) Model ("MCS").**
- **Linear part:** exact RDT/Craya operators for R̂ij, eqs 2.3–2.4, and Lin equations for (E, Z), eqs 2.12–2.14. After spherical averaging, the linear terms become eqs 3.7–3.9. They are exact for the truncated representation (3.1), not exact RDT.
- **Transfer closure:** EDQNM of the third-order tensor (eqs 2.19–2.29). The mean-gradient operator L_ijn in the triple-correlation equation is deliberately dropped ("EDQNM1"). Reasons given on p.10: (i) only needed for dispersive waves; (ii) too intricate; (iii) "not correct when the direct (linear) effect of the mean shear/strain yields exponential growth, with a lack of convergence of the time integral".
- **Eddy damping:** eq 2.27, η(k) = A [∫₀ᵏ p²E(p)dp]^{1/2}, the Pouquet et al. form. Triad damping μ_kpq = ν(k²+p²+q²) + η(k)+η(p)+η(q), θ = (1−e^{−μt})/μ (eq 2.29). It is isotropic, with "a single eddy-damping scalar term" (p.9). Mean shear is not in it: a √(λij λij) time scale is mentioned and rejected (p.10).
- **Other remarks on p.9:** LRA/LHDIA are judged too non-Markovian to give an anisotropic shear-dependent η; the test-field model would give a "more complex tensorial structure, too intricate".
- **Return to isotropy:** no separate Rotta/Weinstock term; it comes from the slow-pressure transfer P_ij (eq 3.13).
- **Truncation:** spherical harmonics to second order (eqs 3.1–3.2, 3.14–3.16). Terms quadratic in H are dropped. Realizability needs max eig H^(dir) ≤ 1/15 (eq 3.17).

**(ii) Constants:** A = 0.36 "to recover a well-admitted value of the Kolmogorov constant (André & Lesieur 1977)". No other constant.

**(iii) Flows and numbers:**
- Gence–Mathieu successive plane strains with rotated axes (figs 1–2).
- Chen–Meneveau–Katz straining–relaxation–destraining cycle (fig 3).
- Axisymmetric expansion and contraction compared with Zusi–Perot DNS (figs 4–6).
- Shear-released turbulence, St = 0.42 (figs 7–9).
- Sustained shear (figs 10–12): b_ij and ε/SK constant after St ≈ 20; K ~ e^{γSt} with γ = −2b13 − ε/KS (eq 4.16), **γ = 0.337**. Quoted comparisons: Weinstock 2013 γ = 0.115; experiments 0.08–0.12; DNS 0.1–0.2. φ13 ~ k^{−7/3}.
- The growth rate is an outcome of the run; nothing selects it.

**(iv) E1–E5:**
- E1 ABSENT. θ_kpq is an exponential memory of triple correlations, not a renewal over RDT histories.
- E2 ABSENT.
- E3 ABSENT: damping isotropic, scalar in k.
- E4 PARTLY: history tests with time-varying strain (successive rotated plane strains, a straining cycle, release of shear or strain) solved as initial-value problems with the same constant. No curved or rotating shear, no S-bend.
- E5 PARTLY: no constant fitted to shear data (A from K_o), and γ = 0.337 is predicted, but it is wrong by about a factor of 3. P/ε is not reported.

**(v) Admitted failures:**
- "the present model overestimates γ (≃ 0.337)", attributed to the second-order truncation (p.27, p.30).
- Restricted to moderate anisotropy.
- Not valid when the mean flow acts only on triple correlations (rotation).

### Ref 2. Zhu, Cambon, Godeferd & Salhi 2019, JFM 866, 5 (HAL hal-02906456)
**(i) Model:**
- **"ZCG":** exact, fully angle-dependent linear SLT/RDT terms on a (k, θ, φ) grid with sixth-order finite differences (eqs 2.2–2.6, §3). The nonlinear transfer is the MCS degree-2 EDQNM projection (eqs 2.11–2.12).
- **"Hybrid":** adds Weinstock's return-to-isotropy relaxation, eq 2.13–2.15: T^(E) = T^(E)2 − φ^RTI(E − E^(2)), T^(Z) = T^(Z)2 − φ^RTI(Z − Z^(2)).
- **RTI rate (eq 2.14):** φ^RTI(k) = (1/5π) ∬ θ_kpq k³E(p)E(q)/(pqE(k)) (1−y²) dp dq. It is a scalar function of k and isotropic in direction.
- **Eddy damping:** the same isotropic η with A = 0.36 (App. A). The introduction notes that "a refinement of the EDQNM1 model can use an anisotropic eddy damping, or keep it similar to its form in HIT"; no form is given.

**(ii) Constants:** A = 0.36 only. The hybrid "does not require new adjustable parameters" (p.22).

**(iii) Results:**
- Linear limit: rotating shear at R = −5, −1, −1/2, −1/4, 0, compared with SLT (figs 6–12). MCS wrongly gives exponential growth for R = 0.
- Nonlinear: compared with the Salhi et al. 2014 DNS (fig 13).
- **Pure shear: ZCG saturates; Weinstock alone saturates; only the hybrid regrows**, with steady b13 = −0.14 (p.19).
- No numerical γ or P/ε is given. No curved shear.

**(iv) E1–E5:**
- E1 ABSENT.
- E2 ABSENT.
- E3 ABSENT: the relaxation rate is isotropic.
- E4 PARTLY: rotating shear at several Bradshaw/Rossby numbers, but constant gradients, no streamline-curvature history, no carried-rate test.
- E5 ABSENT as a mechanism; only "no new adjustable parameters".

**(v) Admitted failures:** exponential regrowth in pure shear is not obtained without the added RTI term (abstract; p.21–22). Any truncated-harmonic model wrongly gives exponential growth in the linear R = 0 case.

### Ref 3. Briard, Gomez, Mons & Sagaut 2016, J. Turbul. 17, 699 (HAL hal-01429646)
**(i) Model:** MCS unchanged (eqs 10–13, App. A eqs A5–A13). "Eddy-damping terms are kept isotropic … reasonable … in the absence of rotation … not including new free parameters" (p.5); eq A10 with A = 0.36. The justification on p.25: the damping is dominated by small scales, which return to isotropy.

**(ii) Constants:** A = 0.36. C_RTI ≈ 1.9 is a diagnostic, Π^(s) = −2εb in shear-released flow; it is not an input.

**(iii) Sustained shear:**
- γ = 0.33, independent of σ (1–4), S and Re_λ(0) (eq 29–30, figs 7–8, 10b). γ = 0.330–0.334.
- Asymptote S* = 2SK/ε = 20, independent of initial conditions for St ≥ 30.
- Table 1 data average: γ = 0.114 ± 0.037, b13 = −0.139 ± 0.027, S* = 17.1 ± 10.6.
- Implied P/ε (my derivation, not stated in the paper): P/ε = −b13·S* ≈ 0.215 × 20 ≈ 4.3, consistent with γ = 0.43 − 2/S* = 0.33.

**(iv) E1–E5:**
- E1 ABSENT. E2 ABSENT. E3 ABSENT.
- E4 PARTLY: shear applied then released, and decay laws.
- E5 PARTLY: a parameter-free (A from K_o) prediction of γ and S* for homogeneous shear; mechanism different.

**(v) Admitted failures:** γ is "two to three times higher than common ones" (p.19). It is attributed to the truncation and to the linear transfers (p.20–21).

### Ref 4. Briard, Gréa, Mons, Cambon, Gomez & Sagaut 2018, J. Turbul. 19, 570 (HAL hal-02112204)
**(i) Model:** MCS (isotropic η, A = 0.36, App. 1 eqs A5–A6) extended to fourth-order harmonics (eqs 32–57); third-order Z terms were attempted (eqs 58–74). The fourth-order polarization tensor is assumed fully symmetric and trace-free.

**(iii) Results and the growth-rate argument:**
- **Growth rate:** "The exponential growth rate γ_E is also given by the largest eigenvalue λ_max of the linear operator" (eqs 26–28). With self-similarity, γ_th = 2λ_max(σ)/(σ+3): 0.358, 0.339, 0.346, 0.367 for σ = 1–4.
- Quadratic-anisotropy transfers are negligible (§2.5).
- Fourth order lowers γ from 0.33 to 0.28 and |b13| from 0.215 to 0.18 (§3.5).

**(iv) E1–E5:**
- E1 ABSENT.
- E2 PARTLY: maximum-eigenvalue selection of γ from the linear large-scale operator. No closure rate is chosen by maximising growth.
- E3 ABSENT. E4 ABSENT.
- E5 PARTLY: same as Ref 3.

**(v) Admitted failures:** γ = 0.28 "remains rather large"; the odd-order Z developments are "inconclusive" because the code cannot handle the equations.

### Ref 5. Yoshida, Ishihara & Kaneda 2003, Phys. Fluids 15, 2385 (LRA for homogeneous shear)
**(i) Model:**
- LRA equations for Lagrangian Q and response G with mean strain S_mn (eqs 14–24). Inertial-range perturbation Q = Q^(0) + Q^(1), G = G^(0) + G^(1) to first order in S T_L(k) (assumptions A-1 to A-4).
- **Isotropic response:** G^(0)(ξ), ξ = τ/T_L(k), T_L = ε^{−1/3}k^{−2/3}, with G^(0) → exp(−cξ).
- **Anisotropic response correction:** G^(1) = Y_ijmn S_mn (eqs 44, 46). It includes a P_ij k̂_m k̂_n S_mn term, so the decorrelation depends on wave-vector direction **through the mean strain**, not through R_ij.
- "No ad hoc adjusting parameters" (p.2386, §VII-B).

**(ii) Constants:** K_o = 1.72 (eq 29, LRA). Predicted A1 = −0.120, A2 = 0.009 ± 0.014 and C1 = 0.26 (eqs 63, 70). Measured: DNS A1 ≈ −0.15 to −0.16, A2 ≈ −0.40 to −0.48; experiments C1 ≈ 0.14. Setting G^(1) = 0 gives very different values (eq 79).

**(iii) Scope:** inertial-range anisotropy only, Q^(1) ∝ ε^{1/3}k^{−13/3}S. No energy growth rate, no P/ε, no b_ij.
- §VII-D: the earlier DIA forms (Leslie, Rubinstein et al., Yoshizawa) write Q^(1) = ∫_{−∞}^t ds G^E(k,t,s) C S Q^E (eq 81). This is a history integral weighted by an exponentially decaying response, applied to the first-order shear forcing.

**(iv) E1–E5:**
- E1 PARTLY (eq 81 form): an exponentially weighted history integral, but linear in S and with an isotropic response; not a renewal over full RDT responses G_ij(β).
- E2 ABSENT.
- E3 PARTLY: direction-dependent response via S_mn k̂_m k̂_n, not via n·R·n.
- E4 ABSENT.
- E5 PARTLY: a parameter-free LRA (K_o = 1.72 and the response function) used inside a shear analysis, but only for inertial-range constants, not P/ε or γ. No "rebirth at r·k" construct.

**(v) Admitted failures:** the theory disagrees with the data, attributed to finite inertial range (k_t/k_b ≫ 20 needed), zero modes and LRA inadequacy (p.2391–2393).

### Ref 6. Cambon & Rubinstein, "Anisotropic developments for homogeneous shear flows" (NASA NTRS 20080015736 preprint of Phys. Fluids 18, 085106, 2006)
**(i) Content:** purely kinematic and representation theory; no closure dynamics and no eddy damping.
- Directional/polarization decomposition (eqs 24–27) and its spherical-average representation, eq 38, with A = −15, B = 5 fixed by consistency.
- Single-H models are inconsistent (eqs 40–46), including Cambon et al. 1981, which has an "adjustable parameter" a(k,t).
- Short-time RDT: H^(e) = −(1/15)(−1 + (k/E)dE/dk)S t, H^(z) = −(2/5)S t (eq 51); b = −(4/15)S t (eq 67).
- Linear-response (LRA) long time: θ^(e), θ^(z) ∝ ε^{−1/3}k^{−2/3} (eqs 54–55).
- Realizability and SO(3) higher-order expansions (§6–7).

**(iv) E1–E5:** E1–E4 ABSENT. E5 ABSENT, apart from quoting the Yoshida LRA constants.

### Ref 7. Targeted search for direction-dependent eddy damping (searched with grep, not read)
- **Favier et al. 2011, quasi-static MHD (arXiv 1107.3435), App. A eq 33:** damping ϑ(k) = A[∫₀ᵏ p²E]^{1/2} with A = 0.355 from C_K ≃ 2.76A^{2/3}. Isotropic. The direction-dependent Joule damping is linear (the magnetic field), not part of the eddy damping.
- **Frederiksen & O'Kane 2023, EDMAC (arXiv 2306.06921):** "frequency-renormalized" damping η̃_k = η_k + cω_k²/η_k with Rossby frequency ω_k. Direction-dependent through the wave frequency, not through R_ij.
- **Unread notes (from the 2016/2019 introductions):**
  - EDQNM2 (Cambon & Jacquin 1989) keeps the Coriolis or mean-gradient linear operator inside the triple-correlation equation via Green's functions. The anisotropy enters through the linear operator, not through a stress-projected damping.
  - Weinstock 2013 uses an isotropic EDQNM plus an RTI rate (as described by Zhu et al.).
  - Clark & Zemach 1995 uses a scale-dependent relaxation rate and gets γ ≈ 0.33 (per Ref 3).

  I could not verify these three first-hand.
- **E3 verdict:** I found no damping proportional to k_i k_j R_ij or n·R·n anywhere searched.

### Not obtained (no lawful open copy found)
- Cambon, Jeandel & Mathieu 1981; Cambon & Jacquin 1989; Cambon & Scott 1999 (Annu. Rev.); Weinstock 2013 (JFM 727); Herring 1974; Clark & Zemach 1995; Sagaut & Cambon book.
- Cambon, Mons, Gréa & Rubinstein 2017 (Comput. Fluids 151, 73): the HAL record hal-01724827 has no deposited file; its only full-text link goes to ISTEX (institutional access), so it was not used.
- Bertoglio, Yoshizawa TSDIA and the Kraichnan anisotropic test-field model were not searched beyond what the papers above cite.

### Papers
| # | Citation | URL used | Local file (prior_b/) | Pages read / total | Open |
|---|---|---|---|---|---|
| 1 | Mons, Cambon, Sagaut 2016 JFM 788:147 | https://hal.science/hal-01276637/document | mons2016.pdf | 36/36 numbered pp + cover, all text incl. App. A and refs; figures seen only as captions/axis text | yes (HAL, CC-BY) |
| 2 | Zhu, Cambon, Godeferd, Salhi 2019 JFM 866:5 | https://hal.science/hal-02906456/document | zhu2019.pdf | 27/27 pp + cover, all text incl. App. A–B, refs; figures via captions | yes (HAL) |
| 3 | Briard, Gomez, Mons, Sagaut 2016 J Turbul 17:699 | https://hal.sorbonne-universite.fr/hal-01429646/document | briard2016.pdf | 27/27 pp, all text incl. App. A–B; figures via captions | yes (HAL) |
| 4 | Briard, Gréa, Mons, Cambon, Gomez, Sagaut 2018 J Turbul 19:570 | https://hal.science/hal-02112204/document | briard2019.pdf | all 30 text pp incl. App. 1–2; figures 1–5 not viewed (captions only) | yes (HAL) |
| 5 | Yoshida, Ishihara, Kaneda 2003 Phys Fluids 15:2385 | https://tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf | yoshida2003.pdf | 2385–2396 read in full incl. App. A; App. B (numerics) skimmed; refs p.2397 not read | yes (repository) |
| 6 | Cambon & Rubinstein, preprint of Phys Fluids 18:085106 (2006) | https://ntrs.nasa.gov/api/citations/20080015736/downloads/20080015736.pdf | cr2006.pdf, cr_png/ | pp 1–25 of 27 read as page images; pp 26–27 (references) not read; text extraction garbled. The journal version itself was not read | yes (NTRS preprint) |
| 7a | Favier, Godeferd, Cambon, Delache, Bos 2011 JFM 681:434 | https://arxiv.org/pdf/1107.3435 | favier2011.pdf | grep only (intro p.2, App. A eq 33); not read | yes (arXiv) |
| 7b | Frederiksen & O'Kane 2023 "Realizable EDMAC" | https://arxiv.org/pdf/2306.06921 | edmac2023.pdf | grep only (§7, App. A); not read | yes (arXiv) |
| – | Cambon, Mons, Gréa, Rubinstein 2017 Comput Fluids 151:73 | https://hal.science/hal-01724827 (record only) | none | 0 | no file on HAL |
| – | Cambon, Jeandel, Mathieu 1981; Cambon & Jacquin 1989; Cambon & Scott 1999; Weinstock 2013; Herring 1974; Clark & Zemach 1995 | none found | none | 0 | not open |
