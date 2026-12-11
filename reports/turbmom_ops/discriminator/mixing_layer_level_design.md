# Discriminator DESIGN: mixing layer in the k-width closure (energy level vs length)

Requested by the parent, 2026-12-11, for planner item `r61-heldout-attrib` (narrowed). Report stored verbatim below.

**Parent note (not part of the report).** The parent checked the key prior against the logs:
validation/turbmom_r74_kwidth.log lines 2 and 14-16 (C 0.1374, r_m 0.01101, sqrt(k)max/dU 0.147) and
validation/turbmom_r97_mixing.log lines 1-8 (K2 r_m 0.0137, sqrt(k)max/dU 0.173 inside the band 0.170-0.180).
R97 had already compared the k level with fig. 14, so the planner item's "never compared" was wrong (search before
reserving). Decision: no result is reserved. The R74 deficit is mostly the energy level; K2, the current k-width
closure, already has the measured level and is 2% below the DNS rate; its gap to 0.018 is a target choice. Run 1 is
kept on file for the R74 residual and not run, because R74 is superseded by K2.

---

DISCRIMINATOR REPORT  mode=DESIGN  commit=6325caf0e9c9a30d9af85f5032db3e51c08bfe2a
CLAIM: the slow mixing layer in R74/K2 is an energy-level error (#1 diffusion / #6 dissipation), not a length or coefficient error (#4/#5).

KEY PRIOR (committed logs, read before designing): R74 and K2 work as a natural experiment, because they differ mainly in C_D (0.837 vs 0.592 at solver level). Both obey r_m = 0.545·C_solver·sqrt(k_max)/dU to within 0.4%. R74: 0.01101/(0.1374·0.147) = 0.545. K2: 0.01369/(0.1457·0.173) = 0.543. So when the k level changes and the shape stays the same, r_m scales as sqrt(k). If R74 had the DNS level (0.170), it would give r_m ≈ 0.0127; with Bell–Mehta's level (0.180), 0.0135. So the energy level explains about 13 of the 21 points R74 is short of the DNS. About 9 points remain. K2 already has the DNS k (0.173) and r_m 0.0137, which is 2% below the DNS value 0.014. K2's deficit exists only against the experimental central value 0.018, so it is a question of which target is read, not of physics. Do not treat these numbers as an independent test of the level part: that part is already known.

RIVALS (for the remaining ~9 points in R74 and for the level itself):
- R1 (#6): the dissipation length is too short in the mixing layer. In D30 units (C_D 0.837) the DNS gives Λ = 0.68 δω ≈ 3.0 δm. R74 uses Λ = W ≈ 2.05 δm, about 1.46× too short. The wake ratio is 0.6–0.95. This fits the low k.
- R2 (#1): the k profile is the wrong shape. σ_k = 1 spreads k too narrowly compared with the velocity width, as HUNT #1 found (σ_eff < 1 at layer edges), so ν_t falls off too early.
- R3 (#4/#5): C·W is too small for the mixing layer. The a-priori sign goes the other way. DNS centreline ν_t = a1·k·δω/dU = 0.0474 δm·dU, which gives C_DNS = 0.116–0.135 depending on whether W_DNS is 2.4 or 2.07 δm. That is at or below R74's 0.1374, as in R71 (+45%).
- R4 (artefact): the width convention. Swapping in δω/2 for the mixing layer and in u_s/max|f′| for the wake, then recalibrating, moves r_m by an estimated −8% to 0%. This bounds the rival a priori, so I dropped the run.
- R5 (artefacts): the free-stream floor Kinf = 1e-8 at the k front; spatial vs temporal; δω/δm (4.44 for erf vs 4.8 in the DNS).
- R6 (target): the DNS value 0.014 comes from a low-Re_θ start from a boundary layer; experiments give 0.014–0.022.

DISCRIMINATING RUNS (R74 closure, sigma.mixing_layer_kl, r = 0.9, n 2401/4801, C 0.1374, C_D 0.8371 unchanged unless stated)
Run 0 (control and profile output): rerun R74 unchanged and log the k half-width/δω, δω/δm, W/δm, the centreline a1 and the integrated P/ε.
- R2 predicts a model k half-width/δω ≤ 0.90; the DNS values are 0.97 (TBL), 1.01 (FTBL), 1.05 (BM).
- R1 and R3 predict ≥ 0.95 ± 0.05 (digitising error).
Run 1 (DNS-k oracle, decisive): skip the k equation and prescribe k(η) = (1−r)²·k̂(ξ), with ξ = (η − η_g=0.5)/δ̂m.
- δ̂m = ∫g(1−g)dη is taken from the current iterate; k̂ = (u2+v2+w2)/2 from fig14 (TBL; repeat with FTBL and BM); k = Kinf outside |ξ| = 6.
- ν_t = C·sqrt(k)·W, W = 0.5∫|τ|dη / max|τ|.
- Metric: r_m. The noise estimate (±0.0005) comes from the spread over the three k̂ profiles plus a ±0.3 δm shift of the ξ origin.
Run 2 (dissipation-length diagnostic, tautology flagged): solve k with ε = C_D·k^1.5/(1.46·W). The 1.46 comes from D30's Λ, which uses the target rate r through ∫ε, so this run is not evidence for r_m. Metric: sqrt(k_max)/dU only.

| rival | Run 0 k half-width/δω | Run 1 r_m | Run 2 sqrt(k_max)/dU |
|---|---|---|---|
| R1 ε too strong | ≥0.95 | 0.0127±0.0005 | 0.170±0.008 |
| R2 k shape (#1) | ≤0.90 | 0.0140±0.0007 | wrong shape; level can overshoot |
| R3 C·W too small | ≥0.95 | ≤0.0125 | 0.170±0.008 |
| a-priori with DNS ν_t | — | 0.014–0.016 | — |

How the predictions were made:
- 0.0127 is the invariance law above with sqrt(k) = 0.170.
- 0.0140 assumes the DNS k shape restores the DNS shape factor.
- Equilibrium sqrt(k) ∝ Λ^½ would give 0.178 for Run 2; with transport I expect 0.165–0.178.

What each run separates:
- Run 1 separates R2 from R1 and R3 by 10%, about 2.5σ against ±4%. It separates R3 from the a-priori upper end by more than 3σ.
- Run 0 separates R2 from the rest only if the model's half-width is outside the DNS spread (±0.05).
- Run 2 separates R1 from "production or transport sets the level". Treat it as an assumption test of #6 only.

CONTROLS AND BASELINE:
- Run 0 must reproduce R74's r_m: 0.01117 (n2401) and 0.01109 (n4801).
- K2 control: rerun with R97's constants; it must give 0.01384 and 0.01376.
- Plane-wake S must stay at 0.0851, bit-identical (the oracles touch only the mixing layer).
- Grids n2401 and n4801 must agree within 2%.
- Kinf at 1e-8 vs 1e-6 must move r_m by less than 2%.
- State every number against R74 at the same r and n. Also give the scorecard standard-model r = 0.6 S row (0.06–0.11).
- Tautology check: the Run 1 k̂ is measured stress, independent of r. Run 2's Λ is not.

RESIDUAL AMBIGUITY:
- No −uv(ξ) or ε(ξ) profile is committed, so R3 cannot be tested directly with a prescribed ν_t, and Λ cannot be measured independently of r. Needed: the Rogers & Moser 1994 shear-stress and k-budget figures (dissipation and turbulent transport), or Bell–Mehta 1990 uv.
- Whether K2 has any deficit (vs 0.018) is a target question that no run settles.
- R1 and R3 give the same Run 1 outcome. Only Run 2 (flagged) or budget data separate them.

SEEN:
- validation/turbmom_r74_kwidth.log (r_m, W = 0.0024, sqrt(k) = 0.147, constants)
- validation/turbmom_r97_mixing.log (K2: r_m 0.0137, sqrt(k) 0.173)
- d30 wake log (DNS a1 0.344, k 0.0287, Λ/T 0.68, P/ε 1.35)
- r71 log
- My own arithmetic: the 0.545 invariance, W/δm ≈ 2.05 (= W/(r_m/9.5)), C_DNS 0.116–0.135, the 0.0127 estimate
- Data-only reduction (python3 -I, fig14 csv, k = sum/2): k_max 0.0288/0.0275/0.0374/0.0325 for TBL/FTBL/GTBL/BM; k half-width/δω 0.97/1.01/1.15/1.05; ∫sqrt(k)/(sqrt(k_max)·δω) 1.33/1.39/1.54/1.40
- data/mixing_layer_rogers_moser1994/README.md (δω/δm = 4.8)

NOT CHECKED: I ran no solver; the R74 profiles and the model's own δω/δm are unknown. I did not read the R97 audit, sigma.py beyond mixing_layer_kl, RESTART.md or lessons.md in full. The W_DNS used for C_DNS is assumed, not measured.
