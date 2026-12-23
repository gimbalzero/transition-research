# B1D launch 5: k-omega on the five free-shear rows

Written before the start, 2026-12-22. Ruling: [judge](../judge/b1d_free_kw_gate.md) (launchable with labels).

- **What:** k-omega 2006; plane jet, round jet, plane wake, mixing r = 0 and r = 0.6; both starts; once. Parts `free` 0, 1, 2, 4, 5 of
  `tools/b1d_run_rows.py` through `part`, as in [launch 4](launch4.md).
- **Commit:** 6b64fb3e (`claude/b1d-solver-free`), a checkout of its own. Solver, runner, SPEC, rows and data are identical to 0ab6ea42, the commit of launch 4
  (`git diff` empty). Fresh output directory; a permission file of its own, removed at the end.
- **A failed part** is repeated only for a machine fault, and logged.
- **Nothing is opened** until all five parts are written. Then the free-shear rows of S-A, k-omega and SST are published together, after the solver's full log
  replays have passed.
- **Labels that go with the scores:**
  - r = 0.6 with k-omega was solved in development, from 2026-12-21 23:29 UTC on, and its 400 to 800 change (4.2e-4) was known beforehand; its second start is
    checked by one code only near this ratio; "finer grid failed" is said if it occurs. "Unconverged" is possible and would stand.
  - the plane-jet value of S-A was seen in development before launch 4;
  - the criterion written beforehand for one of the three residual measures failed on some grids; the judge showed the effect on the spreading rate to be harmless.
- **What may not be said:** a blind test; second-order fields at the limiter switches; "no solution" where a grid fails.

## Outcome

Run cff308ee9009, 22:33 to 22:50 UTC, 2026-12-22: five of five parts written, none failed, none repeated; permission file removed. Nothing opened or displayed.
"Written" says nothing about the status of a row. The sealed directory's `SHA256SUMS` has the sha256
4903b2475c4ced1ec0ff42f49ce7eb51b329a3b49756c86013cde15dbd11ac76. Next: the solver's full log replays, then S-A, k-omega and SST together, then the judge.

## Before opening: value-free check for false coarse-grid states (04:20 UTC, 2026-12-23)

`tools/b1d_free_holes.py`, rule and script committed at 63db3d2 before they read a record; it prints yes or no only. All five rows of S-A, SST and k-omega: both
starts have an accepted pair and agree within the step-2 limit, and every record goes to 3200 intervals or more. Fourteen of the 15 carry no label on a finer grid. The
one that does is **k-omega at mixing r = 0.6**: it is published with its label and named to the judge in the audit. The label "finer grid failed" was announced
above as possible; which label it is stays unread until opening.
