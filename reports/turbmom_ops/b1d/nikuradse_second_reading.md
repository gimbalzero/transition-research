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

## The rows below k_s⁺ = 70, and the corrected file

One reading by eye (mine), committed (`a70792bf`) before it was compared with the file. Of 192 rows the file has there,
6 are wrong in some column (3 in λ, 1 in log Re, 1 in log k_s⁺, 1 in u/U); 20 rows are missing. Each difference was
settled on an enlarged image of the scan, and the reading held in all of them.

A second, independent reading of these rows (`claude/b1d-source-uncertainty`, `a6709f5c`, committed before it opened this
one) has no difference in log Re, log(100 λ) or log k_s⁺. u/U below 70 has one reading only.

[`nikuradse_friction_v2.dat`](../../../data/rough_wall/nikuradse_friction_v2.dat) holds all 362 rows, with the provenance
of both readings and each misprint in the source flagged. The old file is unchanged. Results 39 and 49 are to be re-run on
the new file later, not now. **Decision (coordinator):** the frozen rows stay as they are; both points go into SPEC
section 13.

## Not checked

Only the columns named here; ū, ν and dp/dx were not transcribed. u/U was not compared on the fully rough rows.
