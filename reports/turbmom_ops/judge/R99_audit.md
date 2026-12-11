# Judge AUDIT report, Result 99 (stored verbatim)

JUDGE REPORT  mode=AUDIT  result=99  commit=a5530e9 (merged 49226b5; checked at HEAD 1db9d14, where the R99 files are byte-identical to a5530e9)
VERDICT: UPHELD WITH LIMITS
The CORE SUPPORTED verdict follows from the logged numbers. The runs match the frozen definitions. But the decisive outcome was close to known before the freeze, and the index line and findings bullet say slightly more than the rows support.

FINDINGS (most serious first)
 1. The outcome was largely known before the freeze, which the write-up declares. The solver values for R1, R2 and R4 sit within 0.07–0.27 point of the k-fixed estimates computed from R98's logs (log, "-est" column). Model core k differs by at most about 0.1% between R1, R2 and ORA (log diagnostics, y/h 0.4–0.9). So the decisive test checked only that the nonlocal k response is small. It did not test the decomposition blind. The write-up says this (R99.md:192-195), so this is a limitation, not a failure.
 2. The index line overgeneralises (R99.md:7-8): "The solver numbers sit within 0.3 point of the discriminator's k-fixed estimates." That holds for R1, R2 and R4 only. R3 misses its estimate by −10.08/−6.72 at Re_τ 170/258 (log). At 509, R3 − R1 = −1.05, outside the ±1 band that the frozen "≈R1" carries (R99.md:64,72). The bullet listing distances from the estimates (R99.md:182-183) leaves out R3 at 509/989.
 3. "Splits into" in the findings bullet (R99.md:10-13) is stronger than the runs support. Only one order was run: cap removal first, then the core length on the uncapped base. Nobody ran the core change with the cap kept, so neither additivity nor order-independence of the 8.9 + 3.3 split is shown. The sum matching ORA − DEF (12.18 vs 12.13) holds by construction because R2 ≈ ORA.
 4. The cause given for the R3 miss at 170/258 is unverified. The write-up blames the discriminator's coarse 0.1 grid (R99.md:200-203). The design file describes R3 as "2.86y beyond with no cap" (R99_design.md:23). That reads more like Λ_u = 2.86y beyond y/h 0.10 than the frozen continuous offset form (R99.md:47-48). The estimate may therefore have been computed for a different run. This row is not gated. A related problem lies outside R99's commit: calibration.md (commit 1db9d14) marks R3 at 509/989 "inside" by comparing it with R1's estimate (−7.3) rather than with the observed R1. The frozen R3 − R1 is −1.05. It also quotes −8.20/−5.55, while the log has −8.21/−5.56.
 5. Implementation matches the freeze. Things I checked:
    - R2 uses the weighted blend w = clip((y−0.35)/0.10).
    - R3 is continuous at 0.10 with slope a, and its near-wall blend uses a.
    - a = 2·LW7 = 2.858388 in R1, R2, R3 and R4.
    - R4 follows reading A: the scaled ν_t enters μ, S, production and diffusion, and the sink is unchanged (cpflow.py diff b0ce1f0..3471523). s is PCHIP-based, evaluated at the owning-wall distance, with k_R1 frozen from the same case and grid.
    - Scored at n 1600, with stop-on-failed-reproduction logic present.
    - Interpolating k_R1 over s ∈ [0, 1] is valid because Couette k is symmetric.
    - The reservation changes between f79db11 and b0ce1f0 apply gate findings 1, 3 and 4. I found no change after the freeze.
 6. The verdict recomputes. My numbers from the log:
    - R2 − ORA = +0.05/−0.32 (limit 1.0).
    - R2 − R1 = +3.32/+3.21 (threshold 2.4).
    - Reproduction diffs are at most 0.005 point.
    - Every grid change in C_f is at most 0.005%.
    - Every run converged, with no masked nodes.
    The margins above 2.4 (0.92/0.81) are far larger than the grid change. The thresholds are conventions, there is no measured spread, and the 2.4 is R98's treatment difference, so "SUPPORTED" means the frozen criterion was met, not that the effect is significant against a measured spread.
 7. Baselines are shown on every Couette row. The principle and k-ω 2006 values match scorecard_unified.log:53-56. The channel rows R1, R2 and R3 (+9.43/+4.37/+8.74) are reported and correctly called non-controls. There is no scorecard or regression set, which the reservation declares (it is a diagnostic).
 8. Test weakness, minor: tests/test_r99_nut_scale.py compares None and s ≡ 1 against the post-edit code only. The claimed SHA match with the pre-edit code is not committed. By inspection, scaled() returns ν_t untouched when nut_scale is None, so the default path is bit-identical.
 Ingredients: no rule. New since R98: the default-off `nut_scale` option, the R2/R3/R4 constructions, and the thresholds 1.0, 2.4, 1.5 and 3.

WHAT THE RESULT MAY CLAIM:
 - In cpflow D7 at Re_τ 509/989, cap removal shifts the error by +8.86/+8.32 points.
 - On the uncapped base, Λ_DNS beyond y/h 0.45 recovers the oracle to within 0.05/0.32 point (frozen CORE SUPPORTED), labelled partly seen.
 - The reading-A ν_t multiplier gives +0.55/+0.56, below the 3-point support threshold.

WHAT IT MAY NOT CLAIM:
 - An additive or order-independent decomposition.
 - Agreement with every estimate.
 - Anything about reading B, the principle/sigma solver's cap, a rule, a prediction, held-out success, a measured spread, or causal conclusions at Re_τ 170/258 or from channel R2.

NOT CHECKED:
 - I did not recompute the discriminator's estimates or test the alternative R3-form explanation (that would need new code).
 - I did not run the full pytest suite, only test_r99_nut_scale.py (2 passed).
 - verify_logs on the R99 and R98 scripts: both OK.
 - I did not check the RESTART, findings or plan index entries; I found no R99 entry in reports/*.md.

---
## Parent reply
All accepted:
- The index line and findings bullet are annotated: "splits into" is withdrawn as an order-dependent sequence (cap first, then core), and "within 0.3 point" now applies to R1, R2 and R4 only.
- Calibration is corrected: R3 at 509 against the observed R1 is −1.05, outside ±1. The values are fixed to −8.21/−5.56. The R3 miss at 170/258 is marked as possibly a different run definition, not proven to be grid coarseness.
- Next: the reverse-order run (core change with the cap kept) is the cheap test of additivity.
