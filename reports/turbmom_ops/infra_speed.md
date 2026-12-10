# Infrastructure session 2026-12-10: faster results, no published number changed

Branch `claude/turbmom-infra-speed`. Lessons 6-10 of `lessons.md` and the speed-ups of Result 61's run report.

## What changed

1. **`src/turbmom/heldout.py`.** The standard held-out set as importable functions, with the definitions, targets,
   grids and pass tests of `validation/turbmom_unify_r61.py`:
   - round wake S (`unify.symmetric(kind="round_wake")`) and the round/plane wake ratio (d1, d2);
   - HCG 1994 round-jet profiles (a1-a3);
   - MRE 1998 wake stress shape and Wygnanski S (b1, b2);
   - Rogers & Moser 1994 r_m (c1).

   `heldout.run(model)` returns `flags`, the numbers behind them and printable `lines`: the Result 61 held-out
   block, plus a convergence block (both similarity grids, a 2% agreement line, and the min/max of the last iterates
   of every unconverged solve), plus an informational Richardson r_m. Tests are pure functions (`test_a` ... `test_d`).
   **Reproduction:** `validation/turbmom_heldout_r61.py` reproduces **111/111** Result 61 held-out numbers and flags
   (log and json committed). `tests/test_heldout.py` checks the flags from Result 61's numbers, the model mapping,
   the n 1201 mixing layers (≈ 1 s) and the committed reproduction. A full re-run is behind `TURBMOM_SLOW=1`.
2. **Scorecard row cache** (`score(..., row_cache=True)`, or `TURBMOM_ROW_CACHE=1`; opt-in, for screening only).
   - **Key:** the job kind and case, the cfg entries the job reads, the model options acting on it
     (`relevant_options`), and `code_fingerprint`: the solver modules it imports (followed transitively by AST),
     the harness's job functions, the data files it reads, and the numpy/scipy/python versions.
   - **Never feeds a published number.** Off by default. `UNIFY_FRESH=1` (set by verify_logs) bypasses it. Callable
     models and errors are never cached. Reused rows carry `_cached: True`.
   - **Tests** (parent's accuracy guard): a cached row equals the fresh row bit for bit; editing any module the
     row's solver imports, or the harness's job code, re-solves it; an option acting on the row (`r60` on a
     parallel row) re-solves it, and options that do not act on it (`axis`, `beta` on a parallel row) do not.
   - `heldout.run(..., row_cache=True)` uses the same store and key.
3. **Mixing-layer convergence (new option, published table unchanged).** `mode="full_mlconv"` (= `full` plus
   `SC.MIX_CONV`): every mixing-layer row is solved at n 2401 and 4801, as parallel `mixn` jobs, and extrapolated
   with order 1 (S∞ = S₄₈₀₁ + (S₄₈₀₁ − S₂₄₀₁)/(h-ratio − 1); first-order upwind convection; Result 60/61's
   1201...19201 sequence halves its differences per doubling). `validation/turbmom_scorecard_mlconv.log` gives the
   old and new row for every model (table below).
4. **Unconverged solves log their last iterates.** `unify.symmetric`, `sigma.similarity` (new `S_last`) and
   `unify.mixing_layer` (new `S_last`: S every 200 pseudo-time steps) return their last iterates (new return
   fields only, no number changed). Scorecard jobs carry `S_min`/`S_max`; `SC.unconverged(res)` prints them.
5. **Docs.** `reports/turbmom_results/scorecard.md` (Speed tools), skills `turbmom-run-result` and
   `turbmom-quick-screen`.

## Time saved (measured, 4 processes; `reports/turbmom_ops/rowcache_demo.log`)

| Run (model r61, full mode) | Jobs solved / reused | Wall time |
|---|---|---|
| Cold, empty cache | 40 / 0 | 1504 s (25.1 min) |
| Same model again | 0 / 40 | 0.5 s |
| `axis="none"` (acts only on axisymmetric rows) | 1 / 39 | 571 s (9.5 min): −62% |
| `full_mlconv` (converged mixing layers) | 6 / 37 | 8.4 s |

- Cold run 1 reproduces `validation/turbmom_unify_r61_scorecard.log` (99/99 lines within verify_logs' tolerance).
- Run 3 changed only the round-jet rows (S 0.0855 → 0.1122, round/plane 0.81 → 1.07), as the key predicted.
- The axis-only rerun is still 9.5 min because the one row it re-solves, the round jet, is the scorecard's
  longest job (900 Picard iterations that cycle; the last 10 iterates span 0.08554-0.08664). A cache cannot shorten
  the critical path of a row that must be solved.
- Held-out set: 25.2 min cold, bound by the round-jet g2 solve (1436 s); the next longest solves are round jet g1
  771 s and plane wake g1 639 s. The mixing layers take 1-10 s each, plus 75 s at n 9601. Result 61's run report put
  the mixing layer as the main cost. That was wrong: the Picard solves of the round jet and the plane wake dominate.

## Converged mixing-layer rows (`validation/turbmom_scorecard_mlconv.log`)

Old row = the published table (mode `full`: n 1201 on path `r52`, marched n 801). New row = n 2401/4801 plus
Richardson. Target S 0.06-0.11. Measured in 726 s on 4 CPUs (12 min, all nine models).

| Model | r = 0 old → new | r = 0.6 old → new | r = 0.9 old → new | 4801/2401 − 1 (r = 0.6) | Rows passed (published → converged) |
|---|---|---|---|---|---|
| Principle | 0.0769 → 0.0681 ✓ | 0.0580 → 0.0580 ✗ | 0.0580 → 0.0580 ✗ | −1e-4 | 32/74 → 32/74 |
| Result 52 | 0.0631 → 0.0446 ✓→✗ | 0.0711 → 0.0511 ✓→✗ | 0.0721 → 0.0512 ✓→✗ | −8.3% | 43/73 → **40/73** |
| Result 53 | 0.0568 → 0.0442 ✗ | 0.0411 → 0.0226 ✗ | 0.0402 → 0.0293 ✗ | −17% | 30/74 → 30/74 |
| Result 54 | 0.1411 → 0.2169 ✗ | 0.1694 → 0.1713 ✗ | 0.1699 → 0.1716 ✗ | +0.2% | 31/74 → 31/74 |
| Result 56 | 1.6246 → 1.3688 ✗ | 0.0722 → 0.0722 ✓ | 0.0721 → 0.0720 ✓ | −2e-4 | 30/74 → 30/74 |
| k-ω 2006 | 0.1338 → 0.1292 ✗ | 0.0458 → 0.0459 ✗ | 0.0435 → 0.0438 ✗ | +3e-4 | 32/74 → 32/74 |
| Result 60 | 0.0729 → 0.0574 ✓→✗ | 0.0848 → 0.0684 ✓ | 0.0859 → 0.0695 ✓ | −5.5% | mixing rows −1 (no published total) |
| Result 61 | 0.0631 → 0.0446 ✓→✗ | 0.0711 → 0.0511 ✓→✗ | 0.0721 → 0.0512 ✓→✗ | −8.3% | 51/73 → **48/73** |
| Result 63 | 0.2613 → 0.2528* ✗ | 0.2868 → 0.2755* ✗ | 0.2892 → 0.2774* ✗ | −1.0% | mixing rows 0 (no published total) |

- Only the `r52`-path layers with the local length (Results 52, 60, 61) are far from converged at n 1201: 8-9% per
  doubling. Their published passes at r = 0, 0.6 and 0.9 are grid artefacts. Result 61's best score drops from
  51/73 to 48/73, and Result 52's from 43/73 to 40/73. Result 60 keeps r = 0.6 and 0.9 (0.068, 0.070) and
  loses r = 0.
- The marched layers (principle, Results 53, 54, 56, k-ω) change by less than 0.2% per doubling, except Result 53
  (4-17%) and the r = 0 cases of the principle and Result 54. No pass/fail changes.
- `*` Result 63's n 4801 solves stopped at the pseudo-time cap with no change in S over their last 10 samples
  (spread 0.00%): capped but stationary.
- The published table and its logs are unchanged. Adopting `full_mlconv` as the published mode is the parent's
  decision.

## Verification

`tools/verify_logs.py`, run in sequence (fresh: `UNIFY_FRESH=1`, so the row cache is bypassed), at commit d09ede3:

    ENV  python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0, commit d09ede3   (requirements-turbmom.txt pins)
    OK   validation/turbmom_scorecard_mlconv.py      12:57-13:10  (12.4 min)
    OK   validation/turbmom_unify_r61.py             13:10-13:35  (24.9 min)
    OK   validation/turbmom_heldout_r61.py           13:35-14:01  (25.8 min)
    OK   validation/turbmom_scorecard_unified.py     14:01-14:45  (43.7 min)

`python3 -m pytest -q`: 88 passed, 1 skipped (the opt-in full held-out run), 146 s.

Note: `turbmom_heldout_r61.log` was written before the Richardson helper switched to the grid-spacing ratio; its
informational Richardson line differs from the new code by about 1e-4 relative, within verify_logs' tolerance
(verified OK above with the new code).

## Run report

Times are wall-clock UTC, from `date -u` at phase boundaries and the scripts' own timings.

| Phase | Minutes | Notes |
|---|---|---|
| Orientation (CLAUDE.md, lessons, R61 run report, env-setup skill, scorecard/unify/R61 script) | 4 | 06:32-06:36; scipy missing, installed |
| Timing probe of the solves (unify.symmetric g1 ×4, mixing layer ×4) | 11 | 06:36-06:47, 4 CPUs; code written meanwhile |
| Code: heldout.py, row cache, mix_conv, last-iterate bounds, tests | 13 | 06:36-06:49, overlapping the probe; phase commit cc60f3a |
| Compute: `turbmom_heldout_r61.py` (111/111 reproduced) | 25 | 06:48-07:13, 4 CPUs; docs and skills written meanwhile |
| Compute: row-cache demo (4 runs of r61 full) | 35 | 07:13-07:48, 4 CPUs |
| Waiting: worker restart | ≈ 295 | about 07:48-12:42; the session's worker was restarted and the turn resumed only at 12:42 |
| Merge origin/main (Result 63's `nut` option, pins, verify_logs ENV), parent's accuracy guard (tests) | 3 | 12:42-12:45; 4 conflicts resolved by hand |
| Compute: `turbmom_scorecard_mlconv.py` | 12 | 12:45-12:57, 4 CPUs (726 s) |
| verify_logs (r61, scorecard_unified, heldout_r61, mlconv) | 108 | 12:57-14:45, run in sequence, 4 CPUs each; all OK |
| pytest | 2.5 | 14:45-14:47; 88 passed, 1 skipped |
| Write-up | 10 | overlapping compute |
| Rework | 1 | Richardson used n instead of the grid-spacing ratio (n − 1): caught by a unit test, fixed |
| **Total** | ≈ 500 wall (≈ 205 working) | 06:32 → 14:50, of which ≈ 295 min was the worker restart; ≈ 108 min verification |

Hiccups:
- **Worker restart (≈ 5 h lost).** The demo finished at about 07:48; the session resumed at 12:42. Nothing was
  lost, because each phase was committed and the demo wrote its log. *Prevent:* phase commits, as done; the
  parent re-pings a child whose last event is old.
- **pytest started while 4 workers ran** (5 processes for about 1 s). *Prevent:* run unit tests only between pools.
- **Merge conflicts with Result 63's `nut` option** in `scorecard._job` and `unify.mixing_layer`. Resolved
  in 3 min; `nut` is now part of the row key for the similarity, mixing-layer and wall-jet rows. *Prevent:* a new
  `r52`-path option must also be added to `relevant_options` (stated in its docstring); unknown options on that
  path do not enter the key.

Speed-ups for the next session:
- Use `row_cache=True` for every screening run (fast or full). A rule that touches only free-shear rows re-solves
  only those, and the wall flows (23 parallel + KKH + ZPG + 5 APG) are reused.
- `heldout.run(model, row_cache=True)`: a second call with unchanged options takes seconds.
- The round jet's Picard cycle (900 iterations, 12-24 min) is now the critical path of both the scorecard and the
  held-out set. A warm-started or damped iteration in `unify.symmetric`, behind an option and verified bit for bit
  off, is the next big saving.
