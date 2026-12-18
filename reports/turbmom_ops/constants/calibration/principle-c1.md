# Calibration rows of frozen set `principle-c1` (declaration, 2026-12-18)

Written by a helper session from the committed record only: no solver run, no refit, no held-out data read. The
machine-readable declaration is [`principle-c1.json`](principle-c1.json). It is for the
coordinator and the judge to review. **Disclosed deviation:** the task named
`constants/principle-c1_calibration.json`, but `tools/constants.py` loads every `*.json` in `constants/` as a rule
registry (the check failed with `KeyError: 'entries'`), so the files sit in `constants/calibration/`. `tools/progress.py` and the scoreboard are unchanged.

**Rule of assignment.** A benchmark v6 row counts as calibration if any constant of the set saw its data, or the data
of a flow from the same data set, when that constant was fitted or chosen. An ambiguous case counts as calibration.

## Where each constant was set

| Constant | Value | Result | Fitted on (data set) | Script, objective | Fit commit |
|---|---|---|---|---|---|
| κ, A, p | 0.401, 25.2, 0.639 | R16 | channel Re_τ 550, 934, 2000, 4179 (Hoyas & Jiménez; Lozano-Durán & Jiménez) | `validation/turbmom_local_damping.py`: joint Nelder-Mead fit on the mean U_rms² of the solved profiles, with s = ½ | `8ba34779` |
| s | ½ | R16 | all five channels, Re_τ 186-4179. The fit gave 0.420, which was rounded to ½ | same script | `8ba34779` |
| q | 0.352 | R04 | one pipe, Re_τ 1132 (Pirozzoli 2024) | `validation/turbmom_stress_length.py`: minimise U_rms on pipe1132, with the R04 κ, A, p and s = 0 held | `2a1edece` |
| c | 1.118 | R15 | one ZPG station, Re_θ 2001, a-priori (Schlatter & Örlü 2010) | `validation/turbmom_edge_cap_apriori.py`: (C_f error)² + 10⁻⁴(m−1)², with the R04 rounded set and s = 0 held | `cfd6dbea` |

The values entered the code at `a0da5baa` (`principle.CONST`). q entered at `6d424961` (`sigma.CONST`). Results
52-61 change none of these numbers. Their own new constants (β, α, Λ, C_e) are not in `principle-c1`. Their records
confirm the fitting stations listed above.

## Ambiguous cases (each ruled calibration)

- **A1, the APG rows (25), constant s.** s = ½ is the rounding of a channel-only fit. However, the same script first
  scanned s = 0, ½ and 1 and printed the ZPG and APG errors for each value. R16 also introduced local damping
  because of the APG near-wall data. Against counting them: s = 1 was better on APG and was not taken.
- **A2, the open-channel (6) and plane-Couette (6) rows, constant s.** The same scan
  printed their errors before ½ was adopted. Nothing in the record says those errors were used, but they were in
  view.
- **A3, the APG rows, constant c.** c was fitted on ZPG only. The cap and its min() form, however, were added
  because of the Bobke APG a-priori data, and the fitting script printed the APG errors. These rows are already
  calibration through A1.
- **A4 (recorded, no rows).** The set mixes fitting companions. q and c were fitted under s = 0 and the R04 κ, A, p,
  and were never refitted after R16. "Fitted once" here means three fits at three commits. The drift check should
  start from this.
- **Not ambiguous.** The free-shear, KKH and separated rows are never-seen. When c and q were fixed (8 Dec), no
  free-shear data existed in the repository.

## The split (R116 reading, v6, no re-run)

Per-row marks were rebuilt from the committed chain: the scorecard_k.log marks, then R109 S, then R115, then the
R116 lower and upper ends. The rebuild reproduces R116's Principle counts exactly (lower end: wall 20, bl 21,
free 2; upper end: bl 25). Separated rows count as failed.

| Reading | Calibration rows: passed (lower / upper) / rows | Never-seen rows: passed (lower / upper) / rows |
|---|---|---|
| **Declared (A1-A3 as calibration)** | **38 / 42 of 57** | **5 / 5 of 19** (KKH 3/3, free 2/11, sep 0/5) |
| Without A2 | 32 / 36 of 45 | 11 / 11 of 31 (+ open channel 5/6, Couette 1/6) |
| Fit objectives only | 17 / 17 of 20 (channel 5/5, pipe 6/6, ZPG 6/9) | 26 / 30 of 56 |

The calibration station itself, ZPG Re_θ 2001, fails (−3.36%, decided out in R116).

## Proposed change (not made)

`progress_benchmark.json` would gain `"calibration": {"Principle": "reports/turbmom_ops/constants/calibration/principle-c1.json"}`.
`tools/progress.py` would then print, for each fitted column, the pass count and the family-weighted score on the
never-seen rows beside the headline, and would mark calibration rows on the scoreboard. Two points need a ruling
first:
1. Whether A2 stands. It moves 12 rows.
2. Whether this addition is a v7 of the benchmark. The file's note says that any change to it starts a new version.
