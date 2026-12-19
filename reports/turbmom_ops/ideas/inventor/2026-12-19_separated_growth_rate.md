# Inventor: separated-layer growth rate

INVENTOR REPORT  blocker=what declared flow quantity sets the growth rate of a separated shear layer  commit=ebbcac5

**Bottom line.** None of the mechanisms I examined survives as the declared quantity that sets the rate. All are killed by screens I froze before running them. Every number below is **screen-grade (SG)**. None may appear in a result, the README or the scoreboard.

The screens do sharpen the blocker into a three-tier fact with a clean dose-response, and they rule out the obvious mean-flow explanations.

**Files and commands.** Nothing in the repository was edited.
- Everything is in `/tmp/claude-0/s/755704392552/scratchpad/inventor_sep_rate/`.
- `PREDICTIONS.txt` holds the frozen predictions plus addenda 1–6. Each addendum was written after the previous screen ran and before the next script was written.
- Scripts and logs: `screens.py`, `screens2.py`, `screen3.py` … `screen7.py`, `mehta.py`, each with its `.log`.
- Run each as: `OMP_NUM_THREADS=1 /home/user/transition-research/.venv/bin/python -I <script> /home/user/transition-research`
- **Post hoc item:** `screens2.py` is the one post hoc analysis. It is an anomaly hunt, and it is labelled as such.

**Data.**
- Core five, already SEEN: D&S α0/α6, Greenblatt hump PIV, Bentaleb curved step, Krank hill Re 10595.
- Fresh to this blocker: Krank Re 5600, Uzun hump WRLES, Coleman TSB A/B/C, Xiao 29 parameterised hills (21 main bubbles), Uzun–Malik Gaussian bump DNS, Laval converging–diverging channel, Balakumar hill.
- No vault or held-out data was used.

**Metric.** All screens use the same station measures and window as `c2_origin_screen.py`.
- ratio_l = (dl_pk/dξ per ΔU/U_c) divided by the closure's own G = 0.00777. ratio_ω is the same for δ_ω.
- Coordinates are x and y, with ξ measured along x.
- The 29 Xiao cases include 8 α=0.5 cases whose first bubble is the small crest bubble. They give garbage slopes and were excluded from every Xiao statistic, leaving the 21 main bubbles.

## Sharpened facts (SG)

**1. The canonical free mixing layer sits between the two families.** From `mehta.log`, Mehta's r 0.5 layer grows:
- l_pk at 1.18–1.47× the closure's own G (about 1.27×);
- δ_ω at 1.43× the closure's own rate;
- with ρ_uv 0.44–0.52.

So the closure's own mixing layer is about 25–30% slower than the measured one. Relative to the real mixing layer:
- sharp lips are about 0.8×, not 1.0×;
- smooth deep-bubble separations are about 1.2–2.6×.

Any derivation must say which reference it is consistent with.

**2. There are three tiers, not two.** Values are ratio_l against the closure's own G.

| Tier | Flows | ratio_l |
|---|---|---|
| Thin, near-wall bubbles | Coleman A/B/C | 0.56 / 0.52 / 0.29 |
| | Gaussian bump | 0.79 |
| | Converging–diverging channel | 0.95 |
| Sharp lips | D&S α0 / α6 | 1.02 / 1.06 |
| Deep smooth bubbles | Uzun hump / PIV hump | 1.51 / 1.72 |
| | Balakumar hill | 1.78 |
| | Krank hill (5600 / 10595) | 2.07 / 2.21 |
| | Curved step | 2.29 |
| | Xiao hills | 1.39–3.27 |

**3. There is a dose-response in one geometry family.** In the Xiao hills, ratio_l rises with the hill-width factor α (gentler hill): median 1.39 at α 0.5, 1.67 at 0.75, 2.12 at 1.0, 2.55 at 1.25, 3.04 at 1.5. Spearman is +0.92 over n 21. Channel height and flat length have little effect. This is the cleanest lever for any future screen.

**4. Turbulence-structure quantities co-vary with growth; mean-flow quantities tested do not.**
- ρ_uv = −uv/√(uu·vv) at the peak: Spearman +0.60 over n 33. Sharp lips 0.45–0.50 (equal to Mehta); smooth 0.53–0.64. The converging–diverging channel (0.79, slow) breaks it.
- Low-side turbulence T_lo: Spearman +0.82 over n 33.
- Both are internal effects, not inputs (see C4).

## SUMMARY

| # | Candidate | Screen | Predicted | Screen result (SG) |
|---|---|---|---|---|
| C1 | Kinematic stretching by deceleration (exact) | corrected R_l, R_ω ≤ 1.3 | partial or kill | **KILLED.** R_l 2.12 → 2.34, R_ω 1.62 → 1.94: the step decelerates *more* (e·L_b/U_c 0.38–0.42 vs 0.13–0.18) |
| C2 | Extra-strain amplification 1 + α·e/S (Bradshaw) | α set on curved step; others within [0.75, 1.33]; Xiao Spearman ≥ 0.3 | borderline | **KILLED.** α = 187; D&S pred/meas 3–4; Xiao Spearman −0.14 (+0.14 on main bubbles) |
| C3 | Wall descent under the layer, ratio = 1 + 3.56·w (post hoc, then blind) | bump and converging–diverging channel within [0.67, 1.5] | I bet kill (P 0.65) | **KILLED.** Bump pred/meas 2.32, channel 1.81; hills pass (Balakumar 0.95). Xiao Spearman +0.89 was post hoc |
| C4 | Recirculated low-speed-side turbulence | Spearman ≥ 0.4, then cause-or-effect test Q | survive 0.35, then kill 0.6 | **Survived as a correlate** (+0.82, n 33). **KILLED as a cause:** Q flat (+0.02); smooth flows 0.87 vs sharp 1.07 |
| C5 | Pressure-supported stress, −uv_pk ≈ h_c·dP/dx (exact x-momentum from wall to peak) | Spearman(ratio_l, σ_p) ≥ 0.4, and D&S σ_p < smooth | survive 0.4 | **KILLED** (+0.34, n 12). It does separate the core five (Π ≈ 0 sharp, 0.7–1.0 smooth), but the Uzun hump (pressure plateau, 1.51) and Coleman (Π 1.7–2.4, slow) break it |

Also screened and killed, in brief:
- **C6, layer curvature.** K = U_c·κ/S is 0.002–0.02, too small for any Bradshaw β of about 10. In Xiao it has the *wrong* sign: Spearman −0.72, so destabilising curvature goes with slower growth.
- **C7, flapping.** The signature would be lower ρ_uv on smooth flows; they show higher (0.62 vs 0.48). Detachment sharpness on Xiao gives Spearman −0.28, which misses the −0.3 bar. Thin bubbles have blunt detachment yet grow slowly.
- **C8, high-speed-side turbulence T_e.** It formally passes the median test (0.074 vs 0.034). But the curved step has T_e 0.037, the same as D&S, with ratio 2.29, and the Xiao Spearman is −0.07.
- **C9, incoming θ_s/L_b** (Stella's δ_e/h). Non-Xiao Spearman −0.48 passes; Xiao +0.19 fails the frozen rule. θ_s is also ill-defined in channel-type hills.
- **Frame artefact.** Layer inclinations are |dy_m/dx| ≤ 0.15, so rotating to layer axes changes l by about 5–10% at most. This cannot produce a factor of 2.

---

## CANDIDATE 1: kinematic stretching by mean deceleration (exact, no constants)

**Mechanism.** The thin-layer continuity equation gives ∂V/∂y = −∂U/∂x. A layer carried at U_c through a decelerating stream has its material lines normal to the flow stretched. So its thickness grows by dδ/dx|kin = δ·(−dU_c/dx)/U_c on top of the turbulent spread. Smooth separations sit in adverse pressure gradient, so they might grow faster for this purely kinematic reason.

**Field form.** dl/ds = G|ΔU|/U_c + l·(n·S·n)/U_c along the dividing surface, with n the layer normal (the D86 chord) and n·S·n the normal strain. This is Galilean-invariant and needs no switch. 1-D rows have no along-flow strain, so they are identical by construction.

**Constants.** None new. G is the closure's own value (derived).

**Constraints.**
- R1, R2, R10 and R11 hold.
- It is a transported length, so it risks resembling the streamline-transport negatives. It escapes them as a kinematic term, not a lag.

**Screen (frozen).** Subtract ⟨q·e/U_c⟩ from each slope. Survive if both corrected ratios are ≤ 1.3; kill if either is ≥ 1.5.

**Result. KILLED.** In the window the step decelerates more than the hills: e·L_b/U_c is 0.38–0.42 on D&S, against 0.13 (Krank) and 0.18 (curved step). The correction *widens* the gap: R_l,A 2.34, R_ω,A 1.94. The roof-angle pair is the internal control: α6 has more APG than α0, yet grows the same.

**Weakest point.** None remains; the sign is wrong.

## CANDIDATE 2: extra-strain amplification (Bradshaw 1973)

**Mechanism.** In a decelerating layer the normal-stress production −(uu−vv)·∂U/∂x adds to the shear production. Its relative size is ε = e/S. Bradshaw's extra-strain rule turns this into l/l0 = 1 + α·ε, with α about 10.

**Field form.** ε = (n·S·n)/|S| at the layer centre. To be R1/R2-clean the sign must come from ∇p·ΔU⃗, not from the streamline direction.

**Constants.** α is fitted, or chosen from Bradshaw.

**Screen (frozen).** α set on the curved step alone. Kill if any other core flow has pred/meas outside [0.75, 1.33], or if the Xiao Spearman is < 0.3.

**Result. KILLED.**
- ε is larger on D&S (0.012–0.016) than on the curved step (0.007) or the hill (0.0006).
- α comes out at 187; D&S pred/meas is 2.97–3.85.
- Xiao Spearman is −0.14 on all cases and +0.14 on the main bubbles.

## CANDIDATE 3: wall descent beneath the layer (the bubble opening under the layer)

**Mechanism (proposed after seeing the data).** If the wall keeps falling away under a separated layer, the recirculation region beneath it deepens, and the layer's lower side is free to grow into new room. At a sharp step the wall is flat after the lip; on hills, curved steps and humps it keeps descending.

**Field form.** w = −dy_wall/dξ beneath the layer. To be R2-clean it would have to be d(h)/ds, the divergence between layer and wall. Needs the nearest-wall point and the layer direction.

**Constants.** k_w (fitted): 3.56, set on the curved step.

**Constraints.**
- Raw w is frame-dependent: it is measured against x.
- The frame-free d(h)/dξ fails across families: Coleman has d(h)/dξ +0.07–0.12 and is slow; the Uzun hump has +0.36 and gives 1.51.

**Screen.**
- Post hoc correlation (not a pass): Xiao Spearman +0.89.
- Blind screen frozen in addendum 1: the Gaussian bump and the converging–diverging channel within [0.67, 1.5].

**Result. KILLED.**
- Bump: w 0.236, predicted 1.84, measured 0.79.
- Converging–diverging channel: w 0.200, predicted 1.71, measured 0.95.
- Balakumar hill passes (0.95). The Xiao α 0.5 main bubble (w 0, ratio 1.39) is also a miss.
- My frozen rival G ("thin bubbles grow below the closure's own rate whatever w is") held.

## CANDIDATE 4: turbulence recirculated to the low-speed side

**Mechanism.** The free-stream-turbulence effect, applied to the low-speed side. Fluid returned by the reverse flow from the reattachment region is turbulent, and external turbulence raises mixing-layer growth. Short smooth bubbles would recirculate more.

**Field form.** Needs a transported turbulence quantity in the bubble, which is non-local. It is not available to an algebraic closure (an R9 risk).

**Constants.** One coupling constant (fitted).

**Screen 1 (frozen).** Spearman(ratio_l, T_lo) ≥ +0.4 over all flows, where T_lo = √k/ΔU at the reverse-flow minimum, and smooth T_lo must exceed sharp T_lo.

**Result 1. SURVIVED.** Spearman +0.82 (n 33); +0.88 non-Xiao; +0.62 in Xiao. Smooth 0.113 vs sharp 0.086. There is one counter-pair: curved step 0.093 at 2.29 against D&S α6 0.095 at 1.06.

**Screen 2 (frozen, cause or effect).** Q = T_lo/(√(−uv_pk)/ΔU). A cause predicts that Q rises with growth.

**Result 2. KILLED as a cause.** Q is flat (Spearman +0.02). Smooth flows carry *less* low-side turbulence per unit of their own stress (0.87 vs 1.07). T_lo is the image of a layer that carries more stress per ΔU². It is not an input.

## CANDIDATE 5: pressure-supported stress (reattachment pressure recovery)

**Mechanism (exact consequence).** Integrate the x-momentum equation from the wall to the stress peak:

−uv(y_c) = τ_w-term + ∫₀^{y_c} (U∂U/∂x + V∂U/∂y + ∂P/∂x + ∂uu/∂x) dy

In a slow recirculation the pressure term dominates. So −uv_pk ≈ h_c·dP/dx, and geometry-imposed pressure recovery would force a larger stress, and hence a larger l. The only closure assumption is that the convective terms in the bubble are small.

**Field form.** h_c is the distance from the stress peak to the wall; dP/dx is the wall-pressure gradient along the layer. Both are flow-state quantities, and no switch is needed.

**Constants.** None if it is used as a stress floor; one if it is blended.

**Screen (frozen).** Spearman(ratio_l, σ_p) ≥ +0.4, with σ_p = h_c·dP/dx/ΔU², and D&S σ_p below the curved-step/Krank median. Xiao is excluded because no pressure is committed for it.

**Result. KILLED.** Spearman +0.34 (n 12).
- It does explain the core contrast: Π = h_c·dP/dx/(−uv_pk) is −0.08/+0.32 on D&S and 0.70–0.98 on curved step, Krank and hump PIV.
- The Uzun hump sits on a pressure plateau (σ_p −0.0004) yet grows 1.51×.
- Coleman's stress is fully pressure-supported (Π 1.7–2.4), yet those layers grow 0.3–0.56×.
- Krank 5600 and 10595 differ 2.7× in σ_p at the same growth.

**Weakest point.** C_p files and station windows. The hump PIV and the Uzun hump disagree on σ_p (+0.0116 vs −0.0004).

## RANKING (chance of surviving the next screen × rows it could move)

Nothing survives, so this ranks what is worth one more look.

1. **C5, as a partial truth.** It is the only exact mean-momentum consequence that separates the five core flows. Cheap re-check, predicted kill: recompute σ_p from the Uzun hump's own column pressure (`p` in `columns_retheta5000.csv`) rather than the wall C_p file. If σ_p on the Uzun hump stays ≤ 0.002, it is dead. It could move every separated row.
2. **The C4 and ρ_uv correlates.** These are a diagnosis, not a law: smooth deep-bubble layers carry more stress per ΔU² and per k than a free mixing layer. A mean-flow-only algebraic length cannot see that. The one thing to check next: does ρ_uv at the *first* window station (before the layer has developed) already predict growth? If yes, it is an inherited upstream state (APG-conditioned turbulence), which points toward a transported or history quantity. That would collide with the streamline-lag negatives (Results 14, 15, 41, 48, 50).
3. **C3, C1, C2, C6–C9.** Dead on committed data.

**What a derivation would need.**
- A declared or flow-state quantity that:
  - is neutral (ratio about 0.8 of the canonical mixing layer) at a sharp lip with a flat floor;
  - goes *below* the closure's own rate for thin near-wall bubbles (Coleman, bump, converging–diverging channel);
  - rises monotonically with hill width in the Xiao family.
- It must leave 1-D rows untouched.
- It must state which reference it calibrates against. The closure's own mixing layer is about 1.27× (l) and 1.43× (δ_ω) slower than Mehta's.
- The Xiao 21-case family is the natural declared dose-response for a fit-once constant, with the core five, the bump, the converging–diverging channel and Coleman held as tests.
- No quantity built from mean deceleration, curvature, wall geometry, incoming θ, edge turbulence or local pressure gradient does this (nine forms examined). The evidence points to the turbulence state the layer carries: higher stress per ΔU² and higher ρ_uv. Either it is inherited from the pre-separation APG history, or it is set by the bubble as a whole.
- **Owner-level question:** if that holds, a purely algebraic mean-flow length cannot close separated layers. Should this be accepted, which would mean a transported quantity, which is a change of foundation?

## PAPERS
- Mehta, R. D. 1991, Exp. Fluids 10, 194–204. Committed in `data/mixing_layer_mehta1991`; its δ′ slope is used.
- Stella, Mazellier & Kourta 2018, "On scaling of mass entrainment in separated shear layers", https://arxiv.org/abs/1811.05025. Basis for C9; not re-read here.
- Wu, Meneveau & Mittal 2020, JFM 883 A45, https://arxiv.org/abs/1908.10473. Only the abstract was seen. A search snippet says turbulent-separation-bubble shear-layer growth matches plane mixing layers. That may conflict with Coleman's slow growth here, possibly through different measures; not checked.
- Simpson 1996, Prog. Aerosp. Sci. 32, 457–521, https://archive.aoe.vt.edu/simpson/aoe6154/Prog%20AeroSci_%20AspectsOfTBLSeparation.pdf. Cited via the prior-art report: "the step's low-speed side is highly turbulent; flapping".
- Bradshaw, P. 1973, *Effects of streamline curvature on turbulent flow*, AGARDograph 169. Cited from memory for β about 10 (C2, C6); not read.
- Dandois, Garnier & Sagaut 2007, JFM 574, 25–58. A search showed it only as a smooth-ramp separation reference; no growth number was seen.
- Datasets, all already registered: Driver & Seegmiller 1985; Greenblatt et al. 2006; Bentaleb et al. 2012; Krank, Kronbichler & Wall 2018; Uzun & Malik 2017/2018 (hump); Coleman, Rumsey & Spalart 2018; Xiao, Wu, Laizet & Duan 2020; Uzun & Malik 2022 (Gaussian bump); Marquillie, Laval & Dolganov 2008 / Marquillie et al. 2011; Balakumar 2015.

Sources (web): [arXiv 1811.05025](https://arxiv.org/pdf/1811.05025), [arXiv 1908.10473](https://arxiv.org/abs/1908.10473), [Simmons et al. 2024 JFM](https://core-prod.cambridgecore.org/core/services/aop-cambridge-core/content/view/4562BC8BFF513CF0395A6725AB2BCB12/S0022112024008243a.pdf/experimental-characterization-and-similarity-scaling-of-smooth-body-flow-separation-and-reattachment-on-a-two-dimensional-ramp-geometry.pdf), [Dandois et al. 2007 JFM](https://resolve.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/numerical-simulation-of-active-separation-control-by-a-synthetic-jet/CE8378AA755C907FDF4537E18B9C7110), [Simpson 1996](https://archive.aoe.vt.edu/simpson/aoe6154/Prog%20AeroSci_%20AspectsOfTBLSeparation.pdf).
