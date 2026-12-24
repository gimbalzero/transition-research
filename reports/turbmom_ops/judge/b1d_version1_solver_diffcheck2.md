JUDGE REPORT  mode=GATE difference check 2  item=B1D version 1 solver  commit=883c1cc8

**VERDICT: FROZEN WITH LIMITS**

The rule and its numbers are unchanged, the correction measure works, and the log reproduces exactly. No solver change is needed. The log is not tied to the solver file, and that must be closed before scoring.

**ANSWERS**

**1. What changed**
- `sigma.py`, `version1_statement.md` and the frozen scorer have the same hashes as at 210b34f.
- Four changes were made in `b1d_v1.py`:
  - only named numerical failures count as "unconverged" (finding N2 of the last report);
  - a failed check solve moves on to the next grid (SPEC section 4 step 3);
  - the correction measure was added;
  - failures are recorded.
- Off-row answers are unchanged. The log shows this for 20 cases. I ran three curved-channel cases on both versions, and the records are byte-identical.

**2. Correction measure: right.** All tests were off-row, checked against `frozen_inputs.json`.

| Test | Result |
|---|---|
| Own dense central-difference calculation, 15 wall cases, clean and with a 1e-4 disturbance | disturbed states agree to all printed digits; clean states all at 4e-11 or below |
| Wall stress spoiled by 3e-5 to 1e-3, 14 flows | all flagged; predicted shift matches the true error (within 4%) |
| One grid spoiled (400, 1600 or the tight solve) | mark reaches the record, shift correct |
| Supersonic temperature loop stopped early | correction 2 to 3 times the true error |
| 76 off-row cases (neighbours of every solvable wall row, plus Corenflos band edges), 5 grids, 2 starts, 2 tolerances | no false flag; largest 7e-11 |

**3. Logs**
- **No hash in line 1 of either log.**
- I re-ran both scripts on this commit's files. All 190 and 29 lines are identical.
- There is no FAIL, unsettled or not-compared entry. The six "no solution" lines are the expected Corenflos band, and the second code agrees.

**4. Runner and adapter at 3527e1b: compatible.**
- `b1d_v1.py`, its log and `b1d_v1_rows.py` are the same files there. The 53 version 1 and permission tests pass.
- The plan covers all 117 scored rows plus 2 reported ones. The 13 rough-wall rows (7 fully rough, 6 transitional) are recorded "cannot run: no defined form". The two injection rows are left out and read "not run".

**FINDINGS**
1. **[limits; close before scoring] A stale log would be accepted.** `read_v1_log` in `tools/b1d_adapter.py` uses `read_log`, not the hash-checking `tagged` used for the reference models. I gave it the 210b34f log and it was read without complaint. Today's log is right only because I replayed it.
2. **[limits] The sink flow does not follow SPEC's wording.** SPEC asks for central differences; `sink()` uses one-sided ones.
   - At six K values on two grids, clean and disturbed, both agree to the printed digits. Converged corrections are about 1e-16.
   - I accept it for version 1 while sink corrections stay below 1e-8. Above that, recompute centrally.
3. **[limits] The committed check skips the curved channel (10 rows).** Parts C and the old-record comparison leave it out, yet `v1_solver.md` says every off-row record is compared. My runs fill the gap: corrections at or below 2e-12, records identical.
4. **[limits] What the measure cannot see.**
   - Errors below 1e-5, by design.
   - A single-node stress error of 1e-3 in the sink flow, which reads only 2e-6 to 5e-6.
   - A wrong but exact solution.
5. **[minor]** For a hopeless state (wall stress 30 times too high; pipe, Cheng) the measure raises "math domain error" instead of "inf". The part stops without a record, so nothing false is scored.
6. **[minor]** Near zero wall friction (CPQS) the measure overstates: 2.5e-3 for a true error of 5e-6. This errs on the safe side.
7. **[expected]** One off-row neighbour of a Corenflos row has no solution. "Unconverged" is a legitimate outcome there.

**5. STILL OWED BEFORE SCORING**
1. SST's scores published and judged.
2. Finding 1: tie the log to `b1d_v1.py` and `sigma.py`, or have the judge confirm both hashes and the replay at the launch commit.
3. `b1d_v1.py` still 743708f9… at launch; any change needs a new replay.
4. A launch permission naming `v1`, that commit and the output directory.
5. The register `versions.md` updated: it still lists "small adapter fixes" as owed.
6. Any held row ruled on blind before comparison.

**MAY CLAIM:** the solver solves the frozen page off-row, and unconverged wall states above 1e-5 are detected.

**MAY NOT CLAIM:** uniqueness; that a small correction proves the right solution; any correction test for free shear (it has none); that version 1 can pass all 117.

**NOT CHECKED:** any scored row or target; injection; the vault; run1; mixing r = 0; a full runner launch; `verify_logs.py` itself (I ran the check script with a pool of 2 instead of its 4).

**Housekeeping:** for some minutes my tests overlapped the replay, so I exceeded two processes. My worktrees and temporary directory are removed. No repository file was changed.
