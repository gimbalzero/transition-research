# Draft for goal.md (decision log), for the coordinator to apply

This would be appended to the dated decision list in `reports/turbmom_ops/goal.md`. The tier-0 row's sentence
"calibration rows of `principle-c1` not yet declared" would be replaced by the never-seen count.

- **2026-12-18, about 23:50 UTC (owner decisions, on the principle-c1 calibration audit).**
  - **Calibration rows are declared per column.** The declarations are `constants/calibration/principle-c1.json`,
    `komega2006.json` and `sa.json`.
  - **The rule** (referee's wording): a row is calibration if a constant was fitted on its data or on its data set's,
    or if the choice that governs the row was first fixed in a commit (or, for a published model, a publication)
    that showed the outcome of that row, of its data set or, for a published model, of its flow class. An ambiguous
    case counts as calibration.
  - **Benchmark v7 shows never-seen rows beside the bar's headline:**
    - Principle: 3 of 8 never-seen rows passed (40 of 68 calibration rows, up to 44).
    - k-ω 2006: 0 of 6.
    - S-A: 0 of 7.
    - The headline, rows, bands and weights are unchanged.
  - **The Principle's never-seen passes are the three KKH fixed-wall rows only.** They come from one data set, one
    family, at Re_τ about 150. The KKH moving-wall rows were dropped at v3, after the Principle's misses there were
    known; the committed reason is conditioning. Free shear is calibration, because the edge reading (R18) and the
    self-similar branch (R50) were chosen with those rows' outcomes in view.
  - **`principle-c1` is kept and disclosed as predating the fitted-once rule.** Condition 2 ("calibration flows,
    script and objective committed before the fit; the fit runs once") is not met by construction, for three
    reasons:
    - κ, A and p were fitted three times.
    - q and c were fitted with earlier companion values and never refitted.
    - s was picked from a printed grid.
  - **`principle-c1` is tested forward from here with no refit.** Every new flow is scored blind with it first. The
    drift and sensitivity checks of "Keeping the constants honest" apply. A refit would be a new version, under a
    calibration declaration committed before the fit.
