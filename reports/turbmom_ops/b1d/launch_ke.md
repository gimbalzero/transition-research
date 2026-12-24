# B1D scored run of the k-epsilon yardstick (Launder-Sharma)

Model page: [baseline_ke.md](baseline_ke.md). The judge ruled the code at c75d57e3 "frozen with limits, launchable" on
the 99 wall rows (second gate, 2026-12-22); the coordinator gave the go. Nothing on this page comes from opening a value.

## The run

| Item | Value |
|---|---|
| Source | detached checkout of c75d57e371b7b2033e6b0a42253b1a25d4d8a5b4, not edited |
| Output id | d8ae3b63de5f |
| Parts, rows | 74 parts, 99 wall rows |
| Machine | one; 4 shards, one thread each, through `tools/run_resumable.sh`; no time cap on a part |
| Time | first start 2026-12-22T22:43:19Z, last record 22:45:06Z |
| Outcome | 74 records written, 0 failed attempts, every part at attempt 1, no resume |
| Held rows (SPEC section 4) | 0 |
| Not run | F4 (2 rows): "not run: not verified". F7 free shear (7 rows): not part of this launch. F5 rough (13 rows): "cannot run" |
| Permission file | written for this checkout, commit, model `ke` and output directory; removed after the run |

Sealed in [ke_run1/](ke_run1/): records, shard logs, `out_id`, the blind file and `SHA256SUMS`. The run list is
[ke_runs.jsonl](ke_runs.jsonl); it carries each record's hash.

**The residual test in a record:** each row has `scaled_residual` = the limit (1e-4), the largest accepted value on each
grid (accepted grids, check solves, finer grids) and the number of solves refused. After a resumed part that table would
omit solves loaded from disk; no part of this run was resumed.

## What to know before reading any value

- **F4** reads "not run: not verified", so there is no F4 family score.
- **The two stored false states and `injection_x` are off-row verification cases**, not rows. "`injection_x` is unsolved in
  both codes" means: at that off-row transpiration rate (V/U_m 0.008) neither code found a solution, so nothing shows the
  model has one there. It says nothing about the F4 rows themselves, which were not run.
- **Order of the residual limit.** The limit 1e-4 and the split-march fallback entered the repository in one commit with
  the logs that use them (6de8da5), so the repository cannot show which came first. The gap between true states (at most
  4e-6) and false ones (0.57 and more) makes the choice of limit harmless.
- **The second code was written from the same model page** as the first: their agreement does not test the page.
- **A known error of the reader:** it marks free shear and F4 "pass" on checks 1 and 2 of SPEC section 8 and cites wall
  logs. Neither was run here. Never quote those marks; the page made from the reader must say so in its text.
- The reader does not check the source hash of the comparison log. It matches this run's sources
  (`src/turbmom/b1d_ke.py` sha256 35d4c7e3be909a8e).
