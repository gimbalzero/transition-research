# Scored runs 4 and 5: S-A, k-omega and SST on the five free-shear rows (2026-12-22, published 2026-12-23)

Rules: [launch4.md](../launch4.md) (S-A, SST; run e9b9dc3dd90f at 0ab6ea42) and [launch5.md](../launch5.md) (k-omega; run cff308ee9009 at 6b64fb3e).
Published once, the three models together, free-shear rows only: `scores.md` here says "not run" for every wall row, whose scores are in
[run 1](../run1/scores_edition2.md) and [run 2](../run2/scores.md). A first try to put the wall rows into the same document was refused by the adapter before
it wrote anything, because run 1's rows were solved under the first edition of the limits.
**Everything down to the line "After publication" was written before a value was opened.**

- 15 of 15 parts written, no failed part, no machine fault, no repeat. The run directories' `SHA256SUMS` have the sha256 5285e719… and 4903b247… in the launch pages.
- Solver file `b1d_free.py` f6d1676b, the same at both launches and in the replays.

## Conditions for opening, and how each was met

| Condition | State |
|---|---|
| Replays of the solver's logs, solver file unchanged | known-answer log 21 of 21 blocks, comparison with the second code 144 of 144 lines, 13 other logs: identical |
| Round-wake sweep | old log came from an older solver file; remade: 24 of 24 outcomes the same, 19 lines identical, 5 reason texts differ. Put together from one process per case on two machines, not replayed by one command |
| Non-positive values of the solved variables | an argument, not a check on the rows ([solver_verification_free.md](../solver_verification_free.md) section 9d); the judge decides in the audit whether it is enough |
| False coarse-grid states | `tools/b1d_free_holes.py`, rule fixed first: 14 of 15 stand; k-omega at mixing r = 0.6 carries a finer-grid label and is named to the judge |

## What stands beside the scores

- The labels in launch 5: k-omega's r = 0.6 was solved in development and its change from 400 to 800 cells was known; S-A's plane-jet value was seen in development;
  one residual criterion set beforehand failed on some grids, without effect on the spreading rate by the judge's ruling.
- **Not a blind test.** Rows were solved while the solver was developed, and older in-house results had been seen.
- Which flows are "single-code" is said by the tables; a comparison under altered constants counts only as the judge ruled.
- The round wake was solved with published constants in development (a frozen input, not scored); its outcome was seen, no value.
- The sparse solver crashed three times in the replays, always at the same instruction, cause unknown; finished entries are bit-identical in repeats.
- Not done: a replay on the other processor type.
- No ranking and no explanation before the judge's audit.

## After publication

[scores.md](scores.md), made once, 2026-12-23, by the unchanged publish step from `tools/b1d_free_answers.py` (committed at 98a0084 before opening). **Not yet
audited: no ranking and no explanation.**

| | S-A | k-omega 2006 | SST |
|---|---|---|---|
| Plane jet | +36.7% fail | +2.1% pass | +5.1% pass |
| Round jet | +181.9% fail | +3.9% pass | +38.7% fail |
| Plane wake | +43.1% fail | +35.9% fail | -23.4% pass |
| Mixing layer r = 0 | -1.1% pass | -1.7% pass | -11.2% pass |
| Mixing layer r = 0.6 | -22.0% fail | -18.3% pass | -17.1% pass |
| **Passes of 5** | **1** | **4** | **4** |

- Limits, as a share of the target: plane jet 22%, round jet 13%, plane wake 30%, mixing 20%. A pass means inside the scatter of measured spreading rates.
- k-omega at r = 0.6: the finer grid of 1600 cells failed from both starts; 3200 worked and moved the value by 0.02%. The label stands.
- Three things in `scores.md` that can mislead: "wall-bounded" in the headings (these are free-shear rows only); the four rows "faulted and then repeated", which are
  wall rows of runs 1 and 2, read from the shared run list; and "no answer given" for wall rows, whose scores are in runs 1 and 2.
