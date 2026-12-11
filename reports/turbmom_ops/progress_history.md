# Progress bar history

The README progress bar is computed by `tools/progress.py` from verified logs, using the definition in
`progress_benchmark.json`. The parent adds a row here whenever the number or the benchmark version changes
(after a merge whose verification is recorded PASS, after a failed re-check, or when a family is added).
Rows are never edited after the fact.

| Date | Benchmark | Progress | Best single rule | Default rule | Held-out (best rule) | What changed |
|---|---|---|---|---|---|---|
| 2026-12-11 | v1 | 46% | Result 61 | 31% | 1/8 | Bar introduced. Four families weighted equally; separated flows have no benchmark yet and score 0. Starting value from logs verified up to Result 99 |
