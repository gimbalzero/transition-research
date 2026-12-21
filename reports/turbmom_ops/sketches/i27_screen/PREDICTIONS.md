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

## Addendum 1: Task A implementation (written after the tanh validation, before any flow is computed)

Validation (`validate_tanh.py`, `.log`): the threshold comes out at R_t = 1.313–1.319 for Re 1000/4000, N 80/120 and
lid ±12/±16, which is 0.3% or less from 1.315. The solver is accepted.

Method choices, fixed now:
- **ν_t (disclosed deviation from the charter).** The charter asks for the base closure's ν_t. On a separated station
  the Principle's ν_t is not an algebraic function of the local profile; it needs a field solve, which this
  data-only screen does not run. I use the measured eddy viscosity as a proxy: ν_t = max(0, −uv·U′/(U′² + (0.05·max|U′|)²)),
  smoothed with a GCV smoothing spline. ν_T = ν_mol + ν_t, with ν_mol taken from each dataset's Reynolds number.
- **Profile.** It runs from the wall to the station's U-maximum y_cut, the same cut the inventor screens use (h = y_cut − y_w).
  Above y_cut, U is held at U(y_cut) and ν_t is tapered by a Gaussian of width 0.1h. A lid sits at y_w + 2h, with
  φ = φ′ = 0 there and at the wall. U and U″ come from a GCV smoothing spline. Velocities are in the frame of the
  stationary walls. D&S LDV profiles are sparse: the same spline is used and every D&S number is flagged SPLINE.
- **Controls (P1).**
  - Channel Re_τ 550 and 2000: both walls (the profile is mirrored).
  - Couette Lee & Moser R0500: both walls, in the mid frame. A temporal bound is frame-free.
  - Schlatter–Örlü ZPG: the highest Re_θ file.
  - Bobke m18n: the stored station nearest the middle of its x range.
  - Mehta: the last station of SHL02_C01. Plane jet: van Reeuwijk & Holzner 2014 fig. 4(b,c), mirrored, in the frame of the ambient fluid.
  - Wall jet: ERCOFTAC case 055 at x/b = 100.
  - Free flows: the data range is extended at constant U by the data half-span on each side, with lids at the ends.
- **ω₀ᵢ.** If the temporal maximum over real α (α·δ_ω/2 in 0.05–2.5) is ≤ 0, ω₀ᵢ ≤ that maximum < 0, and no saddle
  search is made. Otherwise ω₀ᵢ is the saddle reached from the temporal maximum with starts α_i = −0.3α_r and −0.7α_r,
  keeping the higher. The Briggs–Bers pinch condition is not checked separately.
- **Normalisation.** ω₀ᵢ⁺ = ω₀ᵢ·δ_ω/ΔU at the station.
- **Resolutions.** N = 80 on every station. N = 120 on every station with ω₀ᵢ⁺(N80) > −0.05, plus one station per
  flow. Classification uses N = 120 where it exists; a sign change between N 80 and N 120 is flagged UNRESOLVED.
- **Stations.**
  - The inventor screens' station sets for D&S, the humps, the curved step, the Krank hills, Coleman and Xiao (21 main bubbles).
  - The bump (L_b 0.321), conv-div (L_b 0.837) and Balakumar (L_b 5.267) fields: 12 stations evenly spaced in 0 < ξ ≤ L_b.
  - "Somewhere in 0–1 L_b" means any station with 0 < ξ ≤ L_b and ω₀ᵢ > 0. For P2, 0 < ξ ≤ 0.3 L_b. For P3, every station with 0 < ξ ≤ L_b.
- **P5.** I = ∫₀^{L_b} max(ω₀ᵢ, 0)/ΔU dξ (trapezoid over stations), dimensionless. The set is the inventor's
  n 33 (screen5: 12 non-Xiao + 21 Xiao), with ratio_l from `screens.py` / screen5. Ties at I = 0 are kept (Spearman with ties).
- **P1 fail** means ω₀ᵢ > 0 with the eigenfunction |φ| peak at y⁺ > 30.
- **Verdicts** are read literally against the frozen P1–P5 and kill text above. Curved step vs D&S α6: "split" means
  the curved step is ON (P4 sense) and α6 is OFF (P2 sense).

## Task B: thin-bubble growth-measure rule (frozen before computing)

Question: is the slow tier (thin bubbles at 0.29–0.95× the closure's G) a real growth property, or an artefact of the measure?
- **Flows.** Coleman A, B, C, the Gaussian bump DNS and the conv-div channel. Stations: the inventor's (Coleman), and
  field columns with stride 4 (bump) and 2 (conv-div), as in screen5. Window 0.1 ≤ ξ/L_b ≤ 0.75 (the inventor's).
  Each slope is a linear fit against ξ, divided by the window mean of ΔU/U_c.
- **Three measures.**
  - ratio_l = β_l/0.007767
  - ratio_ω = β_ω/0.059284 (δ_ω = ΔU/max|U′| between the U_lo and U_hi points)
  - ratio_θ = β_θ/(0.2251·0.059284), with θ_ml = ∫_{y_lo}^{y_hi} (U−U_lo)(U_hi−U)/ΔU² dy. Here 0.2251 = θ_ml/δ_ω of
    the erf profile (chosen reference shape), so ratio_θ = ratio_ω for a self-similar erf layer.
- **Per flow.** D = max/min of the three ratios if all are > 0; D = ∞ if any is ≤ 0.
- **ARTEFACT** if D > 1.5 on 2 or more of the 5 flows, OR if any measure puts any of the 5 flows inside the canonical
  band 0.9 ≤ ratio ≤ 1.6. **REAL** otherwise.
- **Comparison only (not in the rule).** Wu, Meneveau & Mittal 2020 (JFM 883 A45, fig. 16a) give dδ_ω/dx =
  0.16·(U_max − U_min)/(U_max + U_min). Per flow, C_δω = 2·β_ω is compared with 0.16 (ratio_ω ≈ 1.35). A second window,
  0 < ξ/L_b ≤ 0.5, is reported as a sensitivity and does not enter the rule.

## Addendum 2: implementation fixes (written before the full Task A run; disclosed deviations)

While testing on a handful of stations, three numerical faults showed up. None of those trial numbers is used, and the
full run has not been made.
1. **Smoother.** The GCV smoothing spline of Addendum 1 collapsed to a straight line on the non-uniform DNS/LES grids
   (U″ ≡ 0, so the KH mode disappears). It is replaced by: PCHIP resampling onto 2001 uniform points, a Gaussian filter
   (σ = 0.01 of the span for U, 0.02 for ν_t), then an interpolating cubic spline. D&S stays flagged SPLINE.
2. **Spurious modes.** With a linear Chebyshev map, mode-tracking produced grid-dependent spurious eigenvalues
   (ω_i⁺ up to 3). Three changes:
   - a Kosloff–Tal-Ezer map (β = 0.98);
   - the Howard semicircle filter |c − (U_max+U_min)/2| ≤ 1.05·(U_max−U_min)/2;
   - an eigenvalue (and the final saddle) is accepted only if it reappears on a second grid of 1.5N, within
     0.01·|α|·ΔU + 10⁻³|ω|.
   
   Saddles with α₀,r ≤ 0.05·α_temporal (the imaginary-axis symmetry point) are rejected. The tanh validation is re-run
   with the final solver (`validate_tanh.log` is regenerated).
3. **Saddle not found.** If the temporal maximum is > 0 but no saddle verifies on both grids, the station is recorded
   as UNDETERMINED. For the verdicts, an UNDETERMINED station counts as ON (ω₀ᵢ > 0 not excluded). This is the
   conservative reading for P1–P3, which require OFF, and is reported separately for P4/P5 (where I takes 0 for it).
   The count of UNDETERMINED stations is reported.

The pairs used for the frozen "two resolutions" check are N = 80 (verified on 120) and N = 120 (verified on 180).
