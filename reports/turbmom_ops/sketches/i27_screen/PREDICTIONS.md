# I27 screen and anomaly-1 check: frozen predictions

Sketch lane, screen-grade only (owner approval 2026-12-20). Branch `claude/i27-screen`, cut from origin/main at
f786142. This file is committed and pushed **before any computation**. Every number produced under it is
screen-grade and is never evidence, never on the scoreboard, never in the README.

## Task A: I27 first kill screen (copied verbatim from `reports/turbmom_ops/ideas/scout_2026-12-19.md`)

**Cheapest decisive first screen (about 2–3 h, committed data, no solver on the rule).** Compute ω₀ᵢ on the measured mean profiles. Declare these predictions before running:
- **P1, attached controls must all give ω₀ᵢ ≤ 0:** channel DNS Re_τ 550 and 2000, Couette, Schlatter ZPG, Bobke m18n, Mehta mixing layer, plane jet, wall jet.
- **P2, sharp lips:** D&S α0 and α6 at 0–0.3 L_b give ω₀ᵢ ≤ 0. The LDV data are sparse, so use a spline and flag it.
- **P3, thin flows:** Coleman A–C, the bump and conv-div give ω₀ᵢ ≤ 0 at every station.
- **P4, smooth flows:** at least 80% of the 27 smooth flows have ω₀ᵢ > 0 somewhere in 0–1 L_b. **The curved step (ΔU/U_c 2.38, ratio 2.29) must split from D&S α6 (2.36, ratio 1.06).**
- **P5, ordering:** Spearman(ratio_l, bubble-integrated ω₀ᵢ⁺) ≥ +0.5 over n 33, and ≥ +0.4 within Xiao.

Predicted outcome: survive with P ≈ 0.3. The likeliest failure is that wall confinement makes Coleman absolutely unstable, or that the hills' young-layer backflow is too weak.

**Kill condition.** Any of: P1 fails anywhere outside y⁺ 30, which kills the bit-identity; the on/off split misclassifies more than 20% of smooth flows or any sharp or thin flow; the curved-step / D&S α6 pair is not split; or P5 is below +0.3. A step's young layer coming out absolutely unstable (I22's failure mode) counts under "any sharp flow misclassified".

Method, as the charter states it: ω₀ᵢ is the absolute (pinch-point) growth rate of the local cross-layer mean
profile, computed from the Orr–Sommerfeld equation with the base closure's ν_t, with the real wall boundary
condition, in the frame of the solid boundaries. Sparse D&S LDV data are splined and flagged.

Solver validation is done before any flow is touched: the inviscid tanh mixing layer U = 1 + R·tanh(y) must give
the convective/absolute boundary at R ≈ 1.315 (Huerre & Monkewitz 1985). (The task prompt wrote "2R ≈ 1.315";
the published threshold is R = 1.315, i.e. ΔU/Ū = 2R ≈ 2.63, as the charter's anomaly 4 also states. I validate
against R = 1.315.) Grid sensitivity is checked at two resolutions.

Task B's decision rule is added to this file, in a separate commit, before Task B is computed.
