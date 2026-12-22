JUDGE REPORT  mode=GATE  item=B1D free shear, k-omega  commit=5597c8e0
(also 6b64fb3e: solver, tools and SPEC are identical, so either commit serves)

**VERDICT: LAUNCHABLE WITH LABELS.** All five k-omega rows may be solved once.

**1. False convergence: none; the measure (1) failures are harmless (decides).** They are neither round-off nor an unsolved equation: Newton stops at its tolerance. I used my own central-difference Jacobian, with steps relative to the local distance from the edge velocity. Cases: plane jet and plane wake at C 0.92 and r = 0.3 (start 1), r = 0.55 (both starts).

| Case, grid | Measure (1) | After 1 correction | After 4 |
|---|---|---|---|
| r = 0.3, 1600 | 4.7e-2 | 2.4e-4 | 8e-14 |
| r = 0.55, 3200 | 2.7e-2 | 2.5e-4 | 2e-13 |
| Plane wake, 3200 | 7.4e-3 | 1.2e-4 | round-off |
| Plane jet, 1600 | 2.0e-3 | 3e-6 | round-off |

- S moves by at most 2e-8 of the limit. Corrections are at most 8e-6.
- (limits) The criterion written beforehand still failed. Say so.

**2. Orders and r = 0.6.**
- **Orders:** already ruled in `b1d_solver_free_diffcheck.md`. Its S-error condition is met: at most 5e-5 from 800 intervals.
- **Second code:** r = 0.55 (start 1) and 0.75 agree within 0.05%, which meets condition D. At 0.85 the second code's state is not a solution.
- **"1600 fails, 800 accepted":** under SPEC section 4, 400 and 800 agree, so 800 is the score and the status is "turbulent". The label "finer grid failed" changes nothing. At r = 0.55 I reproduced this from both starts, and through the runner's record from start 1.
- **r = 0.6 may be scored.** The 1e-3 limit was in SPEC before the first logged solve. The tolerance check at 800 was never run there, so "unconverged" remains possible and would stand.
- **Its entry must say:**
  - solved in development, with the 4.2e-4 change known beforehand;
  - "finer grid failed", if it occurs;
  - second start checked by one code only near this ratio.
- (limits) Section 10 is incomplete. Logs from 2026-12-21 23:29 onward (45a94948, 5a9207c7, 10c43a69) already show r = 0.6 k-omega solves with about the same change.

**3. Needed before launch: nothing still running.** The r = 0.5 and 0.55 log is in. Round wake is unscored. Full replays are needed before publication.

**4. Settings.**
- The solver file is unchanged since 2ffc6a8b (10:36 UTC). Starts, limits and stop test are unchanged after 16:25, as is SPEC's free-shear text. I found nothing chosen from row values.
- **S-A launch ruling stands.** It already bars "blind". Add this label: the plane-jet S-A value was seen in development, before launch.

**Launch:** `--solver free --index` 0, 1, 2, 4, 5 with a fresh `--out`. The permission must name the commit.

**MAY NOT CLAIM:** a blind test; second-order fields at limiter switches; no solution where a grid fails.

**Disclosure:** a search printed one SPEC line with older in-house r = 0.6 results, relative to target. I used nothing from it.

NOT CHECKED: round jet and r = 0 with my own test; full replays; the adapter on a k-omega record. No scored row was solved. Temporary directory removed.
