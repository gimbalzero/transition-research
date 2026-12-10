# Shared unified scorecard

One harness, `src/turbmom/scorecard.py`, scores every unification rule on the same rows, data and targets, with one call. Use it instead of writing a new scorecard into each result script.

## Usage

```python
import sys; sys.path.insert(0, "src")
from turbmom import scorecard as SC

r = SC.score("principle", mode="fast")                        # a named model: principle, r50, r52, r53, r54, r56, komega
r = SC.score(dict(closure="carried", C=0.1, alpha=0.3,       # a new rule written as sigma.py options
                  my_option=1), mode="fast")
res = SC.score_many({"principle": "principle", "mine": dict(closure="carried", C=0.1, alpha=0.3)}, mode="fast")
print(SC.markdown(res))                 # one line per row group; SC.markdown(res, detail=True): every row
```

- **Models.**
  - A name in `SC.MODELS`.
  - A dict of options. With the default `path="sigma"`, every key except `sim` goes unchanged to `sigma.parallel`, `sigma.march` and `sigma.similarity`, so a new rule added as a sigma.py option is scored with no change to the harness. `sim` holds extra keywords for `similarity` only; a value may be a dict keyed by flow, e.g. Result 56's domain `L`. `inflow` (on by default for closures `sigma` and `carried`) starts the boundary layers from the DNS/LES σ, and l, as well as u.
  - A callable `fn(kind, case, cfg)` for code outside sigma.py. It returns the job fields listed in `_job()`, or None to leave a job unscored.
- **Modes.**
  - `fast` is for screening: coarse grids and steps, plus a subset of cases (four parallel flows, KKH CP1, ZPG to Re_θ 2001, APG b1n at x 600 and 1500, the three similarity flows, the r = 0.6 mixing layer and the wall jet). Measured on 4 cores: principle 6 s, Result 56 8 s, Result 53 13 s, k–ω 27 s, Result 54 60 s, Result 52 about 2 min. Fast numbers are not the published ones.
  - `full` reproduces the published results: the same grids, steps, iterations and initial conditions as Results 50, 52, 53 and 54. All six models together take about 1 hour on 4 cores. `cfg={...}` overrides any entry of a mode.
- **Rows** (`SC.ROWS`, 74 in all). Each row has a flow, case, quantity, target and data source:
  - channel Re_τ 186–4179;
  - pipe 496–12055;
  - open channel 181–6010;
  - plane Couette 170–1975;
  - KKH Couette–Poiseuille (Re_τ of the fixed and moving walls);
  - ZPG boundary layer at Re_θ 1007–4061;
  - the five Bobke APG layers at x = 600, 1500, 1800, 2100 and 2300;
  - plane jet, round jet, plane wake (similarity form and marched; target 0.060–0.105, Result 55), mixing layer r = 0 / 0.6 / 0.9, wall jet S and y_m/y½;
  - the wake/jet ratio (0.55–1.05) and the round/plane ratio (0.82–1.0).
- **Pass criteria.**
  - Free-shear rows pass inside the measured range.
  - Error rows (drag, C_f, Re_τ) pass within ±3% of the DNS or ±5% of the LES. These two tolerances are the harness's own, not the declared criteria of any result.
  - `*` marks a value taken at an iteration cap, where a solver's stop test was not met.
- **Numerics shared by every model on a path.**
  - Marched free flows use Result 52's shelf-free inertia floor (u ≥ 10⁻² U_m).
  - Result 52 runs on its own code path: `bl.march` with `r52_beta`, `unify.symmetric`, `unify.mixing_layer` and `walljet.march`. It has no physical-coordinate wake march. Its KKH rows are the principle, by the identity stated in Results 52–54.
  - No solver default is changed.

## Known numerical limits of the current table (audit 2026-12-10)

- The adverse-gradient rows of every model on the `sigma` path (Principle, Results 50, 53, 54, 56, 59, k–ω) are NOT step-converged at `apg_dx = 0.02`. For the principle the error moves by 1 to 5 points when the step is refined to 0.0025 (converged: −7.5% to +1.1% at x 1500–2300, 8/20 within ±5%, not 2/20). Results 52, 60 and 61 use `bl.march`, which is step-converged at 0.02.
- The mixing-layer rows at n 801/1201 are not grid-converged (Result 60).
- The table below is kept as published; a re-scored table at converged settings is pending.

### Speed tools (infrastructure session 2026-12-10; report: `reports/turbmom_ops/infra_speed.md`)

```python
r = SC.score("r61", mode="full", row_cache=True)       # reuse unchanged rows (opt-in; or TURBMOM_ROW_CACHE=1)
SC.LAST_RUN                                            # jobs solved / reused, wall time, time the reused jobs took
r = SC.score("r61", mode="full_mlconv")                # mixing layers at n 2401/4801 + Richardson (order 1)
print("\n".join(SC.unconverged(r)))                    # every unconverged solve, with min/max of its last iterates

from turbmom import heldout                            # the standard held-out set (Result 61's definitions)
out = heldout.run("r61", row_cache=True); print("\n".join(out["lines"])); out["flags"]
```

- **Row cache** (`row_cache=True` → `validation/scorecard_rows.cache.json`, gitignored; or a path). A job is reused
  when its kind and case, the cfg entries it reads, the model options that act on it (`SC.relevant_options`) and
  the code it runs (`SC.code_fingerprint`: the solver modules it imports, followed transitively, the harness's job
  functions, the data files it reads, numpy/scipy/python versions) are all unchanged. On path `r52` the parallel
  rows see only `r60`, KKH rows no option, the `axis` option only the round jet, the mixing layer `r60` only
  without `geometric`. On path `sigma` every option acts on every row (the `sim` dict only on its own flow).
  Callable models are never cached; errors are never cached. `UNIFY_FRESH=1` bypasses it, and verify_logs sets that,
  so committed logs are always reproduced from scratch. Off by default: the published scripts are unchanged.
- **`mode="full_mlconv"`** (= `full` plus `cfg=SC.MIX_CONV`): each mixing-layer row is solved at n 2401 and 4801
  (`mixn` jobs, run in parallel) and extrapolated, S∞ = S₄₈₀₁ + (S₄₈₀₁ − S₂₄₀₁)/(2^p − 1), p = 1. Not the
  published table: `validation/turbmom_scorecard_mlconv.log` lists what the converged rows do to each model's count.
- **Unconverged solves.** Similarity and mixing-layer jobs that stop at their cap carry `S_min`/`S_max` of their
  last iterates (`unify.symmetric`: 10 Picard iterates; `sigma.similarity`: 10; `unify.mixing_layer`: 10 samples
  200 pseudo-time steps apart). `SC.unconverged(res)` prints them.
- **Held-out set** (`src/turbmom/heldout.py`): round wake S and round/plane wake ratio, HCG 1994 round-jet profiles,
  MRE 1998 wake stress shape, Rogers & Moser 1994 r_m, with Result 61's definitions, targets and grids, both
  similarity grids (g1, g2) and a 2% agreement line. `validation/turbmom_heldout_r61.py` checks it reproduces
  every Result 61 held-out number. Path `r52` models directly; other paths pass `solve_sym`/`solve_ml`.

## Current table (full mode)

From `validation/turbmom_scorecard_unified.py` (log and json alongside). Each cell gives the value, or min to max over the group's rows, then rows passed / rows scored.

| Row | Quantity | Target | Principle | Result 52 | Result 53 | Result 54 | Result 56 | k-w 2006 |
|---|---|---|---|---|---|---|---|---|
| channel | drag error % | DNS (±3%) | -1.7% to +1.7% (5/5) | -1.7% to +1.7% (5/5) | -1.2% to +2.1% (5/5) | -1.2% to +2.1% (5/5) | -1.7% to +1.7% (5/5) | -1.2% to +6.6% (4/5) |
| pipe | drag error % | DNS (±3%) | +0.1% to +1.9% (6/6) | +0.1% to +1.9% (6/6) | +0.7% to +2.4% (6/6) | +0.7% to +2.4% (6/6) | +0.1% to +1.9% (6/6) | +0.3% to +2.9% (6/6) |
| open channel | drag error % | DNS (±3%) | +0.4% to +3.5% (5/6) | +0.4% to +3.5% (5/6) | +0.8% to +3.9% (5/6) | +0.8% to +3.9% (5/6) | +0.4% to +3.5% (5/6) | -0.3% to +8.6% (5/6) |
| plane Couette | drag error % | DNS (±3%) | -7.0% to -2.7% (1/6) | -7.0% to -2.7% (1/6) | -6.2% to -2.0% (2/6) | -6.2% to -2.0% (2/6) | -12.3% to -7.6% (0/6) | -13.3% to -8.9% (0/6) |
| Couette-Poiseuille, fixed wall | Re_tau error % (fixed wall) | Re_tau 148 | -1.1% to -0.1% (3/3) | -1.1% to -0.1% (3/3) | -0.2% to +1.3% (3/3) | -0.2% to +1.3% (3/3) | -3.4% to -1.1% (2/3) | -1.5% to -0.1% (3/3) |
| Couette-Poiseuille, moving wall | Re_tau error % (moving wall) | Re_tau 79.0 | +0.1% to +55.3% (1/3) | +0.1% to +55.3% (1/3) | -0.4% to +10.6% (1/3) | -0.4% to +11.1% (1/3) | +3.6% to +140.3% (0/3) | +0.8% to +72.6% (1/3) |
| ZPG boundary layer | C_f error % | DNS (±3%) | -6.3% to -0.1% (6/9) | -5.6% to +1.1% (7/9) | -0.5% to +3.2% (7/9) | -0.6% to +2.9% (9/9) | -2.5% to +3.2% (7/9) | -2.8% to +4.6% (4/9) |
| APG boundary layers, x = 600 | C_f error % | LES (±5%) | -21.8% to -16.2% (0/5) | -13.1% to -11.8% (0/5) | +13.2% to +27.0% (0/5) | +12.7% to +26.2% (0/5) | +15.5% to +40.2% (0/5) | -11.7% to -9.5% (0/5) |
| APG boundary layers, x 1500-2300 | C_f error % | LES (±5%) | -8.8% to -2.9% (2/20) | -1.5% to +18.6% (9/20) | +15.2% to +66.8% (0/20) | +14.4% to +65.7% (0/20) | +29.7% to +123.6% (0/20) | -4.0% to +23.4% (5/20) |
| plane jet | spreading rate S | 0.100-0.110 | 0.1814 (0/1) | 0.1052 (1/1) | 0.1026 (1/1) | 3.7974* (0/1) | 0.2066 (0/1) | 0.1069* (1/1) |
| round jet | spreading rate S | 0.086-0.102 | 0.1239 (0/1) | 0.0533* (0/1) | 0.1136* (0/1) | 11.5251* (0/1) | 0.0911 (1/1) | 0.0913* (1/1) |
| plane wake | spreading rate S | 0.060-0.105 | 0.0695 (1/1) | 0.0663* (1/1) | 0.0483* (0/1) | 1.2063* (0/1) | 0.0876 (1/1) | 0.1103* (0/1) |
| plane wake, marched | spreading rate S | 0.060-0.105 | 0.0684 (1/1) | – | 0.0566 (0/1) | 0.1276 (0/1) | 0.1124 (0/1) | 0.0370 (0/1) |
| mixing layer r = 0 | spreading rate S | 0.06-0.11 | 0.0769 (1/1) | 0.0631 (1/1) | 0.0568 (0/1) | 0.1411 (0/1) | 1.6246 (0/1) | 0.1338 (0/1) |
| mixing layer r = 0.6 | spreading rate S | 0.06-0.11 | 0.0580 (0/1) | 0.0711 (1/1) | 0.0411 (0/1) | 0.1694 (0/1) | 0.0722 (1/1) | 0.0458 (0/1) |
| mixing layer r = 0.9 | spreading rate S | 0.06-0.11 | 0.0580 (0/1) | 0.0721 (1/1) | 0.0402 (0/1) | 0.1699 (0/1) | 0.0721 (1/1) | 0.0435 (0/1) |
| wall jet S | spreading rate S | 0.073-0.081 | 0.0694 (0/1) | 0.0651 (0/1) | 0.1354 (0/1) | 0.1275 (0/1) | 0.0618 (0/1) | 0.0991 (0/1) |
| wall jet y_m/y_1/2 | y_m/y_1/2 | 0.13-0.17 | 0.117 (0/1) | 0.127 (0/1) | 0.069 (0/1) | 0.071 (0/1) | 0.144 (1/1) | 0.103 (0/1) |
| wake / plane jet | S_wake / S_plane jet | 0.55-1.05 | 0.38 (0/1) | 0.63* (1/1) | 0.47* (0/1) | 0.32* (0/1) | 0.42 (0/1) | 1.03* (1/1) |
| round / plane jet | S_round / S_plane | 0.82-1.0 | 0.68 (0/1) | 0.51* (0/1) | 1.11* (0/1) | 3.03* (0/1) | 0.44 (0/1) | 0.85* (1/1) |
| | **rows passed** | | | **32/74** | **43/73** | **30/74** | **31/74** | **30/74** | **32/74** |

## Reproduction of the published results

Each model's full-mode numbers were checked against its result file, with verify_logs' tolerance: 0.1 point or 1% for errors in %, and 1% for S, y_m/y½ and the ratios.

- **Principle:** 74/74 rows agree.
- **Result 52:** 73/73 agree.
- **Result 54:** 74/74 agree.
- **Result 56** (`closure='region'`, Λ = 0.106186, its per-flow similarity domains and 400 iterations, no σ inflow in the boundary layers): 74/74 agree.
- **k–ω 2006:** 70/71 agree. The wall-jet y_m/y½ is 0.103 here against 0.101 published. The published k–ω wall jet ran with the old inertia floor (10⁻⁶), and the harness uses the shelf-free floor for every model. The k–ω wall-jet S agrees within 1% (0.0991 against 0.0982).
- **Result 53:** 72/74 agree. **The wall jet does not reproduce:** S = 0.1354 and y_m/y½ = 0.069 here, against the published 0.1050 and 0.085.
  - The cause is not the harness. Result 53's own `job_walljet`, and the `sigma.py` of Result 53's commit, give the same 0.1354 on this machine. The front at 1.75 y½ and the momentum drift of −4.08% are the "second machine" values already noted in R53's reproducibility note.
  - On this machine the march is not step-converged: S is 0.138 / 0.135 / 0.088 at dx = 0.01 / 0.005 / 0.0025, against the published 0.1050 / 0.1043.
  - Result 53's wall-jet row, and its "step-converged" claim, should therefore be read as machine-dependent. The published numbers are left unchanged.

## Result 61 (model `r61`, full mode)

From `validation/turbmom_unify_r61_scorecard.py` (log alongside): **51/73 rows passed**, the most of any model.

| Row group | Result 61 |
|---|---|
| channel / pipe / open channel / Couette | 5/5 / 6/6 / 5/6 / 1/6 (identical to the principle) |
| KKH fixed / moving | 3/3 / 1/3 |
| ZPG | −4.8% to +1.2% (7/9) |
| APG x = 600 / x 1500–2300 | 0/5 / −2.9% to +13.9% (16/20) |
| plane jet / round jet / plane wake | 0.1052 ✓ / 0.0855* ✗ / 0.0663* ✓ |
| mixing layer r = 0 / 0.6 / 0.9 (n 1201) | 0.0631 / 0.0711 / 0.0721 ✓ (grid limit ≈ 0.045 / 0.051 / 0.052, below range: R61.md) |
| wall jet S / y_m/y½ | 0.0671 ✗ / 0.132 ✓ |
| wake/jet / round/plane | 0.63* ✓ / 0.81* ✗ |
