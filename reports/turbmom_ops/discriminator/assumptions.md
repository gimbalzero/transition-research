# Assumption ledger (the current state of the theory)

Every closure assumption of the current k–L (D7) rule and its free-shear extensions. Each one is a hypothesis the
equations do not supply. Update the Status and Evidence columns after every HUNT, assumption test or failed law
test. A derivation (paper first) cites the assumptions it uses by number. A new assumption is added here before it
is used.

| # | Assumption | Physics behind it | Holds (evidence) | Breaks or strained (evidence) | Status |
|---|---|---|---|---|---|
| 1 | Turbulent energy is carried by gradient diffusion ν_t/σ_k ∂k/∂y, σ_k = 1 | eddies mix k down its gradient like momentum | wall flows' drag (scorecard) | DNS active energy rises into the Couette core while model k stays flat (D35, R98); a core ν_t multiplier moves Couette by only 0.6 point (R99 R4, reading A) | untested decisively |
| 2 | The dissipation length has a wall branch 2.86y (D7) | log layer: k⁺ = 4.17, ε = u_τ³/κy | DNS to y/h ≈ 0.4 in channel, pipe, BL, Couette (D33–D36) | Couette core: active length 15–27% above 2.86y beyond y/h 0.4 (D36, R99) | holds near walls |
| 2b | The dissipation length has an outer cap (1/Λ² = 1/(2.86y)² + 1/L_c²) | eddies cannot exceed the layer | BL: L_c 0.55–0.57δ, Re-independent (D33) | channel and pipe L_c rises with Re (D34); Couette has no cap; removing it recovers 8.3–8.9 drag points (R99 R1) | **broken in Couette**; not universal. D37: L_c,a is exactly the outer mixing-length departure × (P/ε)^¼ (E1); the channel/pipe 1.30 is entirely the outer velocity gradient (E5) |
| 3 | Transport length = ½ dissipation length near walls; share Φ = ½/(1+0.175Λ/y) (K2) | D7 split; 0.175 calibrated (R97) | jets (R97) | wake and mixing layer regress (R97 audit) | strained; 0.175 calibrated |
| 4 | One coefficient C for all free-shear layers | one eddy structure | — | ν_t/(√k T): mixing layer 0.06, wakes and plane jets 0.10–0.13 (D30) | strained |
| 5 | Outer length = stress-weighted width T (G for round flows) | the layer's own scale | — | Λ/T ranges 0.61–1.34 across free layers (D30) | strained |
| 6 | ε = C_D k^1.5/Λ with one C_D in every flow | energy cascade at the large-eddy rate | wall log layer | — | untested off-wall |
| 7 | Near-wall damping by y* = y√\|τ\|/ν (R87) | viscous blocking scales with the local stress | wall flows | — | holds where tested |
| 8 | Production = ν_t (dU/dy)²; normal-stress production only through c_n in still-air jets | shear-dominated layers | — | — | untested |
| 9 | The attached hierarchy of a wall ends only where the total stress changes sign (λ_top = y₀; ∞ if no zero); plane linear-stress flows are similar in y/λ_top, so L_c = c_L y₀ (D37) | one-sign attached eddies; linear stress forces I(s) = s, λ_top = y₀ (D37 H1) | channel (calibration, c_L 0.94–1.01), Couette (no cap) | pipe −25%, ZPG BL, APG (SEEN; attributed to #10, #11) | **frozen test pending: KKH CP3, L_c,a/y₀ = 1.04 (0.89–1.21)** |
| 10 | Axisymmetric convergence of energy import shortens the pipe's active length (larger outer dU/dy) | axis import (1+m)× (D37 E4) | sign: pipe ε at y/R 0.9 is 1.39× channel's | not derived to a number | hypothesis |
| 11 | A free intermittent edge or an outer stress peak ends the hierarchy before τ → 0 (BL, APG) | D33 intermittency; Kitsios APG | — | not derived to a number | hypothesis |
