JUDGE REPORT  mode=GATE final check  item=B1D row runner, wall flows S-A and k-omega  commit=8071405

**VERDICT: NOT TESTABLE yet.** The runner works end to end with the real solver, but the documented launch command would also solve SST, and the solver's own checks are not yet usable.

## CODE CHANGE, NAMED NOW
**1. [decides] `start` cannot be limited to S-A and k-omega.**
- `all_parts` (`tools/b1d_run_rows.py:502`) always takes all three models, and `--model` acts only on `part`. `start --wall-only` therefore solves 264 parts, SST included.
- Either `start` gets a model choice, or the launch uses only `part --model sa` and `part --model kw`. I ran it the second way and it works unchanged.

## OTHER FINDINGS
**2. [decides] No wall log is usable.**
- The adapter refuses all 25 wall logs at 8071405. `laminar`, `mms` and `f5t` carry another `b1d.py` hash; `compare` and the 21 sweeps carry none.
- 39a2ce0 has no committed ruling (the last is e6c85f5). SPEC section 8 wants these checks passed and judged before a row is scored. A solver edit after launch would void the solved rows.

**3. [decides] The runner file is locked to the records.**
- After a one-line comment was added to the runner, the adapter refused every record.
- The branch is already at 92f88c7, which changes this file (free-shear functions only, by reading). Launching from 8071405 would stop these rows being combined later with SST or free shear.

**4. [limits] The running check misses two cases.**
- With the run directory moved, publish wrote k-omega's scores while a k-omega part was locked.
- A model that is unfinished but idle can be left out with `--model`. The file then says only "Reference columns absent".

**5. [minor]**
- The branch's `SPEC.md` lacks main's central-difference text.
- `adapter.md` is stale: "does not give `newton_correction` yet", "Not judged", checks quoted at `2064aae`.
- `notes.json` holds an absolute local path and would be committed publicly.
- Failed check solves print twice for rows not held (by reading).

## Q1. OPEN POINTS, WALL SCOPE
| Point | State |
|---|---|
| Fault outside `solve` | closed; log replayed |
| Records locked to adapter | closed for adapter and publish; the runner still locks (3) |
| Text in blind file | closed (by reading, adapter tests) |
| Empty ledger | closed; refused when run |
| Held row's partner visible | open; a limit, not a barrier |
| Running part shown as fault | closed, except (4) |
| Shift per solve; version 1 held | closed (by reading) |
| Item 6, logs read unedited | **open** (2) |
| Item 7, real commands to `scores.md` | shown by me for S-A and k-omega, except injection and `start` |

**My item 7 run:** 18 shifted off-row cases, perturbed coefficients, invented centres, log tags edited in a scratch clone. All 36 parts were written, adapted and published. The largest correction was 1.06e-6 (k-omega sink), so nothing was held. No check solve failed.

## Q2. PUBLISHING PER MODEL
A partial column cannot appear by accident: missing rows are refused. The **choice of moment** is open, because `--model sa` can be published at any time and nothing records it. Commit these before launch:
- S-A and k-omega are published once, together, when every wall row of both has a record or a named fault.
- SST follows with the same solver and runner files. If the solver changes, all three columns are solved again as declared repeats.
- Held rows are ruled from the blind file before `scores.md` is made.
- The two-column headline is provisional; its families may change when SST joins.

## Q3. THE FIVE LOGS
- They show items 1 to 5 as far as claimed. I replayed `fields`, `channel`, `ambient_one` and `domain_one`: all OK. `rough` was read only.
- **The two running sink cases are not needed before scoring.** I forced both failures on every grid with the ceiling at 1600. Both ended "unconverged" at the last grid, every failure listed, no value in the texts. The path to 25600 is the same loop. Commit those logs when they finish; a FAIL reopens this.

## Q4. TICK LIST AT LAUNCH
1. The judge has passed the final solver commit.
2. All 25 wall logs carry the hashes of the final `b1d.py` and `b1d_rows_map.py`, plus `b1d_second.py` for `compare`, `f5t` and the sweeps. If 39a2ce0 stands: 1c3d2128…, 12734493…, 3458d9c8…. `read_logs` accepts them unedited; the judge has read them.
3. Finding 1 is settled, and the runner file is final for free shear too. Any change from 8071405 is shown to the judge as a diff.
4. Main's SPEC is merged; scorer sha256 is 64b34a73….
5. The Q2 rules are committed.
6. `runs.jsonl` and `held_rulings.json` are empty (true now).
7. Clean checkout, pinned packages, one processor class, `OMP_NUM_THREADS=1`.
8. Exact commands are committed, with `--wall-only` and `--model sa kw` for the adapter.

**For the audit I need:** all records, both run lists, shard logs, `answers.json`, its notes and blind file, `scores.md`, rulings, the two commit hashes, and the run directory kept in place.

**MAY CLAIM:** the pipeline carries real S-A and k-omega wall solves to the published file.
**MAY NOT CLAIM:** a verified solver; readiness for SST or free shear; a three-model headline.

**NOT CHECKED:** injection; `start` with the real solver; central differences numerically; 92f88c7 beyond its `tools` diff; CI. Adapter tests: 114 passed, 2 skipped. No scored row was solved; my worktree and clone are removed.
