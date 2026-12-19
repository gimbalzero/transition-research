# Result 61 grid check: wall jet and starred similarity rows

Not a numbered result. This is a numerical check of Result 61 (scorecard model `r61`, `reports/turbmom_results/R61.md`).
Nothing in the rule or its constants was changed. Every run is the scorecard's own call with numerical inputs varied.
Defaults and existing logs are untouched.

Index line: R61 grid check. Wall jet S converges to 0.0586 ± 0.0005, not 0.0671: the scorecard's wall-normal grid is
too coarse above y = 2000, and the dx 0.01 value 0.0789 is a metastable start-up state. y_m/y½ converges to 0.147 (pass).
The plane-wake star is a tolerance artefact (0.0663, pass). The round-jet star is a period-4 limit cycle of the production
site; its relax → 0 limit is 0.0858–0.0860, on the band edge (fail by the bar's rule).

Context. `validation/turbmom_scorecard_k_r61.log` flagged wall jet S as 0.0671 (wj_dx 0.005) against 0.0789 (wj_dx 0.01),
and y_m/y½ as 0.132 against 0.118. It also starred the round jet (0.0855*), the plane wake (0.0663*) and the two ratios.

## Scripts and logs (replay times on 2 cores)

Verification at commit 061374a: `tools/verify_logs.py --jobs 2` OK on all five scripts (ENV python 3.13.18,
numpy 2.5.3, scipy 1.18.1); `pytest -q` 200 passed, 1 skipped.

| Script | What it varies | Replay |
|---|---|---|
| `validation/turbmom_r61_gridcheck_wj_dx.py` | wall-jet streamwise step 0.01 … 0.00125, fitting window, local S vs Re_m | 6 min |
| `validation/turbmom_r61_gridcheck_wj_dy.py` | wall-normal grid: whole grid ×1, ×2, ×4; inner-only and outer-only refinement | 6 min |
| `validation/turbmom_r61_gridcheck_wj_outer.py` | points above y = 2000: 226 … 7201, step check, window on the resolved grid | 13 min |
| `validation/turbmom_r61_gridcheck_sim.py` | round jet and plane wake, g1/g2, relax 0.2 and 0.1, full Picard tail | 14 min |
| `validation/turbmom_r61_gridcheck_sim_r05.py` | round jet, relax 0.05, g1/g2, 650 iterates | 14 min |

The shared helper is `validation/turbmom_r61_gridcheck_common.py`. It holds the scorecard's `walljet` and `sim` jobs for
`r61` with the grid, step, relax and iteration cap exposed as arguments.

## 1. Wall jet

### Streamwise step (scorecard grid: 500 points, x_end 6×10⁵, fit window x > x_end/2)

| dx_frac | S | y_m/y½ | de/y½ (1% edge) | u/U_m at 2.4 y½ |
|---|---|---|---|---|
| 0.01 (scorecard coarse) | **0.0789** | 0.118 | **2.39** | 0.0096 |
| 0.0085 | 0.0667 | 0.134 | 1.85 | 0 |
| 0.0075 | 0.0668 | 0.133 | 1.84 | 0 |
| 0.005 (scorecard primary) | 0.0671 | 0.132 | 1.85 | 0 |
| 0.0025 | 0.0673 | 0.135 | 1.86 | 0 |
| 0.00125 | 0.0673 | 0.135 | 1.86 | 0 |

On this grid the step is converged from dx 0.0085 down. On the finest three, S changes by +0.00018 and +0.00005, below
the march's rounding floor (an AVX2 machine gives +0.00011 and +0.00013), so no observed order is derived; the
earlier "order 1.8, Richardson 0.0673" held on one machine class only (amended 2026-12-19, nightly_drift.md P7).
S is 0.0671-0.0673 on the three. y_m/y½ is 0.132–0.135 and not monotone.

**The 17% jump at dx 0.01 is not truncation error.** At dx 0.01 the march enters a second state in the first records
(x = 3000), with a soft outer tail: u ≈ 0.3–1% of U_m out to 2.7 y½. The 1% edge sits in that tail at 2.4 y½ instead of
1.85 y½. W = de − y0 is then larger, so λ_E is larger (λ_E/W 0.150 against 0.120). The virtual front moves out and holds
the tail, so the state sustains itself. A restart test (exploratory, not in a committed log) showed that the state is
metastable. A dx 0.01 march started from a sharp-front profile entered it and then collapsed back to the sharp front
(de/y½ 2.40 → 1.92 at x ≈ 5×10⁵ after the restart). Marched to x 2.4×10⁶ from the scorecard inflow, dx 0.01 stays in the
soft state (S 0.0730, y_m/y½ 0.107). The trigger is the edge-defined feedback (floor and edge both at 1% of U_m),
which only the largest step enters. **The scorecard's coarse level (wj_dx 0.01) therefore cannot serve as a
convergence check for this rule.**

### Wall-normal grid: this is the parameter that matters

Both scorecard configurations use the same wall-normal grid, so the grid check never refined it.

| grid (dx 0.0025 unless noted) | S | y_m/y½ | de/y½ |
|---|---|---|---|
| whole grid, 499 points (scorecard) | 0.0673 | 0.135 | 1.86 |
| whole grid, 999 | 0.0648 | 0.137 | 1.78 |
| whole grid, 1999 | 0.0626 | 0.140 | 1.70 |
| dx 0.005: 2× points below y = 2000 only | 0.0671 (−0.1%) | 0.136 | 1.85 |
| dx 0.005: 2× points above y = 2000 only | 0.0652 (−2.9%) | 0.137 | 1.77 |

All of the sensitivity is in the outer spacing. Refining the outer grid with 274 points kept below y = 2000:

| points above 2000 | cell ratio | S, dx 0.005 | S, dx 0.0025 | y_m/y½ | de/y½ |
|---|---|---|---|---|---|
| 226 (scorecard) | 1.0344 | 0.06713 | (0.06726, whole grid) | 0.1356 | 1.84 |
| 451 | 1.0170 | 0.06521 | – | 0.1365 | 1.77 |
| 901 | 1.0085 | 0.06377 | 0.06262 | 0.1382 | 1.72 |
| 1801 | 1.0042 | 0.06108 | 0.06103 | 0.1431 | 1.66 |
| 3601 | 1.0021 | 0.05970 | 0.05980 | 0.1460 | 1.62 |
| 7201 | 1.0011 | 0.05910 | – | 0.1467 | 1.62 |

- Successive changes in S: −2.9, −2.2, −4.2, −2.3, −1.0%. The pre-asymptotic range lasts to about 1801 points.
  The last pair (3601/7201) agrees within 1.0%, which meets the 2% rule.
- Richardson, 1801/3601/7201: **S observed order 1.18, S∞ = 0.0586**. y_m/y½ observed order 1.9, ∞ = 0.147.
  The previous triple (901/1801/3601) gives order 0.97 and 0.0583, consistent.
- Step at the fine grids: dx 0.0025 against 0.005 changes S by −0.1% at 1801 and +0.2% at 3601. At 901 the change is
  −1.8%, so step and spacing interact where the front is under-resolved.
- Likely mechanism (hypothesis, consistent with the data but not proven). With p = 0.639 > ½, the balance
  τ = l²u_y² with l ∝ τ^p gives |u_y| ∝ τ^(½−p) → ∞ as τ → 0 at the outer front. The velocity profile therefore ends in a
  steep front: u falls from 0.19 to 0.001 U_m over 0.3 y½. The 1% edge de feeds W, λ_E and the virtual front, so its
  O(cell) placement error feeds back into the spreading rate. de/y½ settles at 1.62 only once a cell is about 0.2% of y.

### Fitting window (and Reynolds number)

S also depends on where it is fitted, because the march is not self-similar: local S keeps falling with Re_m = U_m y½/ν.

| window x | Re_m | S, scorecard grid (dx 0.005) | S, resolved grid (3601, dx 0.005) |
|---|---|---|---|
| 1.5–3×10⁵ | 0.9–1.1×10⁴ | 0.0689 | 0.0619 |
| **3–6×10⁵ (scorecard)** | 1.1–1.4×10⁴ | 0.0671 | 0.0598 |
| 0.6–1.2×10⁶ | 1.4–1.9×10⁴ | 0.0655 | 0.0577 |
| 1.2–2.4×10⁶ | 1.9–2.5×10⁴ | 0.0639 | 0.0561 |

- y_m/y½ on the resolved grid: 0.151, 0.146, 0.140, 0.134 at x 3×10⁵, 6×10⁵, 1.2×10⁶, 2.4×10⁶.
- The drift is the model's Reynolds-number dependence, not a numerical error: it is identical at dx 0.005 and 0.0025.
- It is not a cause of the S failure, which holds over every window.
- The scorecard window's Re_m (1.1–1.4×10⁴) is in the range of the data behind the band. Gupta et al. 2020 WJ1–WJ3 have
  Re_m ≈ Re_τ U_max/U_τ ≈ 2–5×10⁴; Eriksson et al. 1998 have Re_0 9600 at x/b 40–150.
- y_m/y½ stays inside 0.13–0.17 up to Re_m 2.5×10⁴ on the resolved grid.

### Converged wall-jet values (scorecard window)

| row | scorecard primary | converged (uncertainty) | band | verdict at converged value |
|---|---|---|---|---|
| wall jet S | 0.0671 | **0.0586 ± 0.0005** (Richardson 1801/3601/7201, order 1.2; ± = distance to the 7201 value; step ±0.2%) | 0.073–0.081 | **fail** (−20% from the band) |
| wall jet y_m/y½ | 0.132 | **0.147 ± 0.001** (order 1.9) | 0.13–0.17 | **pass** |

- **Is the scorecard's primary configuration adequate?** In step, yes: dx 0.005 is within 0.4% of the step limit.
- In the wall-normal grid, no: it is 15% high in S (0.0671 against 0.0586) and 10% low in y_m/y½.
- Its coarse level (dx 0.01) is inadequate as a check for this rule, because of the metastable branch above.
- R61.md's convergence claim (dx 0.005 and 0.0025 agree) is correct as stated, but it tests only the step.
- The verdicts are unchanged: S fails and y_m/y½ passes, at every resolution except the dx 0.01 outlier.

### Proposed configuration change (not applied; the parent decides, as it affects every model's wall-jet row)

1. Wall-jet grid: keep geomspace(0.2, 2000, 274), then 7201 geometric points to 4×10⁶ above (cell ratio 1.0011).
   Primary: dx 0.005 on that grid. Coarse: 3601 points above 2000, same dx (S differs by 1.0%, y_m/y½ by 0.5%).
   Drop wj_dx 0.01 as the coarse level.
2. Cost per model (r61, 1 core): about 230 s primary and 135 s coarse, against 55 s and 26 s now.
   A cheaper pair, 3601/1801, differs by 2.3% in S and would fail the 2% rule marginally.
3. Untested here: how the other paths (`sigma.march` for the principle and k-ω) respond to the finer outer grid.
   In scorecard_k their y_m/y½ rows already differ between configurations (principle 0.117/0.122, k-ω 0.103/0.100)
   although only dx changes. A one-model check per path should come before the switch.

## 2. Starred similarity rows

Note: the scorecard's r52-path similarity job ignores `sim_n`, so its coarse configuration repeats the primary
resolution. These rows were never grid-checked there. Here g1 = (max_step 2×10⁻³, nxi 6000), the scorecard's, and
g2 = (10⁻³, 12000).

### Plane wake: tolerance artefact

- g1: S settles to 0.066301 (last 40 iterates, spread 5×10⁻⁶). The stop test fails only because the production-site index
  toggles between two neighbouring sample points: w_o_new changes 1.6×10⁻⁴ per iterate against tol 10⁻⁶ (period 2).
- g2: the stop test is met at iterate 220, S = 0.066233.
- g1/g2 differ by 0.10%. **Converged S = 0.0663 ± 0.0001: pass** (band 0.060–0.105).

### Round jet: a true limit cycle of the production site

- The Picard iterate locks into a cycle in which τ_o's site (largest r τ|∂U/∂r|) jumps between the outer stress peak
  (w_o/w_max 0.77) and an inner one (0.43). On either peak alone S drifts toward the switch, so neither branch has a
  fixed point. The rule's "largest work-rate density" is discontinuous where the two peaks are equal, and the solution
  sits on that switching surface.
- This is neither a tolerance problem nor a resolution problem: the cycle is identical at g1 and g2 to 2×10⁻⁵.
- Its amplitude scales with relax (a numerical parameter), while its centre moves little:

| relax | cycle (last iterates) | mean | g1 / g2 |
|---|---|---|---|
| 0.2 (scorecard) | 0.08554 → 0.08605 → 0.08640 → 0.08664 (period 4) | 0.08616 | identical |
| 0.1 | 0.08573 – 0.08625 (period 4–5) | 0.08604 | g1 only |
| 0.05 | 0.08573 – 0.08605 (iterates 550–650) | 0.08589 | 0.085892 / 0.085893 |
| 0.05, 850 iterates (exploratory) | 0.08572 – 0.08601 | 0.08587 | g1 |

- The relax → 0 limit is **S = 0.0859 ± 0.0002** (0.0857–0.0861 covers the smallest-relax cycle and its drift).
- The band's lower edge is 0.086, so the row sits on the edge. By the bar's rule (pass only inside the band) it fails, by
  about 0.1–0.2%. The scorecard's 0.0855* is the cycle's low point, the iterate it happened to stop on at 900.
- The scorecard's `S_last` stores only the last 10 iterates, which happens to span 2.5 periods here. A cycle longer than
  10 would be under-reported.
- The `period` column of `turbmom_r61_gridcheck_sim.log` prints "none" for the round jet because its 10⁻⁶ test is
  stricter than the cycle's repeat accuracy (about 10⁻⁵). The "final cycle" lines show the period-4 pattern.

### Ratios at the converged values

The plane jet is 0.1052 (no star; stop test met).

| row | scorecard | converged | band | verdict |
|---|---|---|---|---|
| round jet S | 0.0855* | 0.0859 ± 0.0002 | 0.086–0.102 | fail (on the edge) |
| plane wake S | 0.0663* | 0.0663 ± 0.0001 | 0.060–0.105 | pass |
| wake / plane jet | 0.63* | 0.630 | 0.55–1.05 | pass |
| round / plane jet | 0.81* | 0.816 ± 0.002 | 0.82–1.0 | fail (needs S_round ≥ 0.0863) |

## 3. What it means for the progress bar

The bar (benchmark v2: four families weighted equally, best rule Result 61, 46%) reads Result 61's free-shear family
from `turbmom_unify_r61_scorecard.log`: 5/11.

| free-shear row | bar now | at converged values (this check) |
|---|---|---|
| plane jet | ✓ | ✓ (not re-checked here) |
| round jet | ✗* | ✗ (0.0859, on the edge) |
| plane wake | ✗* | **✓** (0.0663) |
| plane wake, marched | – | – |
| mixing layers r = 0, 0.6, 0.9 | ✓ ✓ ✓ (n 1201) | not re-checked here; R61.md's own grid study puts all three below 0.06 when converged (✗) |
| wall jet S | ✗ | ✗ (0.0586, further from the band) |
| wall jet y_m/y½ | ✓ | ✓ (0.147) |
| wake / plane jet | ✗* | **✓** (0.630) |
| round / plane jet | ✗* | ✗ (0.816) |

- **Rows in this check's scope:** two rows go from ✗* to ✓ (plane wake, wake/plane jet) and none go the other way.
  Free-shear 5/11 → 7/11, and the bar 46% → about 51% (+2/11 of one family in four).
- **Honest total:** the three mixing-layer passes are at n 1201, which R61.md already showed is not grid-converged.
  The scorecard_k coarse level does not refine them either: the r52 path's `r52_ml_n` is the same in both configurations.
  With the converged mixing layers the free-shear family is 4/11 and the bar about 44% (−2 points).
- So the bar's honest value for Result 61 is 44%, or 51% if the mixing layers are taken at n 1201. It is not 46%.
- Recommendation: the parent should re-score the mixing-layer rows with `full_mlconv` before deciding.
- Caveat for the scorecard_k count: "2 rows not grid-converged" for Result 61 is an undercount by construction. On the r52
  path the coarse configuration refines neither the similarity rows (`sim_n` ignored), nor the mixing layers
  (`r52_ml_n` unchanged), nor any path's wall-jet wall-normal grid.

## Run report

- Phases (UTC, 2026-12-11):
  - orientation 06:42–06:50;
  - exploratory wall-jet and similarity runs 06:50–07:10;
  - committed scripts written and run 07:10–07:40 (compute: wj_dx 6 min, wj_dy 6, wj_outer 13, sim 14, sim_r05 14;
    two chains, 4 cores);
  - worker restart, idle 07:40–10:45 (about 3 h; no work lost: every script had finished and written its log);
  - commit, verification and write-up from 10:45.
- Hiccups:
  1. The worker restart, about 3 h of wall time. Prevention: commit logs as soon as each script finishes; here they
     were written but not committed.
  2. The period detector in `turbmom_r61_gridcheck_sim.py` uses a tolerance tighter than the cycle repeats. It is
     cosmetic and documented above; a 14-min rerun was not worth it.
- Speed-ups for the next session:
  - The wall-jet march is cheap (26–230 s), so a whole refinement study fits in one script.
  - The similarity Picard costs 0.7–1.3 s per iterate, so iterate counts dominate. 300 iterates are enough to see a
    cycle at relax 0.2.
- Papers used: Gupta et al. 2020 (arXiv:1905.00248) and Eriksson, Karlsson & Persson 1998 (ERCOFTAC case 055), both
  already in the register through `data/wall_jet_gupta2020` and `data/wall_jet_ercoftac`. No new papers.

**Note, 2026-12-12.** The wall-jet conclusions in this file rest on marching steps whose inner iteration did not converge ([diagnosis](walljet_march_convergence.md)). They are withdrawn until a judged result re-establishes the wall-jet rows.
