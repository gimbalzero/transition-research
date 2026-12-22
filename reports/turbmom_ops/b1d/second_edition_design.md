# Second edition of the 1-D rows: design (nothing carried out)

Waits for the judge's reading of the interpolation condition. Nothing here changes a frozen file.

## What reads or pins the frozen files

| File | How it uses them | Change in the second edition |
|---|---|---|
| `tools/b1d_rows.py` | generates `rows.json`; calls `b1d_bands.apply` | builds the second edition; `--edition 1` rebuilds the first |
| `tools/b1d_bands.py` | sets the limits; writes `bands.json`, `bands.md`; asserts `rows.json` holds the same limits | the general rule becomes the second edition's path |
| `tools/b1d_rows_f7_f5t.py` | `rows_f7_f5t.json` | none |
| `tools/b1d_score.py` | `ROW_FILES` = `rows.json`, `rows_f7_f5t.json`; prints their SHA-256 and its own | **none** (see below) |
| `tools/b1d_adapter.py`, `b1d_publish.py`, `b1d_run_rows.py` | rows through the scorer's `load_rows` / `ROW_FILES`; skip rows with `scored` false | none (must not change) |
| `src/turbmom/b1d_rows_map.py` | cases and step-2 limits from `rows.json`; `run_rows` picks a case by its position | none (must not change) |
| `tools/b1d_offrow_run.py` | writes a temporary `rows.json` in its own worktree | none |
| `validation/turbmom_b1d_rows.py`, `..._bands.py`, `..._targets.py` and their `.log` | rebuild or recheck `rows.json` | logs regenerated; targets gains the Corenflos stress route |
| `validation/turbmom_b1d_score.py` | scorer on invented answers | log regenerated if it prints counts |
| `validation/turbmom_b1d_target_consistency.py` | reads `rows.json` as the present limits | read the first edition instead |
| `tests/test_b1d_score.py` | counts: 119 rows; "78 of the 108" floor limits | new counts (117; 67 of the 106), and one test on the first edition |
| `tests/test_b1d_adapter.py` | 3 x 119 answers from made-up records | the new count if only scored rows are written |
| `tests/test_turbmom_b1d.py` | 82 cases, 108 rows | none with the layout below |

Not searched: other branches, and anything under `b1d/run1/`, which I have not opened.

## Layout
- **`rows.json`, `bands.json`, `bands.md`** hold the second edition: the scorer, the solvers and the adapters keep their
  paths and do not change.
- **`b1d/edition1/`** holds the first edition's `rows.json`, `rows_f7_f5t.json`, `bands.json`, `bands.md`, byte for byte
  and under the same file names.
- **The two set-aside rows stay in `rows.json`** with `"scored": false` and the reason. The scorer already reports such a
  row and does not score it. Removing them would drop a case and shift every later case number in `run_rows`, so records
  could not be matched to cases.
- **Run 1 is reproduced by a new small tool**, `tools/b1d_score_edition1.py`: it loads the scorer, points its `ROW_FILES`
  and the default of `load_rows` at `edition1/`, and calls it. The scorer's file, and so its printed SHA-256, stays the
  same; since the file names also stay the same, the tables should be byte-identical. To be shown when built.

## Step-2 limit, min(0.1%, w/5)
It does not move for any of the 106 wall-bounded rows outside F4 (`turbmom_b1d_target_consistency.log`): no limit
narrows, and each widened row already had w of 0.5% or more. This is computed on the table as generated now (11 widened
rows). The ruling's three further rows also start at 0.5% or more (0.50, 0.86, 0.50%), so it holds under either reading.

## Two things to settle when building it
- The scorer's sentence "the two moving-wall rows catch large errors only" is fixed text. In the second edition more
  limits come from a source against itself; the sentence stays true of the rows it was written for but reads oddly.
- `test_b1d_score.py` asserts "106 of the 108" and "25 centres have no second route and 13", fixed statements about the
  first edition; SPEC keeps the former as history.
