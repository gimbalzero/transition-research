JUDGE REPORT  mode=AUDIT difference check  item=B1D wall solver  commit=e624b66

**VERDICT: UPHELD WITH LIMITS.** The solver changes are right. One thing must be fixed before any row is run: the row runner throws away the finer-grid labels and the plain-mean value.

I solved no benchmark row, compared no model result with a target, and did not open the injection data or the vault.

## FINDINGS (most serious first)

**1. [decides, before scoring] The labels and `gap_mean` never reach a record.**
- `tools/b1d_run_rows.py:87` calls `rows_map.run_case(case, group, model)` without `beside`. `run_case` then discards both.
- I ran `wall_part` with stubs in place of the solver and a forced failure label. The record held only `inputs, solves, value_centre, w`. The same call with `beside={}` returned `finer_grids` and `gap_mean`.
- The adapter prints nothing when the fields are missing and does not complain (`finer_notes`: "Empty if no record carries them").
- So a scoring run today would do the extra grids and lose them, and SPEC section 4 would not be met. No status or score is affected.
- The runner on main at my fetch has the same gap.

**2. Curved channel (question 1): correct.**
- Both codes and the exact laminar solution now use int w r dr/(r_c H) = 1. The laminar log replays OK.
- Off-row, Re_b 84000, first code at 3200 intervals, R = 3.3, 5.4, 9, 11, 22, 38, all three models: the largest difference between the codes is **0.0014%**. The plain-mean variant agrees equally well.
- **Outside the curved channel nothing changed.** I compared the solver of 6b620d6 with this one on 48 flow and model pairs, at 200 and 400 intervals, on 16 flows. All are bit-identical. The second code is also identical on the 14 flows where I compared it (not sink or rough channel). I did not run injection; the diff has no line that touches it.
- [limits] Using the plain mean instead raises C_f at R 3.3 by 0.45% (S-A), 0.55% (k-omega) and **0.75% (SST)**. SPEC section 12 says "up to 0.5%". I had not measured SST in round 2. The band is 1%.
- [minor] The code, the equation page and the laminar script cite "SPEC section 6" for this definition. It is in SPEC section 4.

**3. Finer grids (question 2): the labels are right where they are produced.**

SST, first start:

| Case | Wall | Accepted at | Later grids | Label |
|---|---|---|---|---|
| R 5, Re_b 30000 | convex | 400 | 800 converges; 1600, 3200 fail | failed |
| R 5, Re_b 30000 | concave | 400 | 800 moves 1.07%; 1600, 3200 fail | failed, and moved |
| R 7, Re_b 20000 | convex | 400 | 800 converges; 1600, 3200 fail | failed |
| R 7, Re_b 20000 | concave | 800 | 1600, 3200 fail | failed |

- "Moved" is measured against the accepted value. **I agree with that reading.** The label qualifies the scored number, and comparing neighbouring grids would miss a slow drift.
- The unit tests show that the records are the same with and without the finer grids.
- [limits] For Delta U+ rows, the smooth and the rough solve are labelled separately, but not their difference, which is the scored quantity. Two moves just inside the limit can add up to nearly twice it with no label.

**4. Record corrections (question 3): complete and honest on the point asked.**
- The plan, case file, sweep script, verification page, equation page and state file all name the row, the three models, both starts and both codes. They say that only states and differences were printed. That is true.
- Still stale [minor]:
  - `solver_verification.md` says "Solver at commit 6b620d6" and shows the old curved results.
  - It calls the unsettled rough-pipe values "single-code" and does not mention the new refinement log.
  - It still lists `turbmom_b1d_solver_free_exact.py`, which was deleted.
  - Two places still say "owner to confirm" about failed grids. SPEC has settled that.
  - "On 800 intervals and finer the iteration does not converge" is path-dependent: 800 converged for me.

**5. Adapter (question 4): a "not settled" line never counts as a pass.**
- It adds no difference and no pass. Unknown wording is refused. The adapter and solver tests pass (59 passed, 2 skipped).
- For SST on the curved channel the pair then rests on the sweep lines that did settle. That is what SPEC section 8 asks.
- If no settled comparison exists in its sweep group, the pair becomes single-code.
- The committed `compare` log is refused at present ("line not understood", line 84), because it is in the old format. So the adapter cannot run until that log is redone.
- [limits] The adapter cannot tell that a log was made by older solver code. The committed curved sweep log still comes from the plain-mean solver, and its format would be accepted. That rerun must be in before scoring.

**6. Rough-pipe refinement log (question 5): UPHELD.**
- It replays identically, digit for digit.
- At r/k 13.3 and 14.4 (k-omega, SST) and r/k 18 (S-A), all at Re_D 1e6, the codes agree within 0.031%. None is a row.
- The second code settles by 640 to 1280 elements. The remaining difference is mostly the first code's accepted grid.

## MY FOUR "MUST CHANGE" ITEMS (question 6)

| Item | State |
|---|---|
| 1. Curved-channel u_b | code closed; committed curved reruns pending |
| 2. Finer grids to 3200 with a flag | solver closed; **open in the row runner** (finding 1) |
| 3. "No row solved" and the SST R 5 entry | closed, apart from the wording in finding 4 |
| 4. The four older logs | complete versions, made after the round 2 fixes, are committed (e3c08b7). Their non-curved results stay valid, because that code path is bit-identical. The current reruns are needed for the curved lines and the `compare` format |

## WHAT MAY BE SCORED

"Now" means the solver is ready. Every entry also needs finding 1 fixed and a `compare` log the adapter can read.

| Flow | S-A | k-omega | SST | Still depends on running logs |
|---|---|---|---|---|
| channel, pipe, open channel, annulus, Couette | now | now | now | `compare` format only |
| Couette-Poiseuille (four), rotating channel, rotating pipe | now | now | now | `compare` format only |
| injection (reference models) | now | now | now | `compare` format only |
| supersonic channel, pipe | now | now | now | `compare` format only |
| fully rough pipe | now | now | now | none beyond that; second-code support at low r/k is now committed |
| fully rough and transitional channel | now | now | now | `f5t` rerun is a confirmation |
| sink | now | now | now | `sinkfloor` table beside the SST rows; `sink_1` processor dependence |
| curved channel | **after reruns** | **after reruns** | **after reruns, labels printed** | curved sweep, `compare`, `status`, curved finer-grid log |

- **Sink:** the part 1 cases run from K 1.2e-6 to 1.54e-6, so they surround the row at 1.5e-6. If the processor changes a status there, and not just a digit, that row waits.
- **Curved channel:** I expect no surprise, because my own runs agree within 0.0014%. The evidence must still be in committed logs.
- No pair is single-code. If a rerun shows a difference above 0.1%, that pair is "not run".

## SMALLEST LIST OF WHAT MUST CHANGE
1. The row runner must keep `finer_grids` and `gap_mean`, and a wall record without them must not pass silently.
2. Commit the curved sweep, `compare`, `status` and curved finer-grid logs made on this solver.
3. Correct SPEC's "up to 0.5%" (0.75% for SST at R 3.3) and the stale lines in finding 4.

**MAY CLAIM:** both codes and the exact solution use the source's bulk velocity and agree off-row; nothing else in the solver moved.

**MAY NOT CLAIM:** that a scoring run today would print the labels; that the committed curved sweep or `compare` lines were made with the new definition.

## NOT CHECKED
- The running reruns, and the cause of `sink_1`'s processor dependence.
- The manufactured solutions on this commit. The script does not use the changed constraint, and I reran it with identical output at 6b620d6.
- The second start of the labelled cases in finding 3. R 5 with starting u_tau 0.055 was not rerun with the new definition.
- The free-shear and version 1 parts of the adapter, beyond their tests.
- Clean-up: my worktree is removed. `/tmp/verify_logs_v8wogkas` from round 2 is still there.
