# Draft for goal.md, for the coordinator to apply (revised 2026-12-19 after judge/benchmark_v7_audit.md)

## Corrections to existing text

- **goal.md:76-78.** The sentence says "each fitted once on a reference flow before it was frozen" and "its calibration
  rows are to be declared". Proposed replacement: "(κ 0.401, A 25.2, p 0.639, q 0.352, c 1.118 and the damping exponent
  1/2, fitted on channel, pipe and boundary-layer data before the fitted-once rule existed) is a candidate under the
  2026-12-18 goal, as frozen set `principle-c1`, kept and disclosed as predating the rule; its calibration rows are
  declared in `constants/calibration/principle-c1.json`."
- **goal.md:95 (tier-0 row).** Make two changes:
  - replace "on benchmark v6 (reading of Result 116" with "on benchmark v7 (reading of Result 116";
  - replace "calibration rows of `principle-c1` not yet declared" with "on the rows its constants never saw, 3 of 8:
    one KKH data set, wall family, Re_τ about 150; the other 5 are separated rows with no solver".
- **Lines 9 and 171** state the goal ("fitted once" as the rule), not a claim about `principle-c1`. They need no change.
  The same goes for README.md:9 and README.md:161, which are outside the generated block.

## Dated entry

- **2026-12-19 (owner decisions, on the principle-c1 calibration audits and the benchmark v7 audit).**
  - **Calibration rows are declared per column**, in `constants/calibration/principle-c1.json`, `komega2006.json` and
    `sa.json`.
  - **One standard applies to every column, at data-set level** (full text in `principle-c1.md`). A row is
    calibration in any of these cases:
    - a constant was fitted on that row's data set;
    - "the choice that governs the row was first fixed in a commit that showed that row's outcome" (the referee,
      verbatim). It is extended by us to the outcome of the row's data set, and to a model's defining publication;
    - the row cannot be excluded: the calibration data are unknown and the data set is older than the source (our
      clause);
    - the data set is from the same year as the source, or the band mixes dates (our clause; ambiguous means
      calibration). **This clause has not been judged.** Without it, k-ω would read up to 21/59 and S-A up to 27/67.

    Rows counted under the last two cases are labelled unverified. Flow class alone never makes a row calibration.
  - **Benchmark v7 prints each column's never-seen rows beside the headline.** These are different sets of rows, not a
    ranking:
    - Principle: 3 of 8.
    - k-ω 2006: at least 18 of 55.
    - S-A: at least 26 of 60.

    The references' counts are lower bounds and partly unverified, with respect to their constants and unread
    sources only, not to benchmark conventions. Result 116's F8 convention was chosen with every column's APG outcomes
    known.

    The headline, rows, bands and weights are unchanged.
  - **The Principle's never-seen passes are the three KKH fixed-wall rows only.** They come from one data set, one
    family, at Re_τ about 150. The KKH moving-wall rows were dropped at v3, after the Principle's misses there were
    known; the committed reason is conditioning. Free shear is calibration, because the edge reading (R18) and the
    self-similar branch (R50) were chosen with those rows' outcomes in view.
  - **The references' declarations are incomplete.** For S-A they rest on a secondary source (Bin et al. 2023); no
    lawful copy of the 1992/1994 papers was found. For k-ω, Wilcox 2008 was read, but the 2006 book was not.
  - **`principle-c1` predates the fitted-once rule and is kept and disclosed.** Condition 2 ("calibration flows, script
    and objective committed before the fit; the fit runs once") is not met. The main reason is that **the fitting
    scripts were committed with or after their runs**. In addition, κ, A and p were fitted three times (46e2d60,
    2a1edec, 8ba34779), and s was picked from a printed grid (s = 0, ½, 1). q and c were fitted with earlier companion
    values and never refitted; this is disclosed but is not itself a breach.
  - **`principle-c1` is tested forward with no refit.** Every new flow is scored blind with it first, and the drift
    and sensitivity checks of "Keeping the constants honest" apply. A refit would be a new version, under a
    calibration declaration committed before the fit.
