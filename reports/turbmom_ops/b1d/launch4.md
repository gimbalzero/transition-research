# B1D launch 4: S-A and SST on the five free-shear rows

Written before the start, 2026-12-22. Ruling: [judge](../judge/b1d_free_launch_gate.md) (frozen with limits; one run at 0ab6ea42).

- **What:** S-A and SST; plane jet, round jet, plane wake, mixing r = 0 and r = 0.6; both starts; once. Parts `free` 0, 1, 2, 4, 5 of `tools/b1d_run_rows.py`
  through `part`, because `start` would also list the wall rows, which are solved. The round wake (3) and r = 0.9 (6) are not scored and not run.
- **Commit:** 0ab6ea42 (`claude/b1d-solver-free`), a checkout of its own, clean, nothing committed in it until the run has ended; fresh output directory; the
  permission file names that commit, `sa` and `sst`, and that directory, is written last and removed at the end.
- **A failed part** is repeated only for a machine fault, and logged. A solver error is the model's status as SPEC section 4 defines it, or goes to the judge.
- **Nothing is opened** until k-omega's five rows are solved too, or the judge has ruled that its solver can't be verified. Then the free-shear rows of all three
  are published together, in one document. Reason: k-omega's solver is still being checked, and seeing the other two models' scores could steer that work.
- **What may not be said:** that this is a blind test. These rows were solved while the solver was developed, and older in-house results were seen.
- Version 1 of our rule follows with the same solver file, after these scores are judged. It needs its own statement for free shear first (SPEC section 4).

## Outcome

Run e9b9dc3dd90f, 21:33 to 21:36 UTC, 2026-12-22: ten of ten parts written, none failed, none repeated; permission file removed. Nothing opened or displayed. The
sealed directory's `SHA256SUMS` has the sha256 5285e719bccdd1f9dde88decafb579e77fbbe13f51947454e6397e6d5ec92f58; the records are committed when they are published.
