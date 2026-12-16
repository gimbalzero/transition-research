# Discriminator DESIGN: R1 vs R4 for the D73 outer-layer excess, commit 2d8ef4d

Stored verbatim.

DISCRIMINATOR REPORT  mode=DESIGN  commit=2d8ef4d2c804265d02944505ce18b7ea6e81d6d2
CLAIM: ledger #93 H1 (middle+outer frozen-stress Q < −b) comes from R1 rather than R4.

PAPER FACT FIRST: under the D73 construction, Q < 0 holds exactly when l_P exceeds the measured ℓ = √(−uv)/S (stress-weighted, beyond ZPG). So no rival disputes H1. The rivals differ on two separate axes: (a) can a local closure absorb the excess, and (b) would a march show it. D74 mixed these two axes.

RIVALS
- R1: the excess is a single-valued function of local (β, Re_τ), and frozen Q is a valid estimate of what a march would show.
- R1′: the same, but the local parameter is H rather than β. This fits the SEEN Rkein data: Q tracks H 1.54→1.79.
- R4h: history. At matched (β, Re_τ), Q depends on the upstream path. This is the core of D73 §4's R4.
- R4m: estimator. A march's outer error has the opposite sign to frozen Q, or lies within the band. By D74 F1 this needs A3 or nonlinear drift.
- R5: forcing family. Top transpiration (Coleman), suction with zero vorticity (Kitsios, Rkein) and prescribed U_e (Bobke, Pozuelo) differ in extra strain and curvature.
- A1: the edge (δ99 from Ũ_e). A2: U⁺ scaling (U_e/u_τ), which inflates magnitudes compared across flows. A3: thin-layer imbalance (t12 F2 up to 0.52 by x −2.4). A4: a Coleman-specific artefact (inflow, low Re, forcing).

EXPOSURE AUDIT (git grep): every committed APG boundary layer is exposed for this quantity.
- Bobke and Rkein: Phase A.
- Coleman B: Phase B, t12 and the wildcard sketches.
- Coleman A at −3.0…−2.0 and C at −3.5/−3.0: t72 log lines 40–44.
- Kitsios: the R82 log lines 563–571 give the outer log-ratio bias B_out, P vs ZPG (positive = l_P too long): β1 +0.228 against ZPG +0.16–0.21, β39 +0.50. Also R84, R86 (self-similar solutions), D40 and D41.
- Unexposed: Coleman A columns x/Y −4.00…−3.55 (layout and t12 F1 only); the Gaussian bump (curvature and an FPG→APG confound); the converging-diverging channel (no edge).
- **No committed APG dataset is held out for R1 vs R4h.**

DISCRIMINATING RUNS (Q exactly as D73 §11)
Q = Σ_{M,O} ∫(S_eq⁺ − S_meas⁺) dy⁺ − ref(Re_τ), where
- S_eq⁺ = 2τ⁺/(1+√(1+4l_P⁺²τ⁺));
- τ⁺ = S_meas⁺ − uv⁺, clipped at ≥ 0;
- l_P⁺ = κy⁺D·min(τ⁺^p, 1 − y/(cδ99)).

DR1 (in repo, held out): Q on the Case A columns x/Y −4.00, −3.95, …, −3.55, where β ≲ 0.2 (dŨe/dx −0.0024).
- R1/R1′/R4h/R4m/R5: |Q| ≤ b, with b ≈ 1.0 (the Phase B −4.0 band terms at Re_τ ≈ 400).
- A4: Q ≈ −2 ± 1, like B −4.0, if the artefact is β-free.
- It separates A4 from the physics rivals by about 2b. It is a null control, not a decider.

DR2 (decisive for R1 vs R4h/R5; needs new data): Pozuelo et al. 2022, JFM 939 A34, constant β ≈ 1.4 up to Re_θ 8700. Compute Q at Re_τ ≈ 800 and ≈ 1250.

| Rival | Q at Re_τ 1250 | Q(1250) − Q(800) |
|---|---|---|
| R1 (+Re) | −2.1 ± 0.6 (Rkein x693 −2.69 scaled by 1.4/1.8) | −1.5 ± 0.8 (seen pair: m16n vs Rkein) |
| R4h | −1.0 ± 0.4 (Bobke near-equilibrium, β 1.1–1.6) | 0 ± 0.4 (b2n Re-flat) |
| R5 | as R4h (Bobke family) | as R4h |

R1 vs R4h is about 1.1 apart against about 0.7 combined. **It does not separate R4h from R5.** That needs a non-equilibrium layer in the Pozuelo/Bobke family at matched Re, for example the Pozuelo ramp.

DR3 (R4m, no history): the Principle's self-similar solution (R86 solver) at the station's β and Re_θ, against frozen.
- Δ_m = {[U(δ99) − U(y⁺100)]_model − [same]_DNS}/U_e, minus its ZPG value.
- Δ_f = Q·u_τ/U_e.
- R1, R4h, R5: Δ_m/Δ_f ∈ [0.5, 1.5]. This is my estimate: the fixed-u_τ mapping is about 10% (D71), plus u_τ coupling.
- R4m: Δ_m/Δ_f ≤ 0.
- u_num: the dx pair, within 2%.
- Held out on Pozuelo. On Kitsios it is SEEN: R86 gives the model profiles fuller (H 1.475 vs 1.574; 1.914 vs 2.315), which already strains R4m.

Dropped: Q with the thin-layer balance stress on Case B (A3). Its expected shift (if F2 is a relative stress mismatch, which I did not check) is below the margins at −3.5…−2.5. It separates nothing beyond the noise.

CONTROLS AND BASELINE
- The Phase A ZPG rows must reproduce bit-identically.
- DR1 null.
- On the same stations, the same Q with the literature Cebeci–Smith (0.0168 U_eδ*) and Escudier (0.09 δ99) outer lengths, each with its own ZPG reference. These are not the Principle-hybrid "esc"/"cs" options.
- No scorecard row applies.

RESIDUAL AMBIGUITY
- R1′ vs R4h: an H-collapse is consistent with both.
- R4h vs R5: needs the non-equilibrium partner above.
- Data that would separate them: Pozuelo 2022 profiles (papers.md says no open link was found), Gungor/Maciel non-equilibrium APG DNS, and the KTH NACA4412 wing-section statistics. Availability is unverified for all three.
- **Likely outcome:** DR1 is decided (null). DR3 probably goes against R4m. With repository data alone, R1 vs R4 will not be decided; with Pozuelo it is about 50–60% likely.
- The SEEN hints conflict. Rkein's rising branch (β 2.7–2.9: −1.6/−2.5) differs from its falling branch (−4.2/−4.5), but Re_τ also differs. Kitsios β39 shows an excess at equilibrium.

SEEN (read only; nothing computed on any proposed case)
- The Phase A, Phase B, t72 and layout logs.
- The R82 log lines 563–571, the R86 log, the D40/D41 Kitsios lines, the t12/diag_t12 logs, and Rkein cases.csv.
- A python3 print of the Coleman A/B/C column x ranges (start −4.00).

NOT CHECKED
- What F2 is defined as.
- Case A's C_f and β at −4.0.
- Pozuelo's Re_τ range and whether its data are available.
- Whether the wildcard sketches touched the Case A upstream columns (the judge says bubble-only).

Files:
- /home/user/transition-research/validation/turbmom_d73_phaseA.log
- /home/user/transition-research/validation/turbmom_d73_phaseB.log
- /home/user/transition-research/validation/turbmom_outer_length_apriori_r82.log
- /home/user/transition-research/validation/turbmom_selfsimilar_r86.log
- /home/user/transition-research/validation/turbmom_d72_t72.log
- /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/sketches/diag_t12_upstream.log
- /home/user/transition-research/reports/turbmom_ops/papers.md (line 735: Pozuelo)
