# Numerics inventory of the scored benchmark rows (2026-12-12)

Diagnosis only, not a result. A read-only code audit by a subagent at main 888db96, stored verbatim below. Every
number in it comes from scratch runs (monkeypatched iteration counters, not committed) and is a **scratch
diagnostic**: none is a scored value, and none is evidence for or against a rule. It is the input to the numerics
audit of every scored row recommended by the third strategy review (`strategy_review.md`, 2026-12-12 00:50 UTC);
that audit runs as a claim-lane result with its plan judged first. The wall-jet rows are handled by R105.

---

## Numerical audit of the scored benchmark rows (read-only; nothing edited)

**Main finding:** the `*` flag only reaches the similarity and mixing-layer rows. Wall rows, boundary layers, the marched wake and the wall jet can never carry `*`, whatever their solvers do. Other findings:
- The K-series wall solvers compute a `converged` flag, but the scorer throws it away.
- The `†` check never changes any iteration cap or tolerance.
- For Result 61, `†` is a no-op on 22 of its 33 run benchmark rows (wall, self-similar and mixing-layer rows).
- In my scratch runs, the only cap hit that moved a value by more than about 1% is the one you already found: Result 61's wall jet.

Scratch scripts are in `/tmp/claude-0/s/755704392552/scratchpad/numaudit/`. They monkeypatch the solvers to count iterations; all runs used the full-mode settings unless marked coarse, and all numbers from them are **scratch diagnostics**.

### How the scorer sets `*` and `†`
- **`*`:** set from `note` in `values()` (`src/turbmom/scorecard.py:899-947`). Only `kind == "sim"` (line 927) and `kind == "mix"` (lines 931-933) turn `conv` into "stop test not met". The ratio rows inherit both notes (line 946). An exception becomes an ERROR note and a NaN value (lines 647-655, 910-914), which fails the row.
- **Flag computed but discarded:** for `parallel` (line 916) and `kkh` (line 919), `conv` is ignored even though `_job_ext` computes it on path `kl` (lines 593, 599, 607).
- **Never flagged:** `zpg`, `apg`, `wakemarch` and `walljet` (lines 920-929, 937). Their marchers return no convergence information to the scorer.
- **`†`:** `COARSE` (`validation/turbmom_scorecard_k.py:34`) sets `par_n, kkh_n, zpg_dx, apg_dx, sim_n, mix_n, mix_dx, wj_dx, wm_dx, kl_n, kl_sim_n, kl_mix, zhi_*`. It contains no picard, ptol, iters or tol keys, so every inner cap and tolerance stays the same on both grids.

### Table (row family × model group)
Caps are written cap/tolerance. "silent" means hitting the cap is not raised, not flagged and not printed.

| Row family | Model | Solver (file:line) | Loops and caps | Cap handling | What `†` changes | Node-read risk | Rating |
|---|---|---|---|---|---|---|---|
| channel / pipe / open channel / Couette | Principle | `sigma.parallel` closure principle, `sigma.py:453`, loop 549-554 | Picard 200000 / 1e-11 relative | silent | `par_n` 600→200 | none | SILENT-CAP risk only on paper: scratch shows 32 iterations (channel550, pipe12055, couette1975, open_channel181) |
| same | Result 61 | `rans1d.solve(closure_parallel_r60)`, `rans1d.py:32`, loop 38-45 | Picard **200** / 1e-10 absolute | silent | **nothing**: `par_n` is not passed on path r52 (`scorecard.py:330-332`), so primary and coarse are identical | none | SILENT-CAP (low): 30 iterations; same value with iters=20000 |
| same | k-ω 2006 | `komega.solve`, `komega.py:29`, loop 46-74 | 40000 / 1e-10 | silent (`iters` returned, unused) | `par_n` (default 400→200) | none | SILENT-CAP (low): 428-466 iterations |
| same | S-A | `sa.solve`, `sa.py:31`, loop 45-75 | 400000 / 1e-12 | silent | `par_n` 400→200 | none | SILENT-CAP (low): 225-266 iterations |
| channel / pipe / open channel | K1, K2, K2B | `klwidth.solve` d7, `klwidth.py:71`, loop 226-253 | 3000 / 1e-10 | `converged` returned, then **dropped** by `values()` line 916 | `kl_n` 1600→800 | none | SILENT-CAP (flag discarded): 55 iterations, converged |
| plane Couette | K1 (K2/K2B –) | `cpflow.solve` cap W, `cpflow.py:92`, loop 179-205 | 6000 / 1e-10; ownership mask frozen at iteration 300 (180-181) | `converged` and `mask_off` dropped (line 916) | `kl_n` | region split by node ownership (frozen after 300) | SILENT-CAP (flag discarded): 55 iterations, mask_off 0 |
| Couette-Poiseuille fixed wall | Principle, Result 61 (identical), k-ω | `brentq` (`scorecard.py:349`) over `sigma.parallel` / `parallel_komega` (`sigma.py:618`, loop 634-644) | brentq raises if it fails; inner 200000/1e-11 or 40000/1e-9 | brentq raises; inner caps silent | `kkh_n` 1201→601 | none | SILENT-CAP (low): principle 32, k-ω ≤531 iterations; 0 capped (CP1, CP3) |
| same | K1 | `cpflow.solve` mode G | 6000 / 1e-10 | dropped (line 919) | `kl_n` | node ownership (frozen) | SILENT-CAP (flag discarded): 64-68 iterations |
| ZPG BL, 9 rows | Principle, k-ω | `sigma.march`, `sigma.py:671`, per-step Picard 867-935 | **50** / 1e-8 relative | silent (`it` stored in the history, unused) | `zpg_dx` 0.02→0.04 only; y grid fixed (`bl.make_grid()`, 320 points) | edges interpolated; C_f interpolated in Re_θ | SILENT-CAP: principle 80/3529 steps capped, k-ω 3/3397; cap 400 changes errors ≤0.01 point |
| same | Result 61 | `bl.march` stress_length + r60, `bl.py:126`, Picard 202-258 | **40** / 1e-9 absolute | silent; iteration count not even recorded | `zpg_dx` only | **`bl.delta99` reads a node** (`bl.py:60-63`); it sets the edge cap (`bl.py:94`); about 4% jump per node | SILENT-CAP: 0/4939 capped (max 20) |
| same | S-A | `bl.march` closure sa | **40** / 1e-9 absolute | silent | `zpg_dx` only | none | SILENT-CAP: **4923/4930 steps capped**. Coarse, cap 40 vs 120: errors identical to 5 digits (stall below ptol, value not affected) |
| same | K1, K2, K2B | `klbl.march`, `klbl.py:142`, Picard 178-193; start-up W fixed point 156-165 (50 × 30) | 80 / 1e-9 absolute | silent; `out["it"]` recorded but dropped by `_kl_bl` (`scorecard.py:513-516`) | `zpg_dx` only (n=320 fixed, line 611) | none | SILENT-CAP: K2 0/5079 capped |
| APG BL, 25 rows | Principle, k-ω | `sigma.march` | 50 / 1e-8 | silent | `apg_dx` only; y grid fixed (320 points) | none | SILENT-CAP: principle m16n 0/90 capped; **k-ω m18n 69/88 capped**, cap 400 moves x=600 from −10.04% to −11.02% (others ≤0.4 point; all still fail) |
| same | Result 61, S-A | `bl.march` | 40 / 1e-9 absolute | silent | `apg_dx` only | Result 61: `bl.delta99` node read | SILENT-CAP: Result 61 m16n 0/87878 capped (max 19); S-A APG not run (likely capped as in ZPG) |
| plane jet, round jet, plane wake (self-similar) | Principle, k-ω, S-A | `sigma.similarity`, `sigma.py:1102`; outer loop 1119-1297; bisection 1130-1138 (80, ratio 1+1e-10); fixed inner sub-steps (20 or `inner`) | outer `iters` 1500 / 3000 / 4000; tol 1e-7 on S, 1e-6 on xe, 1e-5 on dN | **outer feeds `*`** (`converged` at 1294 → `_sim_out` → line 927) | `sim_n` 1001→501 | x01 interpolated; f(1)=½ at an exact node | FLAGGED |
| same | Result 61 | `unify.symmetric`, `unify.py:121`, loop 151-210; `brentq` 157 | 900 (`r52_sim_iters` default) / 1e-6 | outer feeds `*`; brentq raises | **nothing** (no cfg key reaches nxi or max_step) | **x01 = `xi[argmax(f<0.01)]` at a node (161); `k_star` argmax gives w_o (172) and r_o (188, round jet axis 'production')** | FLAGGED (Result 61 round jet and wake carry `*`); the node reads may explain why they do not converge |
| same | K-series | `sigma.similarity` 'kl', `KL_SIM` iters 3000, inner 100 | 3000 / 1e-10 | feeds `*` | `kl_sim_n` 2001→1001 | none | FLAGGED |
| plane wake, marched | Principle, k-ω, S-A | `sigma.march` | 50 / 1e-8 | silent | `wm_dx` 0.01→0.02 only; y grid fixed (600 points) | yh interpolated | SILENT-CAP: principle 0/46386 capped, S-A 0/25188 |
| same | Result 61, K-series | none (–, `scorecard.py:401-402`, 628) | — | — | — | — | not run |
| mixing layers r = 0, 0.6, 0.9 | Principle, k-ω, S-A | `sigma.march` remesh | 50 / 1e-8 | **silent** (the mix path returns no `conv`, so the default True is used) | `mix_n` 801→401 and `mix_dx` | y01/y09 interpolated; remesh is a discrete ×1.5 stretch | SILENT-CAP: principle r=0 0/297; S-A r=0 0/87; **k-ω r=0 107/149 capped**, cap 400 gives the same S |
| same | Result 61 | `unify.mixing_layer`, `unify.py:223`, loop 239-290 | 400000 / 1e-9, plus λ and dnu tests for the break | `converged` = (ch<tol) only (296), feeds `*` | **nothing** (`r52_ml_n` is not in COARSE) | `tau_o = tau[argmax(wk)]` node read (249) | FLAGGED: 4394-4727 iterations, converged |
| same | K-series | `sigma.mixing_layer_kl` × 2 grids, Richardson (lines 622-627) | 200000 / 1e-9 | feeds `*` | `kl_mix` (2401, 4801)→(1201, 2401) | none | FLAGGED |
| wall jet (S and y_m/y_1/2) | Principle, k-ω | `sigma.march` lower wall, U_hi 0 (`scorecard.py:441-447`) | 50 / 1e-8 | silent | `wj_dx` 0.005→0.01 only; y grid fixed (500 geometric points) | **`_scales`: ym = `y[im]` and um = `u[im]` at a node (`sigma.py:661-668`); about 3.4% per node at this grid; the fixed grid means `†` cannot see this** | SILENT-CAP: **principle 598/598 steps capped** (cap 200: 569, cap 400: 344 still capped); S 0.06945 / 0.06913 / 0.06941, ym 0.11744 / 0.11789 / 0.11766 (≈0.5%); k-ω 6/461 capped, unchanged at cap 400 |
| same | Result 61 | `walljet.march`, `walljet.py:158`, Picard 181-201 | 40 / 1e-8 relative | silent; extra NaN return if M is not monotone (`scorecard.py:437-439`); λ_E silently clipped at W/2 (`walljet.py:216-217`; `guard` recorded, unused) | `wj_dx` only | `walljet.edge`: ym = `y[im]`, um node value (19-23); y0 falls back to `y[argmax u]` (46) | SILENT-CAP (known: 5546/6222 steps capped, about 13%); reproduced S 0.0671, ym 0.132 |
| ratio rows | all | combine the S rows (`scorecard.py:944-946`) | inherit | inherit `*` from either S row | via the S rows (Result 61: none) | via the S rows | FLAGGED, as the S rows are |

Outside the bar (high-Re ZPG and r_m rows do not match `row_prefixes`): principle zpghi 188/23539 steps capped, k-ω 3/23000; S-A zpghi H is read at the first recorded step past each Re_θ (`scorecard.py:548-550`).

### Rows ranked by risk
1. **Wall jet, Result 61** (`walljet.py:181-201` cap 40; `walljet.py:21` node ym; `scorecard.py:937` no flag; `†` changes `wj_dx` only). Confirmed about 13% sensitivity; it passes ym (0.132) only marginally.
2. **Wall jet, principle and k-ω** (`sigma.py:867-935` cap 50, silent; node ym at `sigma.py:661,668`; fixed 500-point y grid, so neither `†` nor `*` can catch a node jump). Principle hits the cap at 598/598 steps, but values move only about 0.5% at caps 200 and 400. The ym/y_1/2 row is the most exposed to node quantisation (about 3.4% per node against a ±13% band). Both rows currently fail.
3. **ZPG and APG BL, S-A** (`bl.py:202-258` cap 40, absolute ptol 1e-9, no iteration record). Cap hit on 99.9% of ZPG steps, silently. Scratch shows no effect on values at cap 120. It is still unflagged, and S-A ZPG already has `†` failures.
4. **APG BL, k-ω**: 69/88 steps capped on m18n; moving the cap shifts x=600 by 1 point. All affected rows fail anyway.
5. **ZPG and APG BL, Result 61**: no cap hits measured (max 20/40 and 19/40). Risk is structural: the edge-cap `bl.delta99` is a node read (`bl.py:60-63, 94`), the march is silent, and `†` changes only dx (y grid fixed at 320 points).
6. **Mixing layers, principle / k-ω / S-A** (sigma.march): silent; k-ω r=0 107/149 steps capped with no value change; principle and S-A 0 capped.
7. **Wall rows, K-series** (`scorecard.py:916, 919` drop `conv`): converged in 55-68 iterations; this is a scorer gap, not a measured problem.
8. **Wall rows, Result 61** (`rans1d.py:32` cap 200, silent; `†` a no-op because `par_n` is ignored on path r52): 30 iterations, so the value is safe. The grid claim, however, is never tested.
9. **Self-similar rows and mixing layers, Result 61**: FLAGGED for the stop test. `†` is a no-op (no cfg key reaches `unify.symmetric` or `unify.mixing_layer`), and there are node reads in `unify.py:161, 171-172, 188, 249`.
10. **Principle, k-ω and S-A wall rows, Couette-Poiseuille, marched wake; K-series similarity and mixing**: CLEAN in practice (converged far below the caps, or caps feed `*`).

### Scorer gaps
- Marched rows (`zpg`, `apg`, `wakemarch`, `walljet`, sigma-path `mix`) never feed a cap hit into `*`.
- `conv` is discarded for the `kl` parallel and KKH rows.
- `†` never touches picard, ptol, iters or tol.
- `†` fixes the y grid for every marched row and changes only dx.
- `†` is identical on both grids for Result 61's wall, self-similar and mixing-layer rows. Its `log` section 4 lists "not grid-converged" only for the wall jet for that reason, not because those rows were tested.
