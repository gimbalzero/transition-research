# Sketch: the stripped rule (the Principle's form with every fitted number removed)

SKETCH LANE. Time-boxed (about 2 hours). Every number from this sketch is SCREEN-GRADE: never on the scoreboard, in
the README, in a result, or cited as evidence. Helper session, branch `claude/sketch-stripped-rule`, 2026-12-16.
This note is committed before anything is run.

## The rule, exactly

    l = κ · D · min( d_w , H(b₋, b₊) ),      H(a, b) = ab/(a + b),      ν_t = l²|S|  (closure 'principle' of sigma.py)
    D = 1 − exp(−d_w⁺ / A)                   (textbook Van Driest; no τ̂ in the damping argument)
    edges: Y = c · (1% point) with c = 1     (the 1% point itself)

That is the Principle (`sigma.length`) with p = 0, q = 0, c = 1, and damping exponent s = 0.

## Where each number comes from (registry-style labels)

| Number | Value | Label | Source / honest flag |
|---|---|---|---|
| κ | 0.41 | measured wall input | `constants/baseline_textbook.json` "kappa (textbook)" (Georgia Tech AE notes, algebraic models part 2). **Flag:** that registry classes it *fitted* ("a universal constant set from experiment"). Here it is taken as one of the two measured wall inputs the owner's target allows; it is not tuned. |
| A | 26.0 | measured wall input | `constants/baseline_textbook.json` "A+ (Van Driest damping)", Van Driest (1956) via the same notes. **Flag:** registered *fitted* there ("set by fitting near-wall data"). Same treatment as κ. |
| p | 0 | exact (removed) | Principle registry: fitted (Result 16). Removed: τ̂⁰ = 1. |
| q | 0 | exact (removed) | Principle registry: fitted on one pipe case. Removed: (r/r_w)⁰ = 1. |
| c | 1 | exact (removed) | Principle registry: fitted on one ZPG station. Removed: the edge is the 1% point. |
| s (damping exponent on τ̂) | 0 | exact (removed) | **The registry does not support a derived value.** `principle.json` classes s = 1/2 *fitted* (Result 16: fitted at 0.42, rounded to 1/2). The only derivation-log text calling an s = 1/2 "not fitted" (D70 §3, Family A, line ~8177) is a different exponent (a stress factor inside the outer H under APG), not the damping exponent. So the textbook Van Driest form (s = 0) is used, as the brief instructs. |
| edge level 1%, 50% mixing-layer reference | 0.01, 0.5 | chosen | Principle registry: chosen. **Flag:** not exact/derived/measured; they do not act on step 2 (no edges in parallel flows). |
| structural choices (Van Driest exponential, min(), H, l²\|S\|, mirror distance, wall split at zero stress, τ̂ = 1 in free shear, ...) | – | chosen | Principle registry: chosen. Kept as they are. "Zero fitted constants" here means zero *fitted numbers*; these chosen structures remain. |
| numerical (tolerances, grids, caps, floors) | – | numerical | as the Principle's, unchanged. |

## How the code realises it (options only)

Model spec passed to the scorecard / ladder:

    dict(path="sigma", closure="principle",
         const=dict(kappa=0.41, A=26.0, p=0.0, q=0.0, c=1.0, damp_s=0.0))

κ, A, p, q, c are existing `const` keys of `sigma.length` / `sigma.march` / `sigma.similarity`. The damping exponent
had no option, so one was added: `const["damp_s"]` in `sigma.length` (absent = unchanged, `np.sqrt(τ̂)`; set = `τ̂**s`).
**Default bit-identity shown** on channel Re_τ 550 (closure 'principle', full-mode grid): the U profile's SHA-256 prefix
`1edd954d7384716c` and drag error −0.016706391433897294 are identical at HEAD 9c8b306 and with the option added.

On the step-2 rows the rule reduces further: a parallel flow has no edges, H(d_w, ∞) = d_w, so
l = 0.41 · d_w · (1 − exp(−d_w⁺/26)) all the way to the centreline / axis / mid-gap (split at the zero-stress node).
c and the edge levels do not act; p, q and s act only through their removal.

## The one decisive test and its outcome rule

Ladder step 2: the 26 wall rows of the bar (23 parallel + 3 Couette–Poiseuille fixed-wall), the same primary grids
and the same two-grid checks as `validation/turbmom_ladder.py` (its functions are imported, not copied; the frozen
VERDICT_RULE is unchanged), run against the textbook baseline. Script `validation/turbmom_sketch_stripped_rule.py`,
log `.log`, header marked SKETCH, SCREEN-GRADE.

Outcome rule (the ladder's frozen rule): BEATS = strictly more rows passed than the textbook baseline (9/26) AND
median |z| on the shared rows no larger than the baseline's (1.30). Anything else: DOES NOT BEAT, and the sketch stops
there with the failing assumption named. Only if it beats: steps 3 (11 rows) and 4 (34 rows) once each, same way.
No held-out or sealed data. No tuning after a result; no second variant.

## Written prediction (before the run)

**DOES NOT BEAT.** Expected 1–5 rows of 26 passed, median |z| about 3–5.

Why, on paper. With no outer reduction (p = 0, q = 0) the length keeps growing as κ d_w to the centreline, where the
measured mixing length saturates near 0.14 h. With τ̂ = 1 − η, dU⁺/dy⁺ = √(1−η)/(κ y⁺) gives
U_c⁺ − U_b⁺ = (1/κ)·(2/3) ≈ 1.6 (measured ≈ 2.4–2.5) and a centreline about (1/κ)(2 − 2 ln 2) ≈ 1.5 below the log law
(measured ≈ 1 above it, the wake). Net U_b⁺ ≈ 1.5–2 too low on 19–25, so:
- channel, open channel, pipe (17 rows): drag error **positive**, about +10 to +20%, all fail (z ≈ 2–6);
  the error falls slowly with Re_τ (fixed deficit over a growing U_b⁺);
- plane Couette (6 rows): τ̂ = 1 everywhere, so p and s do not act and the rule equals the Principle except κ 0.41 vs
  0.401 and A 26 vs 25.2; expected ≈ the Principle's −2.7 to −7.0%, shifted by about ±2 points; 1–3 pass;
- Couette–Poiseuille (3 rows): pressure-driven part over-mixed as above; Re_τ error a few % positive; 0–2 pass.
The textbook baseline's 0.09 δ cap is exactly the outer reduction the stripped rule lacks, so it should win on the 17
pressure-driven parallel rows and lose on Couette, as the Principle's fitted p (and q in pipes) did for the Principle.
If the prediction holds, the failure points at the removed outer reduction τ̂^p (and (r/r_w)^q in pipes), not at κ, A,
c or s.

## Outcome (run once, after the note above was committed at 5135c4d). SCREEN-GRADE.

Log: `validation/turbmom_sketch_stripped_rule.log` (reproduced by `tools/verify_logs.py`: OK).

**VERDICT step 2: DOES NOT BEAT the textbook baseline** ((a) rows passed 5 vs 9: no; (b) median |z| on the 26 shared
rows 2.73 vs 1.30: no). Steps 3 and 4 were not run, as the brief's order requires.

| Family | rows | stripped passed / median z / median error | textbook | fitted Principle (committed ladder log) |
|---|---|---|---|---|
| channel | 5 | 0/5, 2.84, +11.5% | 4/5, 0.00, +0.9% | 5/5, 0.00, +0.2% |
| pipe | 6 | 0/6, 3.46, +13.4% | 0/6, 1.65, +8.0% | 6/6, 0.00, +1.4% |
| open channel | 6 | 0/6, 3.30, +12.9% | 5/6, 0.00, +2.0% | 5/6, 0.00, +1.2% |
| plane Couette | 6 | 2/6, 0.19, −3.6% | 0/6, 11.43, −37.3% | 1/6, 0.56, −4.7% |
| Couette–Poiseuille (Re_τ error) | 3 | 3/3, 0.00, +1.5% | 0/3, 0.46, −4.4% | 3/3, 0.00, −0.3% |
| all | 26 | **5/26, 2.73** | **9/26, 1.30** | 20/26, 0.00 |

Convergence: every row of both rules has a value (every two-grid check within 2%; no row without a value).

**Against the prediction.** Verdict as predicted. Rows passed 5, at the top of the predicted 1–5; median |z| 2.73, just
below the predicted 3–5. Pressure-driven parallel rows as predicted: all 17 fail with a positive drag error, median +11.5
to +13.4% (+20.6% at channel Re_τ 186), falling with Re_τ. Couette as predicted (2 pass, near the Principle's values).
Couette–Poiseuille was mispredicted: predicted 0–2 passes with a few % positive, observed 3/3 inside the band (+0.5 to +2.8%).

**Which assumption the failure points at.** The removed outer reduction: the Principle's stress factor τ̂^p (p
fitted 0.639), and in pipes (r/r_w)^q (q fitted 0.352). Without them, l = κ d_w D grows to the centreline. The outer
layer is over-mixed, U_b⁺ is too low and drag is **too high by about +11 to +13% (median), up to +21%**, in every
channel, pipe and open-channel row. The other removals do not act on these rows: κ 0.41 and A 26 against 0.401 and 25.2
move the Couette rows by about 1–2 points only, s only acts where τ̂ ≠ 1 near the wall, and c has no edges to act on.
The textbook baseline wins those 17 rows only through its own outer cap (0.09 δ, itself registered fitted). A
zero-fitted rule therefore needs an outer length scale that is derived or set by the flow itself. Removing the fitted
outer reduction leaves nothing in its place.
