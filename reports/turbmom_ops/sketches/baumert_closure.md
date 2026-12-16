# Sketch: a two-field closure whose every coefficient is built from π (Baumert 2009, 2012), with a viscous wall

SKETCH LANE. Time-boxed (about 90 minutes). Every number from this sketch is SCREEN-GRADE: never on the scoreboard, in
the README, in a result, or cited as evidence. Coordinator session, 2026-12-16. This note is committed before anything
is run. No held-out data is used (ladder step 2 rows only: channel, pipe, open channel, plane Couette,
Couette-Poiseuille).

Why this sketch: owner instruction of 2026-12-16 (strict reading of the no-fitted-constants goal): every number in a
rule is derived or set by the flow; measured wall inputs (κ, A⁺) are not allowed either. Today's stripped-rule sketch
(`stripped_rule.md`) still carried κ and A⁺ and failed step 2. This sketch takes the only published two-field closure
found by today's prior-art pass (`prior_art_reports/d79_before_and_charter3_kill_test.md`) that has no fitted and no
measured coefficient.

## The rule, exactly

Source: H. Z. Baumert, "Primitive turbulence: kinetics, Prandtl's mixing length, and von Kármán's constant",
arXiv:0907.0223 (2009); "Universal equations and constants of turbulent motion", arXiv:1203.5042 (2012); both in
`papers.md`. His high-Reynolds-number equations (2012, eqs. 30-31 and 41-42, with his ζ ≡ 1), for the eddy energy K
and the eddy frequency Ω:

    ν_t = K / (π Ω)
    DK/Dt − ∇·(ν_t ∇K) = ν_t (S² − Ω²)
    DΩ/Dt − ∇·(ν_t ∇Ω) = (1/π) (S²/2 − Ω²)

Change of variable ω = π Ω (exact, mine) puts it in the form already coded in `src/turbmom/komega.py` and
`sigma.komega_step` (ν_t = k/ω):

    0 = ν_t S² − β* k ω + ∇·((ν + σ* ν_t) ∇k)
    0 = α S²   − β ω²   + ∇·((ν + σ  ν_t) ∇ω)
    α = 1/2,   β = β* = 1/π²,   σ = σ* = 1,   no cross-diffusion term, no stress limiter, no round-jet correction.

Check (exact algebra, D79 identity E-set): κ² = (β/β* − α) √β* / σ = (1/2)(1/π), so κ = 1/√(2π) = 0.3989, which is
Baumert's value; log-layer stress ratio −uv/k = √β* = 1/π; k⁺ = π.

## Where each number comes from

| Number | Value | Label | Source / honest flag |
|---|---|---|---|
| α | 1/2 | derived (by the source) | Baumert's postulates (eddy-pair kinetics); not derived by us. **Flag:** his derivation is not from the Navier-Stokes equations; it is a kinetic picture with its own postulates. A claim-lane entry would have to register it as "derived from stated postulates", and the judge may class the postulates as chosen structure. |
| β = β* | 1/π² | derived (by the source) | same |
| σ = σ* | 1 | derived (by the source) | same (one diffusivity ν_t for both fields) |
| molecular viscosity in every diffusivity and in the stress, (ν + ν_t) | – | chosen (mine) | Baumert's theory is for high Reynolds number only and uses a rough-wall log law with z₀. Adding ν with coefficient 1 is the simplest viscous extension and is NOT in the source. No number enters. |
| wall condition k = 0, ω → 6ν/(β y²) | – | exact, given the choice above | the singular near-wall solution of the ω equation with ν only (Wilcox's smooth-wall asymptote, with β = 1/π²); coded as the value at the first two nodes |
| 0.41, 26 inside `komega.solve` | – | numerical | start of the iteration only; the converged state does not depend on them (checked by the stop test) |
| fitted | none | | |
| measured | none | | |

## How it is run (no change to `src/`, defaults untouched)

`validation/turbmom_sketch_baumert.py` (committed with its log after the run; the gate refuses a script without one) overrides, inside its own process only, the constants dictionaries
`komega.W06` (a, b, bs, s, ss, sd) and `sigma.KW06` (alpha, beta0, bstar, sk, sw, sd, clim = 0) with the values
above, and passes the scorecard model "komega" through the ladder's own step-2 functions (rows, bands, grids,
two-grid checks, grading, frozen VERDICT_RULE), imported and not copied. The textbook baseline runs in the same pool,
through `sigma.py`, which the override does not reach (it must reproduce 9/26, median |z| 1.30 of the committed ladder
log; that is the control).

## Written prediction (before the run)

- Exact: log-layer slope κ = 0.399 (the wall rows need κ to about ±2%, frame sign F1; 0.399 is inside that for a
  target near 0.39-0.41).
- Not known in advance: the log-law intercept B. It is set by the viscous extension, which has no free number. For
  scale: Wilcox's 1988 constants with the same wall treatment give B near 5 only because β*, σ, σ* were tuned;
  nothing here was tuned. A B more than about ±0.5 from 5.0-5.2 fails every wall row (drag moves about 3% per 0.5).
- My expectation: the intercept is off and the rule fails step 2. I do not expect a pass.

## The one decisive test and its outcome rule

Ladder step 2 (26 wall rows), ladder grids and two-grid checks, against the textbook baseline, by the ladder's frozen
VERDICT_RULE: BEATS only with strictly more rows passed than the textbook baseline (9/26) and median |z| on shared
rows no larger. Anything else is "does not beat". Run once.

Readings printed alongside (not part of the verdict): rows passed and median signed drag error per family; the
intercept B at channel Re_τ 5200, defined before the run as the mean of U⁺ − ln(y⁺)/κ with κ = 1/√(2π) over
100 ≤ y⁺ ≤ 0.1 Re_τ; the peak k⁺.

- If it BEATS: no claim. Next is the claim lane (derivation entry, prior art AFTER on the viscous extension, judge),
  then steps 3 and 4 from a separate committed note.
- If it does not: record which assumption broke (the intercept, i.e. the viscous extension; or the outer layer) from
  the per-family signs and the B reading, as a carried fact. No constant is adjusted and no second variant is run in
  this sketch.
