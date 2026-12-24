JUDGE REPORT  mode=GATE  item=B1D S-A-RC and SST-RC  commit=a31a0c8

**1. Equations: FROZEN WITH LIMITS**
- All constants, limiters and definitions match the NASA page.
- I derived N by hand for the three flows, including the turning-basis term w/r and the frame term. All three agree with section 4, signs included.
- **limits:** the SST column is SST-VRC in NASA's naming; print that name. Choice 3 (vorticity production) can change the curved channel, so name it there.

**2. Verification: FROZEN WITH LIMITS**
- One author for both codes is acceptable here: my derivation and the finite-difference tensor check cover the shared formula. I also read how the first code applies the factor; it is right.
- Shur's channel discriminates: U/U_m rms 0.026 with the correction, 0.137 without. It is one low-Re case, read off a reprint.
- SST must say: "SST-VRC, from NASA's page; no published result reproduced; primary paper not read."

**3. SST-RC on the rotating channel: FROZEN WITH LIMITS (printing it is allowed)**
- **limits: the cause is only partly shown.** I smoothed the jump, off-row, one start:

| case | published jump | smoothed |
|---|---|---|
| Re_b 2900, Ro 0.5 | fails (200) | converges at every width tried (200 or 400) |
| Re_b 20000, Ro 1.0 | fails (200) | still fails at both widths tried (200) |

- So the jump is a real cause in the first case and not shown to be the only one in the second. "Jumps from node to node" is also wrong for the first case: the factor switched once, at the core's edge.
- Page and column may not say that no solution exists.
- **N = 3200**, both starts: the grid SPEC always runs to. About 80 min a case, extrapolated from the page's 18 min to 800. Print: "not converged to 3200 intervals; SPEC's 25600 not tried". This is not SPEC's "unconverged" and needs a recorded exception. If a pair is accepted earlier, SPEC applies as usual.

**4. Owed before the F3 rows**
- **decides:** a locked, hashed runner for these columns, with N and labels fixed. `tools/b1d_run_rows.py` does not know them.
- **decides:** two-code agreement at off-row extremes: rotating channel Ro near 2.5 at Re_b near 30000 (S-A-RC); pipe N near 0.3 and 3 at Re_b near 10⁵; curved r_c/H near 3.5 and 35 at Re_b near 80000. The only high-N pipe case tested was laminar.
- **limits:** correct section 5 and 8's cause statement; add to SPEC section 7 the two names and this page.
- **minor:** the S-A-RC pipe-at-rest check stays a reported FAIL (2·10⁻⁹); no row has N = 0.

NOT CHECKED: Shur 2000, Smirnov & Menter 2009, Alletto's figure; second code's source; logs read, not rerun. No scored row or scores file; worktree removed.

---

JUDGE REPORT  mode=GATE  item=B1D RC side columns, addendum  commit=52e7038
VERDICT: FROZEN WITH LIMITS stands.

1. **Diff:** one commit, three files: extremes script, its log, page section 8. Runner, model files, row map and earlier 14 results untouched.

2. **Label lifted**, for turbulent rows only:
 - S-A-RC rotating channel: up to Ro 1.90
 - S-A-RC rotating pipe: up to N 0.97
 - SST-VRC rotating pipe: up to N 1.84

 It stays on any turbulent row above these, including S-A-RC at Ro 2.1 or N 1.0 and SST-VRC at N 2.0, should they come out turbulent. SST-VRC rotating channel gains nothing.

3. **limits:** the switches were found at Re_b 25000 and 1e5; the rows are at 30000-31600 and 133000. The page's "up to the highest N and Ro at which there is one" holds only at the tested Re_b.

4. **minor:** the new turbulent cases are marginal (max mu_t/mu 1.01-1.07). Largest difference is 0.0068%, as claimed.

NOT CHECKED: log read, not rerun; no solve.
