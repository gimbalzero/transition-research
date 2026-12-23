JUDGE REPORT  mode=GATE  item=SSG/LRR-omega solver acceptance test  commit=e18e6f64

**VERDICT: GO WITH CONDITIONS.** I could not make the procedure return a false state in 71 off-row runs. But `judge_value` returns "value" for a laminar state, and for a value that its own tighter solve contradicts. Fix that and three smaller things before the merge. A law with new terms or an added variable needs the test repeated.

## FINDINGS

**1. (decides) `judge_value` skips three checks that SPEC section 4 requires.** I fed it made-up records:

| Record | Result | SPEC |
|---|---|---|
| Both starts laminar (largest k/(ων) = 0.1) | "value" | not an answer to a turbulent row |
| Tighter solve gives 3.0 where the pair gives 2.0005 | "value" | may move by less than a tenth of the limit |
| Correction of 1.0, held above 1e-5 | "value" | held, to the judge |

- It checks only that `value_tight` is present, not what it says.
- `b1d_score.py` and `b1d_rsm_answers.py` read these fields for published rows. A fit or an off-row screen that calls `judge_value` alone has no such protection.

**2. (decides, in favour) No false value came out.** Every returned value lay within 0.1% of the 3200-cell value, and both starts agreed there.
- **Constants:** published, LRR everywhere, SSG everywhere, halfway; κ 0.38 and 0.44; σ 0.8 once.
- **Flows:** channel Re_τ 40 to 20000; pipe Re_b 6e4 and 2e7; Couette; annulus 0.05 and 0.3; Couette-Poiseuille near zero stress; rotating channel Ro 0.3 and 1; rotating pipe; curved channel. Five runs were on emulated AVX2.
- False states did occur along the way, all on 100 or 200 cells. Up to 200 cells they can be 170% off.

**3. (decides, in favour) The named weak point held where I tried it.** I started 21 runs directly on 200 cells, as happens when 100 cells fails. The false state then appeared from one start in three of them (U_b+ 55.6, 42.0, 39.5). By 400 cells both starts were right.

**4. (limits) The residual line rejects some right states.** Halfway constants, rotating channel Ro 1, 3200 cells: residual 1.3e-6 in the last cell at the wall, where k is 5e-12 of its maximum. The value is right. The fallback march then passed. This errs on the safe side, but it can send good rows to the judge as "finer grid failed".

**5. (limits) Neither log shows whether the test was exercised.**
- The pipe's false state does not occur on AVX-512, so that PASS is empty there.
- The direct 200-cell result and the rejected solves go to stderr only.
- For the near-zero wall only the fixed wall is tested, not the more sensitive moving one.

**6. (limits) The replay does not protect the friction values.** `verify_logs.py` ignores differences below 0.1. A C_f of 0.0055 in place of 0.0091 would pass, and so would a wrong λ. No committed script makes the comparison at 2e-4. I made it from the two logs, leaving out the injection stand-in. The largest differences are 2.3e-4 (annulus outer) and 8.8e-5.

**7. (limits) A class reference is committed without its row in `nightly_drift.md`.** `tools/class_reference.py` requires one.

**8. (limits) Free shear is not covered.** The wrapper reaches that solver class, but `judge_value` does not read its records.

**9. (minor)**
- The page says the off-row set returns "38 quantities". That count includes the injection stand-in.
- At channel Re_τ 15 the frozen march stops with "Factor is exactly singular". It is not reported as a failed solve.

## RULINGS

**1. Does it meet section 5?**

| Item | Status |
|---|---|
| Positivity on every solve | met |
| Node residual, limit fixed first (a248144, before the code) | met |
| Pair, two starts, grids to 3200, labels to the judge | met except finding 1 |
| Stored cases | met (4 of 4, reproduced on AVX-512) |
| Both processor classes | met; comparison not scripted |

It can still return a false state that both starts share on every grid to 3200. The page says so.

**2. The definition: reword it. My wording was too wide.** Ordinary grid error falls about fourfold per doubling.
- In my runs, 68 of the 69 deviations above 0.1% that I would call ordinary fell by 3.2 to 4.7. The 69th (38.8% off, ratio 1.3) is false: its 200-cell neighbour is false too.
- All 20 others fell by more than 8.
- A size threshold would not do. SST has a real false state only 0.12% off, and the AVX2 annulus one is 1.5% off on the outer wall.

Exact text:

> "Every converged solve further than the pair limit from the returned value is printed as 'converged, not the accepted value', with start, cells and size. It is called **ordinary grid error** only if, for every quantity of the case, its distance from the finest value is 2 to 8 times that of the same start on twice the cells, that finer solve is itself accepted or ordinary grid error, and no other converged solve on the same cells differs from it by more than a tenth of the pair limit. If two solves on the same cells differ by more, or the distance falls by more than 8 times, it is called a **false coarse-grid state**. Anything else is 'not classified'. Only the first name clears a solve."

Where two solves on the same cells differ, the one that meets the ratio test is not the false one.

**3. The difference between the classes: accept it. Do not raise the line or change the procedure.**
- The two values come from different pairs (200/400 and 400/800), and both are within SPEC's limit.
- The reason given for 2e-4, "the two classes solve the same grids", does not hold for returned values.
- Keep the outcome on the page as a miss of the author's own line. Compare like with like from now on (condition 4).

**4. How general is it?**
- **Other constants in the same equations** (any set in `COEF`): general enough. For a new set, repeat the stored cases and the off-row set on both classes. The right values change with the constants, so they must come from the new set's own finest grids.
- **Coefficients that depend on P/ε, or an added transported quantity: not covered.** The columns, the symmetry-zero list and the wrapped classes are written for this model. A subclass with its own `solve` or `march` would escape the wrapper unseen.

**5. CI.**
- `accept_cases` took 2 min 44 s and `accept_set` 13 min 12 s here, one core each on a shared AVX-512 machine. I did not time AVX2.
- Both fit an ordinary pool lane (340 min). No `long_jobs.txt` entry is needed.
- The three tests take 1.4 s. `check_repo.py` showed no failure in its closing lines.

## CONDITIONS

**Before the merge:**
1. `judge_value` returns no value when either start is laminar (`nut_max` below 1, named "laminar"), or when the tighter solve moves the value by a tenth of the limit or more. A record with a correction above 1e-5 goes "to the judge". A missing field counts as not passed. One test for each.
2. The wording of ruling 2 goes into the page and the script's output, and the logs are made again on both classes.
3. `nightly_drift.md` gets the row for `turbmom_b1d_ssglrr_accept_set.x86v3-haswell.log`.
4. Page, section 4: "Returned values are compared within SPEC's step-2 limit, because the classes may accept different pairs. Values on the same cells, at 3200, are compared at 2e-4. The first comparison, on returned values at 2e-4, had one miss (annulus outer friction, 2.3e-4), and the line was changed after it was seen." A committed script makes both comparisons and prints PASS or FAIL. The 3200-cell values are printed.
5. Page, section 2: "This function is not a SPEC status. Published rows still go through the scorer. Free-shear rows are not covered."

**Before version 2 is solved:**

6. The stored-case log prints whether the false state was met on that class, and adds the moving wall and the direct 200-cell start as its own line.
7. Page: "For a new set of constants the stored cases and the off-row set are run again on both classes, with right values from that set's own grids to 3200. For a law with changed terms or an added variable, the following are repeated first and judged: the column layout and symmetry-zero list; positivity of every variable that must be positive; a check that the wrapper reaches that solver's `solve` and `march`; manufactured solutions and a second code; a search for its own false states, stored as new cases; both starts and both classes. Two states that persist to 3200 cells are reported as 'not unique', not removed."
8. Every off-row solve goes through `tools/b1d_row_guard.py`. The scripts now use the weaker `check_not_a_row` and `is_frozen`. I checked the wall stand-ins, except injection, with the guard: all clear.
9. The fit of the version 2 plan reads one start on 400 cells, so its inner values are not accepted values. Its final points must pass this test.

**MAY CLAIM:** under this procedure the known false states of the published model, and those met with constants between LRR and SSG, did not come out as values.

**MAY NOT CLAIM:**
- that false states are excluded, or that a passed solve is a right state;
- that the test covers a law with new terms, or free shear;
- that a green CI replay confirms the friction values.

**NOT CHECKED**
- `accept_cases` and `accept_set` replayed on AVX2; I ran five cases of my own there.
- `verify_logs.py` was not run. I ran both scripts directly: same results on AVX-512, injection lines left out of my comparison.
- Sink and supersonic flows with other constants; the open-channel, flow-rate and shear-free-wall cases with other constants.
- Rotating channel Ro 3.5: stopped by me after more than 15 minutes without a result.
- Whether the ratio test of ruling 2 holds for every quantity; I tested the first quantity of each case.

**DISCLOSURES**
- About 73 case runs, two starts each, all off-row, no data compared.
- The guard stopped one: channel Re_τ 3000 with LRR constants came within 1.07% of an open-channel row on its outcome. Its value was not printed or used. It is a solve near a row, so the coordinator should enter it in the register.
- I opened `frozen_inputs.json` through the guard only, and no scores or closed data.
- My worktree and scripts are removed. Nothing was committed or pushed.
