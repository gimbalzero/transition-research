# Sketch: C2 origin offset and the smooth-separation excess (one decisive screen)

SKETCH LANE, screen-grade. Every number this sketch produces is SCREEN-GRADE: never on the scoreboard, in the README,
in a result, or cited as evidence. Session branch `claude/separated-c2`, 2026-12-19. **This plan is committed before
the screen script is written or run.** Source: inventor report
`reports/turbmom_ops/ideas/inventor/2026-12-18_separated_shear_layer.md` (candidate C2), its screens, and the
prior-art report `prior_art_reports/detachment_origin_bound_before.md` (N2).

## The question

C2 bounds the separated-layer eddy length by the closure's own mixing-layer length at distance ξ from detachment,
l ≤ G·(ΔU/U_c)·ξ. The inventor's post hoc fits l = a + bξ gave: sharp lips (Driver & Seegmiller α 0 and α 6) slope
1.02-1.08 × the closure's own slope with an offset a ≈ 0.02 H; smooth separations (hump, curved step, hill) slope
1.9-2.6 × with a ≈ 0. Two things must be settled before any derivation:

- **Q1. Is the smooth-separation excess an origin shift or a different growth rate?** A shift of the origin (the
  layer "starts" upstream of the mean τ_w = 0 point, e.g. where the APG outer strain crest forms) changes the
  intercept, never the slope. So a shift predicts the same normalised slope on smooth and sharp flows; a rate
  difference predicts a slope ratio near 2. The inventor's fits used l_pk only, on 3-6 stations. This screen asks
  the question twice, with two independent thickness measures (l_pk and the vorticity thickness δ_ω, which is not
  contaminated by carried-over upstream turbulence), on a common station window, closure-independently.
- **Q2. Is the sharp-lip offset derivable from the incoming layer?** Candidate O1 (the only one, frozen here): the
  separated layer starts as a mixing layer whose momentum thickness equals the incoming boundary layer's θ₀ (the
  classical virtual-origin match, cf. Stella et al. 2018's β·δ_e term). With the closure's own temporal mixing layer
  mapped to space by x = U_c t, the virtual origin is ξ₀ = θ₀ / (dθ_ML/dξ), and the predicted intercepts are
  independent of ΔU/U_c:

      a_l,pred = (l_c / θ)_ML · θ₀,      a_ω,pred = (δ_ω / θ)_ML · θ₀,

  with (l_c/θ)_ML and (δ_ω/θ)_ML computed from the closure's own similarity solution (today's c = 1.118, the
  referee's quadrature `reports/turbmom_ops/referee/D86_check/tml.py`, no number tuned). θ₀ from Driver &
  Seegmiller's Pitot table at x/H = −4, step-side wall, z = 0 (`pitot_theta_ue.csv`): 1.90 mm (α 0), 1.93 mm (α 6),
  over H = 12.7 mm.

## Data and window (all committed, all already SEEN by the inventor; no vault, no held-out row)

| Flow | Type | x_s | L_b | Stations used |
|---|---|---|---|---|
| Driver & Seegmiller α 0 | sharp | 0 | 6.26 H | every LDV station with 0.1 ≤ ξ/L_b ≤ 0.75 |
| Driver & Seegmiller α 6 | sharp | 0 | 8.30 H | same rule |
| Greenblatt hump (PIV) | smooth | 0.665 c | 1.11 − 0.665 = 0.445 c | same rule |
| Bentaleb curved step (LES) | smooth | 0.812 H | 4.348 − 0.812 = 3.536 H | same rule, every column |
| Krank hill Re 10595 (DNS) | smooth | 0.195 H | 4.508 − 0.195 = 4.313 H | same rule (y/H < 2, bottom layer only) |

ξ = x − x_s along x (the inventor's convention; the hill and curved step have curved walls, disclosed as a known
approximation).

Per station, with the profile sorted in y: i = argmax(−uv); l_pk = √(−uv_i)/|dU/dy|_i; U_lo = min U below i,
U_hi = max U above i, ΔU = U_hi − U_lo, U_c = (U_hi + U_lo)/2; δ_ω = ΔU / max|dU/dy| taken between the y of U_lo and
the y of U_hi. Lengths over H (or c for the hump).

Per flow: least-squares lines l_pk = a_l + b_l ξ and δ_ω = a_ω + b_ω ξ over the window; normalised slopes
β_l = b_l / ⟨ΔU/U_c⟩ and β_ω = b_ω / ⟨ΔU/U_c⟩ (mean over the same stations). The slope standard error is logged.

## Decisive criteria (frozen)

- R_l = median(β_l over the three smooth flows) / median(β_l over the two sharp flows); R_ω the same for δ_ω.
- **Q1 verdict.** ORIGIN SHIFT if R_l ≤ 1.3 and R_ω ≤ 1.3. RATE if R_l ≥ 1.6 and R_ω ≥ 1.6. Otherwise MIXED.
- **Q2 verdict.** O1 PASSES if a_pred/a_fit lies in [0.67, 1.5] for both measures (l and ω) on both sharp flows
  (4 numbers). Otherwise O1 FAILS.
- **C2 verdict.**
  - Q1 RATE → C2 as written (one growth slope, the closure's own, for every separated layer) is **killed**: the
    single bound would sit at about half the measured length on every smooth separation, and splitting the slope
    by separation type is a per-flow switch (R4). Write up as a negative; no derivation.
  - Q1 ORIGIN SHIFT and Q2 PASS → C2 with O1 goes to a derivation entry (claim lane).
  - Q1 ORIGIN SHIFT and Q2 FAIL, or Q1 MIXED → C2 parked: not ready for a derivation; report what is missing.

Also logged, reported only (not part of the verdict): the slope ratios against the closure's own spatial rates
(G·ΔU/U_c for l, and dδ_ω/dt per ΔU for δ_ω) under today's c and under D86's c′ = 2c − 1; the fitted intercepts.

## Predictions (written before running)

- Q1: RATE, with R_l ≈ 2.0-2.5 (the inventor's fits) and R_ω ≈ 1.5-2.5 (uncertain; δ_ω is less noisy but the
  hump PIV has few stations). P(ORIGIN SHIFT) ≈ 0.2.
- Q2: O1 FAILS high. Rough estimate from an erf-like mixing layer (θ ≈ 0.23 δ_ω, l_c ≈ 0.1 δ_ω) gives
  a_l,pred ≈ 0.45 θ₀ ≈ 0.07 H against a fitted 0.018-0.021 H, a ratio of about 3. P(PASS) ≈ 0.2.
- Overall: C2 killed (Q1 RATE). Probability C2 goes to a derivation ≈ 0.1.

## Files

`c2_origin_screen.py` and its `.log` in this directory, run as
`OMP_NUM_THREADS=1 .venv/bin/python -I reports/turbmom_ops/sketches/c2_origin/c2_origin_screen.py` from the
repository root. The outcome is appended to this file as `## Outcome` after the run, unedited above this line.

## Outcome (appended after the run, 2026-12-19; screen-grade)

**Verdict: C2 KILLED (screen-grade). No derivation entry is written.** Log: `c2_origin_screen.log` (reproduced by
`tools/verify_logs.py`; numpy 2.5.5 installed against 2.5.3 pinned, data-only screen).

**Closure's own mixing layer** (today's c = 1.118; quadrature at n 200001 and 400001 agrees to every printed digit):
l_c/θ = 0.635, δ_ω/θ = 4.84, G = 0.00777, dδ_ω/dt per ΔU = 0.0593. Under D86's c′: 0.743, 5.82, 0.01473, 0.1154.

**Q1: RATE, not an origin shift.** R_l = 2.12, R_ω = 1.62 (thresholds: shift ≤ 1.3, rate ≥ 1.6).

| Flow | type | stations | β_l / own (today) | β_ω / own (today) | fitted a_l |
|---|---|---|---|---|---|
| D&S α 0 | sharp | 6 | 1.02 | 1.19 | 0.018 H |
| D&S α 6 | sharp | 7 | 1.06 | 1.28 | 0.022 H |
| hump | smooth | 2 | 1.72 | 1.52 | ≈ 0 |
| curved step | smooth | 23 | 2.29 | 2.76 | ≈ 0 |
| Krank hill | smooth | 3 | 2.21 | 2.00 | 0.033 H |

The smooth layers grow faster in slope, with intercepts at or near zero; no shift of the origin can produce that.
The prediction (RATE, R_l 2.0-2.5) held; R_ω landed at the low end of the predicted 1.5-2.5.

**Q2: O1 FAILS.** The momentum-thickness virtual origin over-predicts both intercepts: a_l 5.2× (α 0) and 4.4× (α 6),
a_ω 2.0× and 1.8×. Predicted "fails high, ratio about 3"; it failed high, by more on l and less on δ_ω.

**Disclosed limits.**
- R_ω = 1.62 is 0.02 above the RATE line. A post hoc window sensitivity (`c2_origin_sensitivity.py` / `.log`,
  reported only, written after the verdict) gives R_l 1.76-2.18 and R_ω 1.57-1.76 over five windows; one window
  ([0.1, 0.6]) reads MIXED (R_ω 1.57). In **no** window is either ratio near the shift threshold of 1.3, and O1 fails
  in every case, so the conclusion "no derivation" does not depend on the window: under MIXED the frozen outcome is
  PARKED, which also writes no derivation.
- The frozen window left the hump with two stations (x/c 1.0 sits at ξ/L_b 0.753), so its slope has no standard error.
- δ_ω on the sharp step flattens from x/H ≈ 3 (bubble confinement), which lowers the sharp β_ω in the wider windows.
- ξ is measured along x on the curved walls of the hill and curved step.
- Every flow was already SEEN by the inventor; this is a sketch-lane screen, never evidence.

**What this kills, worded "of the forms examined".** A separated-layer length bound whose slope is one closure's own
mixing-layer growth rate per ΔU/U_c, with a virtual origin from the incoming momentum thickness, cannot serve sharp-lip
and smooth (pressure-induced) separations together: their normalised growth rates differ by a factor of about 1.6-2.2
on both l_pk and δ_ω, and the difference is a rate, not an origin offset. Matching both needs either a growth rate that
depends on a declared flow quantity which separates the two families (not identified here), or a separation-type split,
which R4 forbids. The momentum-thickness virtual origin is also not the sharp-lip offset (2-5× too large).

**What survives as fact (screen-grade).** Sharp-lip layers grow l_pk at the closure's own mixing-layer slope within
2-6% (today's c); smooth separations at 1.7-2.3× that slope. Under D86's c′ the smooth flows sit at 0.9-1.2× and the
sharp ones at 0.54-0.56×, so neither closure serves both. The open question for the coordinator: what declared flow
quantity sets the separated layer's growth rate (candidates seen in the prior art: δ_e/h of the incoming layer, the
pressure gradient at and after detachment, flapping or unsteady detachment on smooth walls; Simpson 1996, Stella et
al. 2018, Simmons et al. 2024).
