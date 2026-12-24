# Scored run: version 1 of our rule (principle-c1) on the free-shear rows

Written before version 1 was solved on any free-shear row for a score. The judge's [gate](../judge/b1d_v1_free_gate.md) on 9e282d98 was "not testable as
written"; this is the repaired page. Its [difference check](../judge/b1d_v1_free_gate_diffcheck.md) on aa127792: frozen with limits; the
repairs it asks for are in. [SPEC.md](SPEC.md) governs, section 9 first;
[launch3.md](launch3.md) and the rules and accepted limits of [launch1.md](launch1.md) hold unless changed here. It is run **after** S-A, k-ω 2006 and
SST are published **and judged** on the five free-shear rows (SPEC section 9), never before.

## 1. Rule and code: those of run 3, unchanged

Version 1 is `principle-c1` as frozen in its [statement](version1_statement.md), section 2.3 for free shear. No constant, solver file or tool of run 3
(commit 19a3702) is touched. sha256, first 12 characters, the same at 19a3702 and at this page's commit:

| File | sha256 | What |
|---|---|---|
| `src/turbmom/b1d_v1.py` | 743708f953fc | solver |
| `src/turbmom/sigma.py` | a71047f9ad9d | the constants |
| `constants/calibration/principle-c1.json` | cf426537e7c7 | their registry |
| `version1_statement.md` | feb6508fafc0 | the frozen rule |
| `tools/b1d_run_rows.py` | 41da4eef50a9 | runner |
| `tools/b1d_v1_rows.py` | 399812ba2417 | rows as cases |
| `tools/b1d_adapter.py`, `b1d_publish.py`, `b1d_score.py` | 47d185ed1f43, 90592110cda1, 64b34a733c87 | adapter, publisher, scorer |
| `rows_f7_f5t.json`, `bands.json` | 4277906810c8, 67ac7bf0e3a8 | rows and limits |
| `validation/turbmom_b1d_v1_check.log` | 1738a0f138a4 | first code's checks |
| `validation/turbmom_b1d_v1_second.py`, `.log` | e94506cd7a08, de500cc328d8 | second code |

`start` and `shard` refuse unless the solver and runner files are those run 3's records name. One file of version 1 changed since run 3:
`validation/turbmom_b1d_v1_check.py` (bfe35f6d), in how it compares records made on another machine class; its log is unchanged. SPEC has changed since run 3 by two entries (imported B_s from
version 2 on; valid states only), neither of which changes a row, limit or the rule.

**Grids and tolerances** (in the solver): both starts; n from 200, doubled to at most 25600; a pair is accepted within min(0.1 %, w/5); iteration
tolerance 1e-8, tighter solve 1e-9; on to at least 3200 intervals with labels. Jets and wakes: xi from 0 to 9, edge iteration from xi_e = 3. Mixing
layer: edges from the solution.

## 2. The run list: free shear only

`tools/b1d_launch_v1_free.py` filters the runner's version 1 list to its free parts; nothing else of the runner changes. `list` solves nothing:

```
free 083: free_shear.S.plane_jet      free 086: free_shear.S.round_wake   (reported only)
free 084: free_shear.S.round_jet      free 087: free_shear.S.mixing_r0
free 085: free_shear.S.plane_wake     free 088: free_shear.S.mixing_r06
                                      free 089: free_shear.S.mixing_r09   (reported only)
7 parts, 7 rows, 5 scored
```

The other 83 parts of the runner's list are wall parts and are not in it; injection/suction has no part at all. The runner itself looks a part up by
solver and index, so `--solver free` cannot reach a wall part. Tests: the list, the four shards, and that `start` launches only this tool.

## 3. What these scores are

- All five scored rows are **calibration rows of version 1**, solved before with outcomes in view (SPEC section 9 prints what earlier in-house
  solvers gave on them). The score says whether the frozen code gives what the rule was fitted and chosen to give: **a consistency score, no evidence
  for the rule.**
- The solution is the upper branch, set by the start. Others are on record (Result 50 amendment 3): plane jet 0.181 or 0.111, round jet 0.124, 0.105
  or 0.072, plane wake 0.069 or 0.049 (that code, its grids).
- The two starts are the same iteration. Their agreement says **nothing about uniqueness**.
- The doubled domain is equal by construction (l = 0 beyond the edges). It is **no test**.

## 4. Valid states (SPEC section 12, 2026-12-23)

Version 1 is older than that entry, which binds later versions; it is checked in the same spirit. The rule carries **no k, no omega and no transported
quantity**. l is a formula that is not negative inside the edges and zero outside; nu_t = l² |dU/dy|.

The frozen records hold no residual, so `check` prints them beside the records, under the same permission. It solves each accepted state again (both
starts; **both grids of the accepted pair and the tighter solve only, not the finer grids up to 3200**), requires the recorded number bit for bit, and
evaluates, on the solver's own unknowns and with no maximum, floor or cut at zero (written separately in the tool):

| | Jets and wakes (unknowns f^½ on the nodes, S, xi_e) | Mixing layer (stress^½, f, F, the edges, the span) | Pass |
|---|---|---|---|
| node equations | the Runge-Kutta relation of each step | the same | at most 1e-12 |
| conditions | f(1) = ½; xi_e = c xi01 | values at both ends, F(0) = 0; the edges | 1e-7; edges and xi_e within twice the tolerance |
| signs | l > 0 where used, S w ≥ 0. There is **no sign test on f^½ or nu_t**: both are not negative by construction, the test would be empty | stress^½ ≥ 0 (computed without a cut: a real test), l > 0 | |
| the equation again, from f alone | L² f'·\|f'\| + S w over S w, where f > 0.001 | L² f'² + ∫F f' = const over max L² f'² | at most 1e-3 and not growing with n |

**Two cuts at the front of a jet or wake.** (1) In the last step or two an intermediate Runge-Kutta stage can fall below zero; the frozen solver sets
that stage's slope to zero, so the node does not satisfy the unclipped step (off the rows: up to 2e-3 in f^½). (2) The first value that is not
positive is **set to zero**, and everything beyond stays zero, which satisfies the equations exactly; the step that is cut off there does not (off the
rows it removes up to 2.3e-2 in f^½ at 200 intervals, 1.1e-2 at 400). Both are counted and printed apart, and each passes only if its step starts at
f < 0.01: the march runs outward, so the point that fixes the edge and the point that fixes S are computed before it.

**Second code.** `check` also runs the frozen second code at 800 intervals on all seven rows (its functions `jet` and `mixing`; its `solve` wrapper
refuses the plain jets by design). **It has not been run on any of these rows.** Off them it agrees with the first code (400 intervals) within 1.9e-7
for jets and wakes with a source term, and within 2.5e-4 for the mixing layer at r = 0.01 to 0.75. r = 0 is untried. It takes its equations and first
edge from the same page: it confirms numerics and formulas, not the equations or the branch.

**One rule for every flow** (SPEC sections 5 and 8, `scoring.md` item 14):

- A row the first code gives **no value** for (unconverged, cannot run, not unique, laminar) has nothing to verify. It **keeps its status and counts
  as not passed** (SPEC section 4: a failure of the rule is not "not run"), and by itself stops nothing. Fixed before any solve.
- A row with a value **agrees** only if there is a finite relative difference of at most 0.1 %. NaN, no entry and a failure of the second code are
  all not agreement.
- If any row with a value of a flow, scored or reported, does not agree, **every row of that flow** in this column is "not run: not verified", with the reason
  printed. The mixing layer is one flow (r = 0, 0.6, 0.9); each jet and wake is its own.

`check` prints residuals, signs and differences, never a value of S.

## 5. Publishing

`join` needs the run directory, its `free_check.json` and every published answers document of S-A, k-ω and SST (runs 1 and 2 for the wall rows, the
free-shear publication for the others). It refuses unless all three have a verdict on every row compared. It writes a new directory,
`run_v1_free/` (`answers.json`, `page.md`), and refuses one that already holds an output. **Run 3's files are only read.** The 112 wall answers in
the joined file are run 3's text byte for byte (checked; refused otherwise), with the free answers behind them.

- **All five scored rows run:** the total reads "x of 115 rows, final check (2 injection/suction rows) not run": 110 wall rows and 5 free. Split:
  its own **50** calibration rows and the **65** others; wall and free apart. A reported row that is not run is listed.
- **A scored row "not run":** the page says **"incomplete: F7 not fully run"**, gives **no family score for F7 and no total of 115**, and the wall
  total stays as published. It is not a miss. The splits and the comparisons are then over the wall rows. **No value of any row of a flow not verified
  is shown**: not in the page's tables or grid values, not in `answers.json` (`join` writes no other file). Its records stay sealed, not committed,
  until it is verified. A row of such a flow that the first code gave no value is listed with that status, "not scored".
- The three standard models on the same rows, the passes on rows that one or all of them miss, and the first-edition count (SPEC section 13).
- The labels of point 3, SPEC section 13's fixed text, the count of logged screens, run 3's sentence on its two ruled rows, version 1's notes, the
  table of point 4, then the frozen scorer's tables unchanged (family table included) and the free rows' grid values.
- The completed score is published once. An incomplete page is kept. Nothing in version 1 is changed after it, whatever it shows.

## 6. If a part fails, stops or does not converge: as in launch 3

- One run, a fresh directory, one machine. A part's record is written whole or not at all and is not solved again.
- A part that fails leaves no record and its shard ends "exit 1", which is not retried. It is repeated only for a **named machine fault**, with the
  same files, logged (`runs.jsonl`); a whole repeat needs `--repeat-of` and `--reason`.
- A solve that does not converge gives the row its status (SPEC section 4): **a miss**, counted in the totals (point 4). It is not repeated.
- A state that fails point 4's checks: `join` refuses the whole page, and the judge rules before anything is published.
- A fault of a tool or of the solver: stop, no value opened, to the judge.
- **A flow "not run: not verified": the cause is found.** If the fault is the **second code's**, it is corrected, shown off the rows and against the
  source-term cases, judged, and compared again with **the same sealed record** (`compare`: the second code alone); the first code is not run again.
  Then `join` into a new directory, and "published once" refers to that completed score. If the fault is the **first code's**, the run is void and
  the judge rules. **The cause is shown off the rows, never inferred from the size of the difference.** If none is found, or both codes are right on
  different branches, the flow stays "not run" and goes to the judge.
- **Record of the comparisons:** `compare` keeps the first `free_check.json` as `free_check.first.json` and appends one line per comparison to
  `compare.jsonl` (time, commit, the second code's hash, the judge's report, the first file's hash). One comparison per judged correction. The
  0.1 % limit and the 800 intervals are not changed.
- No value is displayed before `page.md` is written.

## Commands

`compare` is for point 6 only: `python tools/b1d_launch_v1_free.py compare --out DIR --audit REPORT --run-rows`.

```
python tools/b1d_launch_v1_free.py list
python tools/b1d_launch_v1_free.py start --out DIR --after PUBLISHED... --audit REPORT --jobs 4 --run-rows   # about 5 minutes (estimate)
python tools/b1d_launch_v1_free.py check --out DIR --run-rows                                 # about 5 minutes (estimate)
python tools/b1d_launch_v1_free.py join DIR --others ANSWERS... -o reports/turbmom_ops/b1d/run_v1_free
```

`PUBLISHED` are committed `answers.json` files with a verdict (not "not run") of all three models on all five rows; `REPORT` is the committed
report of the judge's audit of that run, under `reports/turbmom_ops/judge/`. `start` and `shard` refuse without them; `shard` is not called by hand. The permission file names `v1`, the launch commit and `DIR`; it is written last and removed after `check`.

## Tick list

- [x] Audit file: `reports/turbmom_ops/judge/b1d_run4_audit.md` (free-shear rows of S-A, k-ω 2006, SST; answers `b1d/run4/answers.json`)
- [x] Its verdict: **upheld with limits; all 15 values, statuses and verdicts stand; for this run "no number needs repair"** (read by the coordinator, 2026-12-23)
- [x] S-A, k-ω 2006 and SST published **and judged** on the five free-shear rows; answers and audit committed.
- [x] This page, the tool and its tests confirmed by the judge (difference check against 9e282d98); after it only the repairs the judge listed (aa127792 to a262cb5c), then this list.
- [x] Both version 1 logs replayed (`verify_logs.py`) at the launch commit: OK, OK.
- [x] Clean launch checkout at 02e32b43; `start`, 05:07 to 05:11 UTC, 2026-12-23, run 57c28baa94fa; permission file written last.
- [x] All seven parts written, attempt 1 each, none failed; `check` passed on all seven (second code within 2.6e-4 everywhere); permission removed; `SHA256SUMS` of the run
  directory has the sha256 639c3625…f822. Not asked for by this page: `tools/b1d_free_holes.py`, value-free, all seven stand.
- [x] `join` once, 2026-12-23, after e5bffe3: [page](run_v1_free/page.md). [Audit](../judge/b1d_v1_free_audit.md): upheld with limits; read the page with its [README](run_v1_free/README.md).
