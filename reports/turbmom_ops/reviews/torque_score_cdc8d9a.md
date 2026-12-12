<!-- Independent adversarial review of the clean-slate torque_score tool at cdc8d9a, 2026-12-12. Stored verbatim. Reviewer: a general-purpose agent with its own context, not the judge. All numbers screen-grade. -->

## torque_score adversarial review (worktree at cdc8d9a, nothing in the repo modified)

Scratch scripts are in /tmp/claude-0/s/755704392552/scratchpad/ts_review/: `manuf.py`, `game.py`, `real.py`, `trunc.py` and `validate_replay.log`. All numbers below are screen-grade.

**Verdict: FIT WITH NAMED CHANGES.** The torque numerics are sound. The grade can be gamed by masking, and in the shear region it cannot see the normal stress at all. Both facts have to be fixed or stated before the tool is offered to other groups.

### Confirmed defects

1. **The shear-region grade cannot see N, which is the quantity the oracle is meant to isolate.**
   - On real data (29 cases), if a closure has R12 equal to the DNS value, its N barely moves the shear grade:
     - N = 0 gives shear E 0.244/0.246/0.243 (base/x/y), graded **PASS**.
     - N = 2×N_DNS also gives E 0.244, **PASS**.
     - N = −N_DNS gives E 0.49, PARTIAL.
   - The reason is that rms I_T in the shear region is dominated by I_yy (F_N ≈ 0.2), so any N error of order N gives E ≈ F_N, which is below the 0.30 line.
   - This means a "shear PASS" for the Boussinesq oracle (or any closure using the DNS R12) says nothing about the N–R12 relation. The README presents the oracle as the way to test exactly that relation.
   - Reproduce: `game.py`, rows B and D.

2. **A closure can mask itself into a PASS, and the verdict does not show coverage.**
   - Cells where the closure returns NaN are dropped from both the error and its normaliser. A verdict needs only 5 scored cells in each of 5 cases, and the graded output does not report the fraction of cells scored.
   - A wrong closure (N = 0, DNS R12) that returns NaN wherever |N_DNS| > 0.3 × its column maximum grades recirc **PASS** (E 0.23, 97 of 393 cells, 8 cases).
   - Repro: `game.py`, row G.
   - The oracle's own `mask_frac`, a free parameter, changes the verdicts on the same data:

     | mask_frac | shear | recirc |
     |---|---|---|
     | 0.1 | INCONCLUSIVE | FAIL |
     | 0.2 | PASS | FAIL |
     | 0.3 | PASS | INCONCLUSIVE |
     | 0.5 | PASS | NOT EVALUATED |

     The set of cases in the median also changes with it: 29, then 25, 22 and 21 scored cases in the shear region.
   - Repro: `game.py`, rows F.
   - Nothing in the tool stops a submitted "closure" from reading `ctx["uu"]`, `ctx["vv"]` and `ctx["uv"]` and returning the DNS stresses.

3. **I_xx is integrated over a truncated y-range (minor).**
   - In `_integrals`, `yy = np.arange(y1, y2+1e-12, dyi)` stops at the last whole multiple of dyi below y2.
   - On the Xiao grids this drops a median 2.2% (up to 4%) of the 0.2 H cell height. In the y-resolution variant it drops 5.2% (up to 8.2%).
   - So part of what the y-variant reports as resolution sensitivity is this artefact. The effect on I_T is small (≤1–2%) because F_x is 0.05–0.25.
   - Fix: use `np.linspace(y1, y2, n)`.
   - Repro: `trunc.py`.

4. **The validation's V3 grade check does not go through `graded()`.**
   - It re-implements the grading by hand: no `cases_scored` check, and a shared NEAR is printed as the verdict "NEAR" instead of "INCONCLUSIVE (near a line)".
   - G1 and the V4 grade check do call `graded()`. Everything else in the validation calls the same `prepare`/`cells`/`case_stats` functions, on the real column layouts and with the same oracle mask.
   - The validation never tests a wrong closure that is masked or insensitive (defects 1 and 2), and it never uses noisy data.

### Rule change (question 4)

- **Disclosed:** yes. The README and STATE.md both say the resolution rule changed from max(20%, 0.02) to grade agreement after a smoke run, and the v1 log is kept.
- **Not verifiable:** the smoke run has no committed log, so the claim that it was synthetic-only cannot be checked. The rule commit (a90c009) came 1 m 42 s after the tool commit.
- **Real data had been seen:** the T7u real-data log (3bcc918, 19:40) predates the change. It scored the same oracle idea on the same 29 cases: shear E 0.224/0.286/0.224, recirc E 2.56/4.35/2.86. The README does not mention this.
- **Effect on the oracle verdicts I can reproduce:**
  - Shear stays INCONCLUSIVE under both rules.
  - Recirc goes from INCONCLUSIVE (old rule) to FAIL (new rule), which is harsher for the oracle.
  - So the change did not favour a pass on the known real data.
- **In general the new rule is more permissive inside a band.** Base E 0.05 with x-variant 0.28 now gives PASS, where the old rule said INCONCLUSIVE. A doubling inside the PARTIAL band (0.33 to 0.66) also goes unflagged.
- **The current shear verdict is fragile.** The x-variant E is 0.279, only 0.003 inside the NEAR band. At 0.275 the verdict would flip to PASS.
- **Wording:** the README calls the old rule "a fixed absolute tolerance". It was mainly relative (20%, with a 0.02 floor).

### README honesty (question 5)

- **Stated:** the one geometry family, the recovery region not covered, the ill-conditioned ν_t inversion, scoring on the DNS mean field rather than the closure's own solution, and the 0.2 H resolution.
- **Missing:** defects 1 and 2.
  - Also missing: the scored region excludes the 0.05 H next to the wall and everything above the velocity maximum.
  - In tall domains (L_y 4.048) the "shear" region runs up to the U maximum in the lower half of the column. It has 3–4 times as many cells, so it is not only the separated shear layer.
  - There is no estimate of the statistical noise in the DNS torque, which is built from y-derivatives of the DNS uv.
  - The 29 cases are one correlated family, and recirc medians rest on cases with only 7–9 cells.
- **Overclaim:** "A closure is right for the 2-D mean flow exactly when its T is right" holds for T over the whole domain. The tool checks T only in a sub-region, at 0.2 H resolution, and to within screen lines.
- **Usability:** `graded()` returns NOT EVALUATED for fewer than 5 cases. A user who scores 2–3 cases gets per-case numbers only.

### Concerns I could not confirm

- **DNS sampling noise** in R12,y and N could set an E floor on real data that the smooth manufactured fields do not show. I did not test this.
- **The gauge error grows linearly** with the size of an Airy component the closure adds. An Airy field about 3× the data stress gives E 0.04–0.08, about the same as the method floor. That is harmless at that size, but I did not bound it.

### Checked and found sound

- **Definition and sign.** T = N,xy + R12,yy − R12,xx matches the stated definition and is the stress source in the mean vorticity equation. The corner sum, the R_y-jump and R_x-jump boundary forms are the correct exact conversions of the cell integral. The non-uniform 3-point derivative and the non-uniform Simpson weights are correct.
- **The grid** is a Cartesian immersed-boundary grid (stretched in y, the same at every column, with the first fluid point varying). It is not curvilinear, so rectangular cells in physical space are correct.
- **Test 1, closed-form T integrated over the cell area** (2-D Gauss quadrature, not the boundary form the validation uses):
  - The tool's I_T matches to 0.37% rms on a uniform grid and 0.45% on a non-uniform-x, tanh-stretched-y grid with a column-dependent wall.
  - The resolution variants match to 0.6–0.8%.
  - Repro: `manuf.py`.
- **Test 2, Airy gauge.** I added stresses from φ = 0.01 sin(1.3x) cos(2.1y)(1+0.3x), whose torque is zero symbolically. The resulting closure scores E 0.039–0.084 across the grids and variants. Repro: `manuf.py`.
- **An exact closure (the DNS stresses) gives E = 0 exactly.** I found no way to give an exact closure a bad score.
- **`validate.py` replays** in 23 s and its output is byte-identical to `validate.log`.

### Real-data run with the built-in Boussinesq oracle (question 6, screen-grade)

- **Runtime:** 0.08 s for 3 cases, 0.8 s for all 29. It runs without errors.
- **3 cases** (alph10-12-3036, alph05-4071-3036, alph15-10929-3036):
  - Shear: F_N 0.244, E 0.223.
  - Recirc: F_N 0.723, E 2.64 (2 cases scored).
  - Verdict: NOT EVALUATED, because there are fewer than 5 cases.
- **All 29 cases:**

  | Region | F_N (median) | F_x | E base/x/y | Verdict |
  |---|---|---|---|---|
  | Recirc | 0.723 | 0.199 | 1.385 / 2.266 / 1.631 | FAIL |
  | Shear | 0.205 | 0.045 | 0.216 / 0.279 / 0.219 | INCONCLUSIVE (resolution) |

- **Agreement with T7u:** the F_N values match T7u exactly (≈0.7 recirc, ≈0.2 shear). The recirc E differs from T7u (1.39 against 2.56) because the oracle masks differ.

**Changes needed before sharing:**
- Report the fraction of cells scored, and fail or flag low coverage.
- Fix a single oracle mask, or report results across a range of masks.
- State that the shear-region grade does not test N when R12 comes from the DNS. Better, also report E_N = rms(I_N,c − I_N,d)/rms(I_N,d) separately.
- Fix the `arange` truncation.
- Route V3 through `graded()`.
- Disclose that the T7u real-data numbers predate the rule change.
- Soften the "exactly when" sentence.
