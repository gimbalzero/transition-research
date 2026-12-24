JUDGE REPORT  mode=AUDIT (narrow: class differences)  item=b1d ke_status, residual_d  commit=e74ee36 (CI run 51300672876 at ca142264)

**VERDICT: UPHELD WITH LIMITS.** No published score, status or earlier ruling changes for any model. The helper has the wrong cause in (a) and an incomplete account in (b).
- **(a) ke_status:** a class log is allowed, on conditions.
- **(b) residual_d:** no class log with the script as it is. One is allowed after a named change.

## 1. What differs, and why

**(a) ke_status, case `sink_hi`, start 1, 200 intervals.** I ran the case on both classes and traced the first solve.

*Difference*
- The two "failed check solve" lines are the only non-rounding difference. All 53 result lines have the same status, value, pair, finest value and label.
- (minor) The held-row corrections differ by up to 3.8e-8 (6.4e-8 against 2.6e-8, `sink_hi`). The note says "1e-8 or less".

*Cause (limits): the note compares two different algorithms.*

| Step | AVX-512 | AVX2 |
|---|---|---|
| Newton | gives up after 48 steps | same |
| Coupled march | hits its 1500-step cap | converges in 78 steps, raw residual 3.9e-13 |
| Split march (tried only if the coupled one fails) | fails, raw residual 4.2e228 | also fails when I force it, 1.3e80 |

- The AVX-512 coupled march does not run away. It ends at scaled residual 3.6e-5, inside the 1e-4 limit.
- Its Re_theta is 332.59778530980 and H 1.6654226259856, equal to the AVX2 state in every digit that matters.
- Only its change test is never met. It measures eps relative to its local value, and in the free stream eps is about 1e-21 against a maximum of 0.17. The largest change over 1001 long steps never fell below 0.65.
- So the solved state is the same, and AVX-512 rejects it on free-stream rounding.
- `baseline_ke.md` lines 191-201 already describe this for a k floor of 1e-14. It now also occurs off-row at 1e-12, the floor the scored rows use. That is new and is not on that page.

**(b) residual_d.** I replayed part `kw 81` on both classes. My replay gives the runner's lines for that part. There are three separate causes.

1. **(decides) The solved state differs.** On AVX2, start 1 has five converged solves with φ = ω^(-1/2) ≤ 0 at interior nodes:

   | Intervals | Solves | Nodes with φ ≤ 0 | Lowest φ |
   |---|---|---|---|
   | 200 | 2 | 3 | -1.2e-2 |
   | 400 | 2 | 2 | -2.4e-6 |
   | 800 | 1 | 2 | -1.6e-8 |

   - AVX-512 has none. This is the finding already ruled on in `b1d_kw_sink_omega_sign.md`.
   - It gives all of 11 against 8 accepted, 1 against 0 check, and 32 against 30 NOT HARMLESS.
   - **The log calls three of these five invalid states "harmless"**: 400 accepted, 400 check and 800 finer. The note does not say so.

2. **(limits) A finer residual sits near the line.** Outside `kw 81`, three SST solves at 1600 intervals cross 1e-4:
   - `channel.Ub.Re547`, start 2: 4.4e-4, on AVX-512 only.
   - `rough_channel.dU.Retau750.kplus75`, start 2: 1.0e-3, on AVX-512 only.
   - The same rough row, start 1: 2.2e-4, on AVX2 only.
   - `kw 81` also gains one 1600 solve on AVX2 with rel 0.25 and correction 1.2e290. That is not "near the criterion". `sink_kw_free_stream.md` calls it an outer-edge step that no record rests on; I did not confirm that.
   - The count adds up: 155 + 4 + 1 + 1 - 2 = 159.

3. **(limits) The statistic is 0/0.** All 28 side-solve NOT HARMLESS lines, on both classes, are the `w` equation of a rotating pipe in the inertial-frame side solve.
   - In the case I solved (N1, SST) `w` is 1e-19 to 1e-20 against `u` of about 1, so it is zero to rounding.
   - Its rel is 1 by construction, and node, sign and glob are noise. This explains the 28 side values I left undiagnosed in `b1d_solver_check_runs12.md` finding 7.
   - Free-stream k and u nodes in the sink rows move for a similar reason.

For every group of solves with equal counts on both classes, the harmless / NOT HARMLESS words are identical. CI's "252 differ" is mostly line shift.

## 2. Published results

- **k-omega, `sink_flow.Re_theta.K2.75e-06` and `sink_flow.H.K2.75e-06`:** the only rows touched. The published values are from AVX-512 and valid. Both rows fail on either class. The earlier ruling stands.
- **SST:** two rows have finer-grid residuals that cross the line. No accepted value is involved.
- **k-epsilon:** I read the records. All 99 rows and 198 starts converged, with no failed check, no failed finer grid and no refused solve. The largest correction is 3.7e-7.
- **k-epsilon limit:** the three sink cases (six rows) start their ambient sequence on 200 intervals, where the off-row failure occurs. Their statuses on AVX2 are untested.
- **S-A, SSG/LRR-omega, version 1:** nothing here touches them.
- "Free of false convergence as tested" (runs 1 and 2) remains an AVX-512 statement.

## 3. Conditions

**(a) ke_status: class log allowed.** Statuses, values, pairs and labels are equal, and the failed solve reached the same state. The failure stays printed in the `.log`. Conditions:
- **A1.** Take it from a complete replay of all 36 cases in a fresh tree, and show it agrees with the runner's artifact line for line. Leave the `.log` unchanged.
- **A2.** Correct the note's cause and "1e-8 or less" as above.
- **A3.** Add to `baseline_ke.md`:
  - the off-row failure also occurs at floor 1e-12;
  - the published records had none;
  - row statuses on AVX2 are untested.
- **A4.** Fix the checkpoint. `out/b1d_ke_status` is keyed by source and case, not machine class, and the script ignores `UNIFY_FRESH`. A replay in a used checkout, or on the other class, can return saved answers and pass without solving. It must honour `UNIFY_FRESH=1` before the class log is made.

**(b) residual_d: as it stands, a class log would commit three invalid states as "harmless".** Allowed only after:
- **B1.** On every converged solve of the replayed parts, not only those above 1e-4, the script counts interior nodes with k ≤ 0 or the ω variable ≤ 0. An affected solve is printed "INVALID STATE" in place of either word. Totals per kind are printed even when zero.
- **B2.** The frozen criterion, the two harmless limits and the existing numbers stay unchanged. The new test is labelled as added after the ruling.
- **B3.** Side solves print max|w|/max|u|. Where `w` is zero to rounding, the line says the `w` measure is undefined. The old word and count stay visible.
- **B4.** The AVX-512 log is remade and every old field is identical. The AVX2 log is a full replay whose old fields match the runner's artifact.
- **B5.** Expected INVALID counts are 0 on AVX-512 and 5 on AVX2 (200: 2, 400: 2, 800: 1). Any other count, or another part, comes back to the judge.
- **B6.** The note files it as the record of a ruled finding, not as drift. It lists all three causes and cites `b1d_kw_sink_omega_sign.md`.

**Both:** the comparison ignores differences below 0.1, so an OK is no evidence that small residuals agree. State this, and do not change the tolerance.

## 4. Other logs

**Already reported by CI, not covered by the note:**
- **`solver_residual` (pool 1):** 146 lines differ, in node position, `rel` and, on four lines, the unknown. The largest newton is 4.2e-7 and 0 of 740 are flagged on both classes. A class log is allowed under A1, with an entry giving these numbers.
- **`rc_second_channel` (pool 3):** both runs failed to converge, and values of unsettled solves were printed. e74ee36 no longer prints them.
- **`rc_formula`, `rc_residual_swirl`, `rc_mms`:** one line each, a stale header. They agree with the logs at e74ee36.
- **`ssglrr_saved` (pool 5):** FAIL, IndexError at line 91, because the resumed child printed nothing. This is not rounding, and a class log cannot cover it. Its cause must be found.
- **`ke_second_floors` (pool 3):** also DIFF. I did not examine it.

**Pool 5 ran on an AVX-512 machine (EPYC 9V45).** Its OKs say nothing about AVX2.

**Still running, judged from the committed logs only:**

| Risk | Logs |
|---|---|
| High | `rc_residual` (pool 7: same 0/0 `w` lines and words); `solver_residual_rt8` (pool 2: max residuals of 19 to 40 at 3200) |
| Possible (print failed or unconverged solves) | `rc_grids`, `rsm_free_second` (2); `solver_sinkfloor`, `runner_ambient_one`, `ssglrr_free_cause` (4); `ssglrr_more`, `runner_domain_every` (6); `runner_domain_one` (7) |
| Low | `residual_c` (7), unless a status word flips |

A changed status, accepted value, pair or invalid-state count in any of them comes back to the judge.

**MAY CLAIM:** both differences are explained; no published row changes; the k-epsilon states agree where AVX-512 reports failure.

**MAY NOT CLAIM:**
- that AVX-512 "runs away" there;
- that all other residual_d differences are near the criterion;
- that "harmless" means valid;
- that row statuses are the same on AVX2.

**NOT CHECKED:**
- full replays of either script (I ran `sink_hi` and `kw 81`);
- real AVX2 hardware, except through CI's artifacts;
- the SST differences by re-solving; `w` in the other 27 side solves;
- pools 2, 4, 6 and 7; the cause of the `ssglrr_saved` failure.

**DISCLOSURES**
- A filter on the pool 3 output let through one line pair of the closed `ke_second_floors` log (start x10, S 0.00028207 against 0.13672, both `settled=False`). I did not open or run the script, its log or `launch_ke_free.md`, and I used nothing from it.
- The `solver_residual` log I compared contains off-row injection cases. I solved none and opened no injection data.
- Benchmark rows solved: only `kw 81` and one rotating-pipe side solve, both part of `residual_d`.
- Nothing was committed or pushed. My two worktrees and my temporary directory are removed.
