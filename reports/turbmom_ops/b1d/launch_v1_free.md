# Scored run: version 1 of our rule (principle-c1) on the free-shear rows

Written before version 1 was solved on any free-shear row for a score; not yet confirmed by the judge. [SPEC.md](SPEC.md) governs, section 9 first;
[launch3.md](launch3.md) and the rules and accepted limits of [launch1.md](launch1.md) hold unless changed here. It is run **after** S-A, k-ω 2006 and
SST are published on the five free-shear rows, never before.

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

`start` refuses unless the solver and runner files are those run 3's records name. SPEC has changed since run 3 by two entries (imported B_s from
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
quantity**. l is a formula that is not negative inside the edges and zero outside; nu_t = l² |dU/dy| is not negative.

The frozen records hold no residual, so `check` prints them beside the records, under the same permission. It solves each accepted state again (both
starts; both grids of the accepted pair and the tighter solve), requires the recorded number bit for bit, and evaluates, on the solver's own unknowns
and with no maximum, floor or cut at zero (written separately in the tool):

| | Jets and wakes (unknowns f^½ on the nodes, S, xi_e) | Mixing layer (stress^½, f, F, the edges, the span) | Pass |
|---|---|---|---|
| node equations | the Runge-Kutta relation of each step | the same | at most 1e-12 |
| conditions | f(1) = ½; xi_e = c xi01 | values at both ends, F(0) = 0; the edges | 1e-7; edges and xi_e within twice the tolerance |
| signs | f^½, nu_t, l, S w | stress^½ (nu_t), l | not negative; l > 0 where used |
| the equation again, from f alone | L² f'·\|f'\| + S w over S w, where f > 0.001 | L² f'² + ∫F f' = const over max L² f'² | at most 1e-3 and not growing with n |

**The one cut there is.** In a jet or wake the last step or two before the front can have an intermediate stage below zero; the frozen solver sets that
stage's slope to zero, so that node does not satisfy the unclipped step (off the rows: up to 2e-3 in f^½, at f below 2e-4). These steps are counted and
printed apart. They pass only if they start beyond f = 0.01: the point that fixes the edge and the point that fixes S both lie before them. Beyond the
front f = 0, which satisfies the equations exactly.

**Second code.** `check` also runs the frozen second code on all seven rows at 800 intervals (its functions `jet` and `mixing`; its `solve` wrapper
refuses the plain jets by design) and prints the relative difference. A difference above 0.1 %, on any row, makes that row "not run" (SPEC section 8);
for the mixing rows the statement also asks for agreement before they count, so a second code that gives no value leaves them "not run". **It has not
been run on any of these rows.** Off them it agrees with the first code within 1.9e-7 (jets and wakes with a source term) and 5e-5 (mixing at
r = 0.02, 0.3, 0.8). r = 0 is untried.

`check` prints residuals, signs and differences, never a value of S.

## 5. Publishing

`join` needs the run directory, its `free_check.json` and every published answers document of S-A, k-ω and SST (runs 1 and 2 for the wall rows, the
free-shear publication for the others). It writes a new directory, `run_v1_free/`: `answers.json` and `page.md`. **Run 3's files are only read.**
The 112 wall answers in the joined file are run 3's text byte for byte (checked; refused otherwise), with the seven free answers behind them.

- The total reads **"x of 115 rows, final check (2 injection/suction rows) not run"**: 110 wall rows and 5 free.
- Calibration split: its own **50** calibration rows and the **65** others, counted apart; wall and free counted apart too.
- The three standard models on the same 115 rows, and the passes on rows that one or all of them miss.
- The labels of point 3, SPEC section 13's fixed text, the count of logged screens, run 3's sentence on its two ruled rows, version 1's notes, the
  table of point 4, then the frozen scorer's tables unchanged (family table included) and the free rows' grid values.
- Published once. Nothing in version 1 is changed after it, whatever it shows.

## 6. If a part fails, stops or does not converge: as in launch 3

- One run, a fresh directory, one machine. A part's record is written whole or not at all and is not solved again.
- A part that fails leaves no record and its shard ends "exit 1", which is not retried. It is repeated only for a **named machine fault**, with the
  same files, logged (`runs.jsonl`); a whole repeat needs `--repeat-of` and `--reason`.
- A solve that does not converge is the row's status "unconverged" or "no solution" (SPEC section 4) and counts as not passed. It is not repeated.
- A fault of a tool or of the solver: stop, no value opened, to the judge.
- A state that fails point 4: `join` refuses the whole page, and the judge rules before anything is published.
- No value is displayed before `page.md` is written.

## Commands

```
python tools/b1d_launch_v1_free.py list
python tools/b1d_launch_v1_free.py start --out DIR --after PUBLISHED... --jobs 4 --run-rows   # about 5 minutes (estimate)
python tools/b1d_launch_v1_free.py check --out DIR --run-rows                                 # about 5 minutes (estimate)
python tools/b1d_launch_v1_free.py join DIR --others ANSWERS... -o reports/turbmom_ops/b1d/run_v1_free
```

`PUBLISHED` and `ANSWERS` are `answers.json` files; `start` reads only their row ids and column names, and refuses unless all three models have an
answer for all five rows. The permission file names `v1`, the launch commit and `DIR`; it is written last and removed after `check`.

## Tick list

- [ ] S-A, k-ω 2006 and SST published on the five free-shear rows.
- [ ] This page, the tool and its tests confirmed by the judge.
- [ ] Both version 1 logs replayed (`verify_logs.py`) at the launch commit.
- [ ] Clean launch checkout; `start`; permission file written last.
- [ ] All seven parts written; `check` passed; permission removed; `SHA256SUMS` of the run directory.
- [ ] `join` once.
