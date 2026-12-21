# HANDOVER: B1D F7 and F5-transitional rows (branch claude/b1d-rows-freeshear)

**State (2026-12-21): revision 2, answering `../judge/b1d_spec_draft4_gate.md` (findings 3-8, rulings 4-7, must-fix 4-5).
Needs a new gate for F7.** Nothing frozen; `rows.json` and SPEC untouched. `origin/main` is merged in.

- Read `rows_f7_f5t.md` (table in section 1, proposed SPEC text in 8, open questions in 9, limits in 10).
- Rows: `rows_f7_f5t.json`, 13: F7 7 (5 scored; round wake and r = 0.9 reported), F5 transitional 6 (scored), all with
  `cal`; F7 rows with `routes`; F5 rows with `dU_definition` and `limits`.
- F7 bands: plane jet 22.1%, round jet 12.9%, plane wake 30.3% (flag), r = 0 33.9% (flag), r = 0.6 20.1%.
- Rebuild: `python -I tools/b1d_rows_f7_f5t.py --check`. Check script and log:
  `validation/turbmom_b1d_targets_f7f5t.py` / `.log`. Values: `data/free_shear_spreading/sources.csv`.
- Data only: no model run. The gate's ruling 1 and the current SPEC section 9 were not opened for this revision (the gate's finding 1, on Superpipe rows, quotes some model errors and was seen).

**For the next gate**
1. Round jet 12.95% against the ruled "at least 13.0%".
2. r = 0: the unlabelled c61 route sets the band (22.2% without it).
3. F7 scored rows are all calibration rows for S-A, k-omega 2006 and principle-c1.

**Not done**
- Uncertainty statements of most primary papers not read; compiled values not checked in originals.
- Edge, start and laminar numbers untested by any solve.
- Busse 2017 PDF not re-fetched. Nikuradse transitional points not made into rows.
