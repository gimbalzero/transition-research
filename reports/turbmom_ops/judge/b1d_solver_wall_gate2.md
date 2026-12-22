JUDGE REPORT  mode=AUDIT round 2  item=B1D wall solver  commit=6b620d6

**VERDICT: UPHELD WITH LIMITS.** The curved channel (all models) is "not run" until its bulk velocity is defined.

One-sentence reason: the faults of round 1 are fixed and two independent codes agree at off-row points for every flow and model. However, both codes share a curved-channel input that is not the source's, and the SPEC section 4 test can accept a false convergence for SST there.

I solved no benchmark row and compared no model result with a target.

## FINDINGS (most serious first)

**1. [decides, curved channel only] Bulk velocity (question 7).**
- I integrated all 25 `*_stats_out.dat` files with zero wall values.
  - Interpolated, the r-weighted mean, int U r dr/(r_c H), is 0.99997 to 1.00000 in every file.
  - The plain mean runs from 0.9979 to 1.0004. At Re_b 87000 it is 0.99876 (R 3), 0.99832 (R 6), 0.99864 (R 10), 0.99925 (R 20) and 0.99966 (R 40.5).
- **Which definition:** the source's data are normalised with the r-weighted mean. That is therefore the U_b in the row's Re_b and in its C_f.
- Two texts are looser: the README's "gap average ≈ 1", and the row note's "constant flow rate". Read literally, a flow rate is the plain integral. I did not see the paper's own definition.
- **Size:** at Re_b 82000 on the r-weighted definition, C_f on both walls changes by:

| R | S-A | k-omega |
|---|---|---|
| 3.4 | -0.41% | -0.52% |
| 5.4 | -0.09% | -0.20% |
| 7 | -0.04% | -0.12% |
| 11 | -0.01% | -0.05% |
| 18 and above | under 0.02% | under 0.02% |

  - This is half the 1% band at the smallest R, more than the coordinator's 0.3%. SST was not measured.
- **Ruling:** this is a correction of the solver and of `solver_equations.md` section 6, not a change of the benchmark. No centre, band or input number moves.
  - SPEC is silent and the row note can be read the other way, so a dated clarifying line in SPEC section 12 is needed before scoring.
  - Print both values. Score only the r-weighted one.
- The second code has the same definition (`b1d_second.py`, `outputs`), so the comparison could not show it. My round 1 called the row mapping correct and missed this.

**2. [limits] False convergence is reproduced (question 4).** SST, curved channel, R 5, Re_b 30000:

| Starting u_tau, start | n = 200, 400 | 0.1% test | n = 800 and above |
|---|---|---|---|
| 0.05266, start 1 | converge | accepted at 400 | converge, but concave C_f moves from 0.0057128 to 0.0057051 (0.13%) |
| 0.05266, start 2 | converge | accepted at 400 | fails at 800, 1600, 3200 |
| 0.055, both starts | converge | convex passes, concave misses (0.101%) | fails at 800, 1600, 3200 |

- "Fails from 800 on" is therefore true for three of the four paths, not all.
- `both_starts` with the scorer's rules returns "turbulent" for both walls on grids 200/400. **So yes, SPEC section 4 can score such a pair as converged.**
- R 7 (Re_b 20000) and R 27 (Re_b 23151) are accepted at 800, converge at 1600 and fail at 3200. One extra grid is not enough.
- **Where it is a risk:** I found it only for SST on the curved channel at low Re_b (20000 to 30000).
  - Near the rows (Re_b 84000 and 91000, 14 cases, R 3.3 to 37), every grid to 3200 converged. R 3.2, 10.4 and 21 did so to 25600.
  - I also ran 264 scans to 3200: every row case shifted by 4 to 6%, all three models, one start each. No accepted pair later failed or moved by more than 0.1%. The accepted value was always within 0.06% of the 3200 value.
- **A check that changes no limit:** after acceptance, solve on to at least 3200, print each grid's value and whether it converged, and flag a later failure or a move over the limit. This is needed for SST on the curved channel and is cheap everywhere. The frozen status stays; the flag is a label.

**3. [limits] A benchmark row was solved, and the record denies it.**
- Sweep case `rough_pipe` 2 (r/k 15, Re_D 1013911) is row `rough_pipe.lambda.rk15.logRe6.006` (15, 1013911.39).
- It was solved with all three models, both starts and both codes.
- False statements: the plan and the case file ("None is a row"), `turbmom_b1d_sweep_common.py`, and `solver_verification.md` and `solver_1d_STATE.md` ("no row solved").
- The log prints only states and code differences, no lambda, and nothing was compared with the target. It must be disclosed. No other sweep case is a row; the nearest others are 0.4 to 2% away in the driving parameter.

**4. First audit, finding by finding**

| # | State | Evidence |
|---|---|---|
| 1. k-omega false laminar | **closed** | 245 further off-row k-omega solves (channel, including near-repeats at Re_tau 100 to 3000, pipe, Couette, open channel, rotating pipe, supersonic pipe, rough channel): none fell to laminar. The 88 k-omega neighbour scans: none. At Re_tau 30 both codes correctly give max mu_t/mu below 1. This is a sample, not a proof |
| 2. Rough-channel status | closed | smooth and rough solves are recorded and tested separately |
| 3. SST rough pipe at low r/k | **closed** | r/k 13.3 and 14.4 converge to 6400 or beyond the accepted pair with no failure, and match the second code within 0.001% |
| 4. Departures from SPEC | partly closed | exceptions, failed levels and "cannot run" are fixed. The sink ambient sequence is still settled only on the first converged grid |
| 5. Equations | closed | the changed forms were read; manufactured solutions rerun with output identical to the log |
| 6. Section 8 checks | partly | laminar replays OK; the four older logs are pending |
| 7. SST curved channel | partly | see findings 1 and 2 |
| 8. Omega floor | partly | it is in SPEC on main; the floor sweep waits for its rerun |
| 9. Choices table | closed | rows 11, 12 and 16 updated |
| 10. Unscored outputs | closed | limits now cover scored quantities only |
| 11. Side columns | open (minor) | rotation correction and Wilcox transpiration not done |
| 12. k_s+ ≤ 5 branch | open (minor) | still in no committed check; no row reaches it |

**5. Sweep (question 2)**
- The plan and cases (ea5f81f, 00:31) precede the solver change (6b620d6, 03:58). Only the log-naming line was edited afterwards.
- The 21 logs match the plan's cases, models, starts and 0.1% rule. They add to 1626 passed, 0 failed, 30 unsettled. The largest difference is 0.035%. Channel and curved-channel logs replay OK.
- The 30 solves are 15 case-and-model pairs, both starts each:

| Flow | Pairs | Meaning |
|---|---|---|
| rough pipe, 20 solves | k-omega r/k 12 to 18 (6), SST r/k 12, 14, 15 (3), S-A r/k 18 (1) | The k-omega and SST gaps surround the r/k 15 row. In the cases I refined, the cause is slow refinement in the second code. With 1280 elements it matches the first code within 0.004% at r/k 13.3 and 14.4, both models. For S-A at r/k 18 the second code failed outright; S-A passes at 12 to 16 |
| curved channel, 6 | SST at R 5, 7, 27 | These are exactly the cases of finding 2. The log's "first turbulent" is **not** evidence of a solution there. The nine other SST cases pass |
| Couette, 2 | SST at Re_c 60000 | above every row (highest 46738) |
| sink, 2 | SST at K 1.2e-6 | outside the rows (1.5 to 2.75e-6) |

**6. SPEC details and equation rows (question 3)**
- All five details on main are what the code does. The branch's SPEC predates them. The comment "owner to confirm" at `KEEP_DOUBLING_AFTER_FAILURE` is stale.
- Rows 16 to 20 match the code, with two omissions [minor]:
  - Row 16 leaves out the retry chain on finer grids: Newton, then march from the coarser grid, then the SPEC start.
  - Row 20 leaves out that k and nu~ carry a floor of 1e-6 of the maximum, and that wall values are excluded.

**7. My independent checks (question 5).** 240 neighbour cases, first code at n = 3200 against the second code, covering all three models on all 17 flows without a rough channel.
- 236 settled in both codes. The largest difference is 0.008%.
- Four did not settle in the second code: SST curved R 2.88, k-omega rotating channel (Re_b 31800), and k-omega and SST at r/k 14.4. The last two are resolved above.
- SST on the curved channel at Re_b 84000 agrees within 0.002% at R 3.3, 5.4, 6.7, 9, 11, 17.5, 22.5 and 37. R 3.3, 9 and 11 needed another starting u_tau in the second code.

**8. [minor] Documents.** `solver_verification.md` does not report the sweep. It calls SST at R 5 "unconverged" while the sweep log says "turbulent".

**9. Older logs.** In this commit `compare` stops at the k-omega curved channel. `status`, `f5t` and `sinkfloor` were not regenerated on this code. Waiting for them:
- verification-case statuses and inertial-frame side values;
- the f5t case set;
- whether the floor still decides the SST sink status.

The section 8 second-code requirement does not wait: the sweep meets it on this code.

## TABLE (question 6)

| Flow | S-A | k-omega | SST |
|---|---|---|---|
| channel, pipe, open channel, annulus, Couette | now | now | now |
| Couette-Poiseuille (all four) | now | now | now |
| rotating channel, rotating pipe | now | now | now |
| injection | now | now | now |
| supersonic channel, pipe | now | now | now |
| fully rough pipe | now (a) | now (a) | now (a) |
| fully rough and transitional channel | now (b) | now (b) | now (b) |
| sink | now | now (c) | now (c) |
| curved channel | **not run** (d) | **not run** (d) | **not run** (d, e) |

- (a) Disclose finding 3. For k-omega and SST at r/k 15, the supporting second-code refinement is mine, not in a committed log.
- (b) Transitional rows: the sweep supports them. Print the f5t rerun when it is in.
- (c) Name the omega floor. For SST, print the floor sweep beside the row.
- (d) Until finding 1 is settled and the curved checks are rerun; then "now".
- (e) Also needs the finer-grid print of finding 2.

No pair needs "single-code".

## SMALLEST LIST OF WHAT MUST CHANGE
1. Curved channel: settle u_b, put it in both codes and the exact solution, and rerun the curved checks.
2. SST curved channel: print the finer grids to at least 3200, with a flag.
3. Correct the "no row solved" statements, and the SST R 5 entry.
4. Commit complete reruns of the four older logs. If any disagrees with the sweep, that pair goes back to "not run".

**MAY CLAIM:** on this commit, both codes agree within 0.035% on every sweep solve where the second code settled; the k-omega start-up fault was not found again.

**MAY NOT CLAIM:** that no row was solved; that a pair passing the 0.1% test always has a converged solution; that SST has a solution on the curved channel at R 5, Re_b 30000; that code agreement checks a definition both codes share.

## NOT CHECKED
- Replays: sink sweep part 1 (stopped by me after about 35 minutes); the other 18 sweep logs, including `rough_pipe`, which would solve a row; the four older logs.
- Rough-channel neighbours against the second code (first code only; the sweep covers them).
- R 5.7 and 39 to 25600 intervals (time limit).
- SPEC's stated sizes for the supersonic energy terms; the TMR pages; the source paper's definition of U_b.
- The row runner now on main, and free shear.
- Clean-up: my worktree is removed. An interrupted replay of mine left `/tmp/verify_logs_v8wogkas` (two worktrees at 6b620d6). I left it because I was told to remove only my own worktree.
