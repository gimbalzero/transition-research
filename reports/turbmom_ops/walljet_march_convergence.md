# Runner-dependent logs and the wall-jet march: diagnosis (2026-12-11)

Status: diagnosis only, not a result and not judged. Stored verbatim from the diagnosing agent's report on branch
`infra/runner-dependent-logs` (aa51aa5). The numbers under B, C and item 4 are from that agent's own runs; they are
not in a committed log and must not be quoted as results. They are the reason the wall-jet rows are marked not
converged until a judged result re-establishes them.

## Report: runner-dependent logs A–D

**Pushed:** branch `infra/runner-dependent-logs`, head **aa51aa5**, two commits on top of 30ff024 (f20b36f, aa51aa5). It fixes A and D. B and C need decisions. Their causes are in `src/turbmom`, and fixing them would change scored values, so I changed nothing there.

**Environment for all runs:** pinned venv (python 3.13.18, numpy 2.5.3, scipy 1.18.1), OMP/OPENBLAS threads = 1.

**How I emulated other machines:**
- **Rounding perturbation:** inputs scaled by 1 + 1e-13·N(0,1), with seeds.
- **numpy SIMD:** `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"`. The old names (`AVX512F …`) are silently ignored by numpy 2.5. I checked that the new names change exp/log/cumsum output at about 1e-12.
- `OPENBLAS_CORETYPE=Haswell`.

The CI evidence comes from the job logs of run 48841628848 on commit b37f7d0 (jobs 150212065140 and 150212065132).

### A. `validation/turbmom_rans2d_curv_channel.py`

**Cause.**
- Of the 9 columns, `it 2d` and `it curv` are iteration counts. `rel diff`, `max du/u`, `max dnu~` and `max|v|` are differences at residual level. All six change with the rounding path. C_f does not.
- Across the runner, this container and perturbed runs (seeds 1–4), on converged rows:
  - iteration counts ranged 813–4595 (rans2d) and up to 7602 (curv)
  - |C_f rel diff| ranged 8e-11 to 8e-8
  - du 2e-10 to 7e-8
  - dnu~ 9e-10 to 9e-7
  - |v| 1e-12 to 5e-10
- The docstring's claim that the difference "falls with the tolerance" does not hold everywhere: on the runner, 96 cells at tol 1e-8 gave 8.2e-11, against 9.3e-10 at tol 1e-10.

**Change.**
- Each row now reads `C_f rans2d, C_f curv, stop test met (yes/no per code), within bounds (yes/NO)`, then `rans2d iters N, curv iters M`.
- The bounds are fixed and printed in the log: |C_f rel diff| < 1e-6, du < 1e-6, dnu~ < 1e-5, |v| < 1e-8. Each is at least 10× the largest value observed.
- The counts sit inline after `iters`. A right-aligned column under an `iters` header does not work: when a count changes width (e.g. 813 vs 1459), the line's layout changes and verify_logs reports it.
- Raw differences now go to stderr. C_f values are unchanged.
- I added a short note to `reports/turbmom_ops/rans2d_curv.md`.

**Verified.**
- `tools/verify_logs.py` gives OK.
- Checked with `verify_logs.differing`, the perturbed outputs that converge (seed 1) and the runner's line values pass.
- `tests/test_verify_logs.py`: 6 passed. `tools/check_repo.py`: all ok.

**Needs a decision: a real solver problem, not formatting.** On some rounding paths a solver fails on the 96-cell grid (SA cfl 1, Anderson 8):
- **AVX-512 disabled:** rans2d hits the 6000-iteration cap at C_f 0.005773 (2.4% low). With `guard={}` it raises FloatingPointError at iteration 347.
- **Perturbed seeds 1–4:** rans2d hits its cap in 2 of 12 solves (C_f 0.005307 and 0.000062), and rans2d_curv in 2 of 12 (C_f 0.005622 and 0.005161, at 8000).
- **Unaffected:** every 192-cell solve converged.

The new log shows such a failure as `no` / `NO` and verify_logs reports a DIFF, which is correct. But this script can still fail CI on a machine whose rounding path hits it. Making it robust means changing solver settings or the solver, which I did not do. The komega channel script (`turbmom_rans2d_curv_komega_channel.py`) prints the same residual-level columns and has the same exposure; I did not change it.

### B. `validation/turbmom_r61_gridcheck_wj_outer.py`: not changed, needs a decision

**What differs.** Only derived lines differ on the runner: successive % changes, Richardson orders and extrapolations, and the step check. The S and y_m values themselves agree within the 1% tolerance. Richardson amplifies small S differences; for example the order goes 0.41 → 0.82.

**Spread.**
- Grid-check case n_out 226, dx 0.005:
  - S = 0.067129 unperturbed. Seeds 1–4 give 0.067065–0.067186, a spread of ±0.1%.
  - y_m/y_1/2 is 0.13555–0.13562.
  - de/y_1/2 is 1.823–1.846.
- On the scorecard's own grid, S ranges 0.06703–0.06719 over 7 runs. Disabling AVX-512 moves it from 0.067080 to 0.067110. `OPENBLAS_CORETYPE=Haswell` had no further effect.

**Mechanism: the per-step Picard iteration in `src/turbmom/walljet.py` `march` does not converge.**
- The settings are `picard=40, ptol=1e-8`; the loop and stop test are at walljet.py:177–201.
- In the scorecard configuration, 5546 of 6222 steps reach the 40-iteration cap. The final residual |Δu|/U_m has median 6.5e-6, 90th percentile 4.9e-5 and maximum 1.4e-3. It stagnates or oscillates rather than decaying.
- Each step's result is therefore the 40th iterate of an iteration that is not contracting. The map also contains a discontinuous choice: the τ_o site is an argmax over the outer region (walljet.py:55), and it changes in about 800 steps.
- A 1e-13 change in the inflow grows to 1e-6 in x within 5 steps, and to 5e-4 in y_1/2 by x ≈ 7e4.
- Forcing all 40 iterations (ptol = 0) does not remove the sensitivity (0.067174 vs 0.067130), so the stop decision is not the cause.
- Neither a grid-snapped half-width nor the fit is the cause: `edge` interpolates y_1/2.

**More serious: the scored value depends on the Picard cap.** These are the scorecard's own wall-jet job for r61 at FULL cfg (wj_dx 0.005):

| Picard cap | S | y_m/y_1/2 |
|---|---|---|
| 40 (default) | 0.06708 | 0.1317 |
| 60 | 0.06641 | 0.1329 |
| 100 | 0.07591 | 0.1220 |
| 200 | 0.07609 | 0.1223 |
| 1000 | 0.07605 | 0.1223 |

- With enough iterations, the march goes into the soft-tail state: de/y_1/2 is about 2.27 (measured at n_out 226, cap 400). This is the state r61_gridcheck.md calls metastable, at dx 0.01.
- On the grid-check grid with cap 400, three runs gave S 0.0759–0.0761.
- Even at cap 400, about 9% of steps never converge (the τ_o site cycles).
- So the R61 grid check's conclusions ("S converges to 0.0586", the Richardson values) rest on steps that are not converged.

No change to the validation script makes these lines stable without changing the scored call, so I stopped there, as instructed. **Decision for the owner:** whether walljet.march's Picard cap and stop test (a solver default) should change. That would move the scored R61 wall-jet S into its band and y_m/y_1/2 out of its band.

### 4. Scored R61 wall-jet row (Result 61 column of `turbmom_scorecard_k_r61.log`)

- **Rounding alone cannot flip pass/fail.**
  - Primary S ranges 0.06703–0.06719, about 8% below the 0.073 band edge (✗).
  - y_m/y_1/2 ranges 0.13167–0.13173, 1.3% above the 0.13 edge (✓). It carries † because the coarse grid gives 0.118.
  - Coarse (wj_dx 0.01) S ranges 0.0784–0.0791 over 6 runs and y_m/y_1/2 0.1177–0.1185, so † is stable.
- **The Picard cap does flip it:** converged iterations give S ≈ 0.076 (passes) and y_m/y_1/2 ≈ 0.122 (fails).

### C. `validation/turbmom_scorecard_k_r61.py`: not changed, needs a decision

**(i) Wall-jet y_m/y_1/2 for the Principle.**
- Under 1e-13 perturbations the primary value is bimodal: 0.1174–0.1176 (3 of 9 runs) or 0.1214–0.1217 (6 of 9). Coarse is 0.1219 in most runs, 0.1181 and 0.1145 once each.
- The ratio between the two modes is 1.034, which is exactly one cell of the geomspace(0.2, 4e6, 499) grid.
- **Mechanism:** `sigma._scales` returns `ym=float(y[im])` with `im = argmax` (src/turbmom/sigma.py:660–668). The velocity maximum sits on the grid node without interpolation, and two neighbouring nodes are almost tied. `walljet.edge` (walljet.py:21–24) does the same.
- Whether the primary and coarse values land on the same node decides the † and hence the "rows not grid-converged" count (15 vs 14).
- Both modes are below 0.13 (✗), so pass/fail cannot flip.
- Principle S ranges 0.06920–0.06951 (✗, band 0.073–0.081).
- k-ω 2006 was bit-stable in all 9 perturbed runs: S 0.09911, y_m 0.1027 (both ✗).
- Fixing this means interpolating y_m in src, which changes a scored value.

**(ii) The "bit-identical on N/74" line** is printed by `validation/turbmom_scorecard_k.py:179`, which also feeds `turbmom_scorecard_k.log`.
- **Proposed fix:** print only "within the verify_logs tolerance on N/M" to stdout, and send the bit-identity count to stderr or the json.
- Not applied: both scorecard logs take about 3 h each to regenerate, and the r61 log would still differ because of (i).

### D. `validation/turbmom_d42_step_ownership.py`: fixed

- The two B0 lines now read `…cells, iters N, final dvel R, dturb R; floor C_f sign changes … x_r/H = …`. `res` is (dvel/vmax, dturb) from rans2d.py:900.
- Log regenerated in full (about 18 min). It is byte-identical except those two lines.
- `verify_logs` gives OK on aa51aa5. `same_line` accepts the runner's 433 / 7.7e-09 / 6.6e-09 and 1217 values, and still rejects a changed x_r/H.

### Not established
- I could not reproduce the runner's exact values; the emulation is only via SIMD flags and perturbations.
- Not tested: cap-converged Picard at finer n_out or at dx 0.0025.
- I did not count how often the Principle y_m mode differs between the primary and coarse runs on a given machine.
- Separately, job verify-logs (2) failed on `turbmom_rans2d_backstep_l2.py` with "Factor is exactly singular". That is the issue already addressed on main at 30ff024.

### Scratch evidence
- Wall jet (B and C): <session scratch, not kept>/b/ (pert.py, trace.py, sc.py, sc2.py, c_sweep.jsonl, *.npz)
- Channel (A): <session scratch, not kept>/a/ (pert.py, one.py, p*.log, q*.log)
