# Judge report (verbatim): error-size score and constants registry, AUDIT at 3b36ca7

Stored as returned by the judge on 2026-12-16. The coordinator's response is in `reports/turbmom_ops/NOTES.md`.

JUDGE REPORT  mode=AUDIT (scoring instrument and constants registry)  item=error-size score + constants registry  commit=3b36ca7c6d5f76950b9a7cfb62850e1156e4ab88

VERDICT: error-size score: UPHELD WITH LIMITS. Constants registry: NOT UPHELD as described. The checker runs, but it cannot support the claim "the check fails when a number in the rule's code is missing", and "6 fitted, 3 chosen, 3 numerical" leaves out structural choices.

Reason: the z arithmetic and the agreement with the bar are correct. But the summaries depend on which rows are dropped and how bands are normalised, and both favour particular models. The registry scans 3 functions out of a much larger code path, matches literals by value only, and checks "derived" entries only for form.

FINDINGS (most serious first)
1. Registry scope. principle.json:5 scans only sigma.length, H and edges. The Principle's scored path also runs through sigma.parallel (11 literals), march/geometry (24), similarity (27) and _shoot_f (6); I listed these with constants.literals. None of them is scanned. similarity re-implements the 1% edge level (`f < 0.01`) and has L=5.0 and xe0=3.0, which bound the domain and the edge (if the edge passes L, x01=L). The module-level CONST literals (q=0.352 at sigma.py:45, kappa/A/p/c at principle.py:31) are never scanned, and the CONST check compares names only. A changed value (for example kappa 0.401 to 0.41) passes. goal.md:24 and constants.md therefore overclaim.
2. Literal check matches by value. In a scratch copy I added `0.5 * second` to sigma.length and check_one returned []. 0.5 is already "known" from s and from the mixing-layer level, and 0.01 is known from the edge level. Removing one of two entries that share a value goes undetected. `25.2/36` was caught only because of the 36.
3. "Derived" check is formal only (constants.py:71-79). It passes with condition_commit set to the root commit and judge_report="README.md" (I ran this: []), and the test itself uses README.md. It does not check that the report is a DERIVATION report on that entry, that value_commit introduces the value, or goal.md:21 condition (c), prediction on an unconditioned flow.
4. "3 chosen" undercounts. Unregistered structural choices on the Principle path: the nu_t = l^2|S| form; Van Driest exponential damping and its argument; the power-law forms tau^p and (r/r_w)^q; the harmonic H(b-,b+) for the outer distance; kappa reused in the outer branch; tau_hat = 1 in free shear and the balance stress over tau_w in boundary layers (march geometry); the wall-ownership/split rule (parallel); edges lagged one station; rb = y/Y carrying q to the round jet; the similarity domain L and xe0 (no numerical justification recorded). The 6 fitted entries are honest. error_size.md:7 says "the Principle 5", which contradicts 6 in the registry, progress.py and goal.md.
5. Survivorship in the score. Rows without z are listed but left out of the median and p75. error_size.md:7 says they are "never dropped" from the statistics, which is false. The effect differs by model. S-A's unconverged APG values lie inside the band (dropping them hurts S-A). k-ω's lie at +6 to +32% (dropping them helps k-ω). Principle mix0 at 0.2038 would have z of about 3.75 (dropping it helps the Principle). Scratch recomputation, overall median/p75:
   - as committed: P 0.07/0.70, S-A 0.00/2.37, k-ω 0.00/1.37
   - only the 53 rows where all three models have z: P 0.10/0.85, S-A 0.00/2.83, k-ω 0.00/1.23
   - KKH scored at ±3%, every other row without z set to +inf: P 0.10/1.09, S-A 0.57/6.87, k-ω 0.18/2.48
   The median ranking flips under a penalty; the p75 ranking is stable. A rule also improves its score by failing to converge on its worst rows, which the bar does not reward. This is a gaming route.
6. The normalisation mixes units. scorecard_k.log:12 says "DNS +-3% and LES +-5% are harness tolerances", while the free-shear bands are measured ranges. goal.md:56 calls z distance "in units of the band's half-width" of the "measured band". A given relative error is weighted very differently by row: the plane jet has h=0.005 (Principle z=14.27 for e=0.73), the wake h=0.0225. The two ratio rows reuse the jet and wake misses. No one-sided bands occur.
7. Many zeros. Zeros make up 31/65 (P), 33/58 (S-A) and 27/59 (k-ω) of the rows with z. Whenever at least half the weighted rows pass, the median is 0 and only restates the bar. Free-family p75 rests on 7-9 rows. Any statistic quoted needs n with z, n without z and its reasons, and the pass count beside it. The score has no version or freeze record, although its choices (half-width, linear distance, median and p75, Hazen rule, equal family weights, drop rule) are free.
8. Sources. verified() matches substrings, so "turbmom_scorecard_k" is also satisfied by the _r61 row. R106 verdict is read but not in NEEDS (it is PASS at verification.md:117). The pass cross-check (error_size.py:247) skips the 6 KKH passes that have no band.
9. Profile diagnostics. verify_logs gives OK. All 17 cases agree within 2%, and the files label the run DIAGNOSTIC (log line 2). Limits: the C_f test uses a 0.02-point absolute floor (channel934 0.24 vs 0.25), the first point yp=0.05 is the same on both grids, the run is not recorded in verification.md, and the docstring's "23 ... minus the open channel" means 17.

Checked as correct:
- error_size --check, constants --check and 11 pytest tests pass.
- Pass counts match R113 and progress.py for every family and model (P 20/12/2/0, S-A 10/19/4/0, k-ω 18/5/7/0).
- Six z values recomputed by hand match: P plane jet 14.27, S-A couette170 -4.62, k-ω m18n1500 4.01, S-A round jet 18.56, P open181 0.17, k-ω b2n2300 2.73.
- Values trace to R106 Vf or R113 touched cells.

WHAT IT MAY CLAIM: per-row z beside the bar, read from verified sources and consistent with the bar. The Principle has 6 fitted constants.
WHAT IT MAY NOT CLAIM: a model ranking by median z; that the registry catches every number on the code path; that the chosen count is complete; that a "derived" label is verified.

REQUIRED FIXES
1. Scan every function on the scored path (parallel, march/geometry, similarity, _shoot_f, scorecard calls), plus module-level CONST values against the registry values.
2. Register each literal by location, not by value.
3. Make the derived check verify the judge report's mode and entry, that value_commit introduces the value, and condition (c), or state that these are unchecked.
4. Register the structural choices in finding 4, or justify each as exact.
5. Correct "the Principle 5" to 6. Correct "never dropped".
6. Report one statistic with rows lacking z penalised, or restricted to rows all models share.
7. State that wall and BL bands are tolerances.
8. Version the score definition.
9. Tighten verified() and add R106 to NEEDS.

NOT CHECKED: the scorecard harness internals beyond the Principle config line; the KKH band in the harness; the provenance of the free-shear bands in data READMEs; the throwaway baselines of the ladder.
