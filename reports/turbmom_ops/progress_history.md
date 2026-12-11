# Progress bar history

The README progress bar is computed by `tools/progress.py` from verified logs, using the definition in
`progress_benchmark.json`. The parent adds a row here whenever the number or the benchmark version changes
(after a merge whose verification is recorded PASS, after a failed re-check, or when a family is added).
Rows are never edited after the fact.

| Date | Benchmark | Progress | Best single rule | Default rule | Held-out (best rule) | What changed |
|---|---|---|---|---|---|---|
| 2026-12-11 | v1 | 46% | Result 61 | 31% | 1/8 | Bar introduced. Four families weighted equally; separated flows have no benchmark yet and score 0. Starting value from logs verified up to Result 99 |
| 2026-12-11 | v1 | 46% | Result 61 | 28% | 1/8 | Scorecard K verified (fresh worktree 0ab9d2d). Default rule, k-ω and S-A now read from its per-row table, where a value whose two grids differ by more than 2% counts as failed: default 31% → 28%. S-A added as a reference (26%); K-series rules scored (K2B 29%, K2 18%, K1 15%). Result 61's log has no per-row grid check (caveat shown) |
| 2026-12-11 | v2 | 46% | Result 61 | 28% | 1/8 | Separated flows get five frozen rows (step x_r, hill x_reat, hump L_b, NACA 4412 x_sep, cylinder L_r; bands in progress_benchmark.json). No solver can run them, so they count as failed and the bar is unchanged. Frozen before any model was run on them |
| 2026-12-11 | v2 | 44% | Result 61 | 28% | 1/8 | Result 61 re-scored per row with the two-grid check (validation/turbmom_scorecard_k_r61.log, verified in a fresh worktree at a450c44). Its wall-jet y_m/y_1/2 pass is not grid-converged (0.132 against 0.118 on the coarse grid), so that row now counts as failed: free-shear family 5/11 → 4/11, bar 46% → 44%. No rule changed; this is a stricter check of the same rule |
| 2026-12-11 | v3 | 45% | Result 61 | 29% | 1/8 | Counting fix, not a model change: the three Couette-Poiseuille (KKH) moving-wall rows are no longer counted. That Re_tau is computed from the fixed-wall one, not solved, and amplifies its error 3.5x to 76x; a perfect model would fail two of the three (validation/turbmom_kkh_conditioning.log). Wall family 21/29 → 20/26 for Result 61 (it passed one of the three). Every rule and reference moves by the same rows: default 28% → 29%, k-ω 23% → 24% |
