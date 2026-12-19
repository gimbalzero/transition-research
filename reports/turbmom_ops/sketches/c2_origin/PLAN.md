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
