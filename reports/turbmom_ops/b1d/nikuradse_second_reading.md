# Nikuradse's fully rough rows: a second reading, and what the file's errors touch

For the coordinator. **Nothing was changed**: not the data file, a row, a constant or a result. Nothing was solved.

- **Method.** NACA TM 1292 tables 2-7 rendered from the NTRS scan and read by eye, fully rough rows only (printed
  log(v\*k/ν) ≥ 1.84). The reading ([file](../../../data/rough_wall/nikuradse_scan_second_reading.dat)) was committed
  (`f42f3bee`) before the other one (`claude/b1d-source-uncertainty`, `3815c46d`) was opened.
- **Against the other reading:** every row and value both contain is identical. The only difference is its threshold (1.83),
  which adds one row (r/k 126, log Re 5.455). No difference needed settling on the scan.
- **Against the file** ([script](../../../validation/turbmom_nikuradse_second_reading.py), `.log`): 150 rows read;
  **16 rows of the file are wrong in some column** (9 in λ, 3 in log Re, 4 in log k_s⁺ only) and **18 are missing**.

## Frozen benchmark rows

| Row | Under its own rule (largest-Re fully rough point of each r/k) on the scan | λ |
|---|---|---|
| r/k 15 | the same point; its log Re is 6.008, not 6.006 (row name and Re_D +0.46%) | unchanged |
| **r/k 126** | **a different point: log Re 5.987, missing from the file** (the frozen row is 5.970) | 0.028119 → 0.027990, −0.46% (the band is 2%) |
| r/k 30.6, 60, 252 | unchanged | unchanged |

The r/k 126 row at 5.987 prints log k_s⁺ 2.164 where its other columns give 2.358 (k_s⁺ 146 against 228). It is fully rough
either way. The frozen 5.970 row is itself a correct reading.

## Results 39 and 49

Both scripts load the whole file. Touched: their Nikuradse statistics for k_s⁺ ≥ 70 (about 130 rows) and the ΔU⁺ bins from
70 up. Over the file's rows the data λ rises by 0.19% on average, so a mean λ error moves by about −0.2 points, before the
18 missing rows are added. Extremes may move more. Not re-run: that would solve on benchmark points.

## Constants

None is affected. Result 39's d0 was fitted on r/k 60 at log Re 5.962, read correctly; Result 49's c_v on another surface;
B_s = 8.5 is not fitted from this file; D90 does not load it.

## Not checked

The file's rows with k_s⁺ < 70 (both Results use them) have been checked by neither reading. Eleven rows print columns that
disagree among themselves (misprints in the source or a doubtful glyph; listed in the log).
