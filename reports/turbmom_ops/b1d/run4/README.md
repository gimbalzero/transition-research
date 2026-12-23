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

[scores.md](scores.md), made once, 2026-12-23, by the unchanged publish step from `tools/b1d_free_answers.py` (committed at 98a0084 before opening). **[Audit](../../judge/b1d_run4_audit.md):
upheld with limits; all 15 values and verdicts stand.** Every row was solved again bit for bit by the judge.

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

**All five rows are calibration flows of k-omega 2006 and (unverified) of S-A. SST's calibration is not known, which doesn't mean the rows were unseen by it.**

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
- `scores.md` also lacks the second-edition text above and prints "69 of 108" and "25", which are out of date, and says "converged 1-D scores on the wall-bounded
  1-D rows": no wall row is in it.

## After the audit

- **One condition was not met when the records were opened.** SPEC section 12 asks for a check of the signs before opening; there was only an argument. The judge
  has closed the gap: 296 accepted and check solves on all 15 rows, no node with k, omega, nu_t or nu~ at or below zero.
- Passes at half, one and two times the limit: S-A 1, 1, 4; k-omega 3, 4, 5; SST 1, 4, 4 of 5. At r = 0.6 the models lie at -17.1, -18.3 and -22.0% against 20.1%,
  which doesn't separate them.
- SST's outer edge isn't resolved on any grid (omega falls over about 8 cells however fine the grid); in the jets a resolved edge moves the value by 0.05% or less.
- k-omega at r = 0 on 800 intervals, the coarse half of the accepted pair, has a k-equation residual of up to 7.4e-3 of the node's own largest term; S isn't affected.
- Not single-code by flow; but for the mixing layer the second code was run at other ratios, not at r = 0 or 0.6.
- The adapter refused twice before this document was made: once with run 1's wall rows added, once for missing wall rows.
- Four of the five k-omega run logs hold numpy overflow warnings from rejected steps; they are in `sealed/`. The other logs are empty.
- **May be said:** "On the five free-shear rows, converged 1-D solutions of S-A, k-omega 2006 and SST lie inside the limits on 1, 4 and 4. The limits are the scatter
  of measured spreading rates. The rows are calibration flows for k-omega and (unverified) S-A, unknown for SST. Not blind." With the wall rows, always split:
  S-A 26 + 1, k-omega 25 + 4, SST 18 + 4 of 110 + 5 (first edition on the walls: 22, 20, and SST not scored on it).
- **May not be said:** a ranking from the sums; prediction, accuracy or "wall-bounded" for these rows; that r = 0 or 0.6 orders the models; that no solution exists at
  1600 intervals; that the signs were checked before opening.
