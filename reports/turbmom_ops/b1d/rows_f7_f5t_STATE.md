# HANDOVER: B1D F7 and F5-transitional rows (branch claude/b1d-rows-freeshear)

**State (2026-12-21): proposal complete, waiting for the judge.** Nothing frozen; `rows.json` and SPEC untouched.

- Read `rows_f7_f5t.md` (table in section 1, proposed SPEC text in 8, open questions in 9, limits in 10).
- Rows: `rows_f7_f5t.json`, 13 rows: F7 7 (5 scored; round wake and r = 0.9 reported), F5 transitional 6 (scored).
- Flags (band > 25%): plane wake (26%), round wake (44%).
- Rebuild: `python -I tools/b1d_rows_f7_f5t.py --check`. Check script and log:
  `validation/turbmom_b1d_targets_f7f5t.py` / `.log`. Values: `data/free_shear_spreading/sources.csv`.
- Data only: no model run, no model result opened.

**Judge should look hardest at**
1. The admission rule was written after the values were seen.
2. Thin-layer equations: about 10% in the round-jet momentum balance, above its 5.5% band.
3. Plane-jet stresses do not close the full momentum balance (18%).
4. F5: k_s from each surface's own fully rough data; four definitions of Delta U+.

**Not done**
- Uncertainty statements of most primary papers not read (md section 5); compiled values not checked in originals.
- Edge, start and laminar numbers (md section 3) are untested by any solve.
- Busse 2017 PDF not re-fetched. Nikuradse transitional points not made into rows.
