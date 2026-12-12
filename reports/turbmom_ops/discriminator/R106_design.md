# R106 design (discriminator, DESIGN mode, 2026-12-12)

Stored verbatim. Input to the reservation `reports/turbmom_results/R106.md`.

---

DISCRIMINATOR REPORT  mode=DESIGN  commit=870fec5
CLAIM / ASSUMPTION: R106. Every bar cell except the two wall-jet rows is converged. Raising caps tenfold and doing a genuine refinement moves no cell by 2% or more and flips no pass/fail. Scope: Result 61, Principle, k-ω, S-A, plus K1, K2 c1.0 and K2B c1.0 (these are also bar rules in progress_benchmark.json).

ALREADY DECIDED BY COMMITTED, VERIFIED LOGS. These cells are not blind. Restate the claim or record them as predicted failures.
- Result 61 mixing layers (turbmom_scorecard_mlconv.log), n 1201→2401: 0.0631/0.0711/0.0721 → 0.0541/0.0613/0.0622, about −14%. At r=0 the cell flips to a fail. Each further doubling still moves about 8%.
- Result 61 plane wake (r61_gridcheck): on the g2 grid (max_step 1e-3, nxi 12000) the stop test is met at 0.06623 (−0.1%). The * goes away, so the bar class changes from fail to pass. The wake/jet ratio follows.
- Result 61 round jet: a period-4 cycle of the production site, identical on g1 and g2. Its centre, 0.0859, sits on the band edge 0.086. No cap removes the *.
- Cells that already carry †: halving the committed primary−coarse gap (first order) predicts further moves above 2% and some flips. Principle APG m18n:1500 −5.1→−2.1 and b2n:2300 −6.1→−4.9. S-A ZPG 3274–4061 +3.8…+6.0 → +1.2…+2.9, i.e. the reference model gains rows.
- 26 of Result 61's in-scope cells lie within 2 points of a band edge, 9 within 1 point. Examples: couette1975 −2.7, open181 +3.5, zpg1421 −3.6, m16n:1500 +4.4. Moving less than 2% does not imply the classification is kept, so freeze the two tests separately.

RIVALS
H0 the claim.
A1 The knob never reaches the solver. † is already a no-op on 22 Result 61 rows. Halving dx moved Result 61's BL rows by at most 0.03%, which fits either "converged in dx" or "dx unread".
A2 Real truncation error, first order in dx or upwind in n. Fits every † pair and mlconv.
A3 Node-read quantum: bl.delta99 in Result 61's edge cap (4.3% per node), the k_star and x01 argmax reads in unify.symmetric, and cpflow's ownership mask frozen at iteration 300.
A4 Stall at the cap that does not move the value. S-A bl.march hits the cap on 99.9% of steps, yet values are unchanged at a cap of 120 (scratch).
A5 The cap binds and moves the value. k-ω APG m18n at cap 400: x=600 goes −10.0→−11.0. k-ω similarity rows are starred.
A6 No fixed point (limit cycle), as in the Result 61 round jet.
A7 Several fixed points / basin dependence. S-A plane wake is 0.311 on the primary grid and 0.058 on the coarse one; the wall jet is the precedent.
A8 † caused by a bad coarse grid while the primary is fine. Candidates: S-A wake, Principle mix0 (coarse 0.0274).
A9 A factor held fixed in every configuration: yp_first 0.05 (k-ω's ω_w = 6/(β y1²)), klbl n=320 hard-coded, BL ymax, mixing-layer L, cpflow freeze.
A10 Machine rounding path: cycle phase, node ties, the level a stall settles at.

DISCRIMINATING RUNS. One harness pass per configuration covers every in-scope model; skip zpghi, r_m and wall jet.
R0: primary configuration, repeated on the audit machine.
R1: every cap ×10, tolerances and grids unchanged.
- rans1d iters 2000, komega 4e5, sa 4e6, sigma.parallel 2e6, parallel_komega 4e5.
- sigma.march picard 500, bl.march 400, klbl 800, klwidth maxit 3e4, cpflow maxit 6e4.
- similarity iters ×10, KL_SIM 3e4, unify.symmetric 9000, unify.mixing_layer 4e6, mixing_layer_kl 2e6, brentq maxiter 1000.
- Every loop logs its effective cap, maximum iterations used, number of steps at the cap and the spread of its last 10 iterates.
R2y: space only, caps as R1.
- Geometric grids nested: n' = 2n−1 with the same endpoints (bl.make_grid 639, klbl 639, rans1d/komega/sa geomspace(yp1, Re_tau, 2n−1)).
- sim_n 2001, kkh_n 2401, r52_ml_n 2401, mix_n 1601, kl_n 3200, kl_sim_n 4001, kl_mix (4801, 9601).
- Result 61 similarity: nxi 12000, max_step 1e-3.
- Marched wake: y = [linspace(0,3,601), 3·geomspace(1,3000,599)[1:]].
R2x: step only. zpg_dx 0.01, apg_dx 0.01, wm_dx 0.005, mix_dx 0.005. The logged step count must double.
Rn: Result 61 ZPG and APG on the primary grid, with bl.py:94 using bl._delta99_interp(y,u) instead of bl.delta99.
Rw: k-ω and S-A wall rows with yp_first 0.025 and n'=2n.
R5 (run when R1 or R2 moves a cell by >2% or a * persists): R1 settings, starting from the R2 solution interpolated to the primary grid. For cpflow, freeze 3000 instead.
R2xy (combined): only where |R2y−R0| + |R2x−R0| > 1 point.

Prediction table (shift against R0):
- H0: R1 <0.5%; R2y and R2x <2%; R5 equals R1.
- A1: R2y/R2x bit-identical to R0, counts not doubled (separates from H0 by about 1e-6).
- A2: R1 <0.1%. R2x ≈ (R0−coarse)/2 ±50% (numbers above). Result 61 BL R2x <0.02%.
- A3: R2y below one node quantum, with the sign alternating between stations. Rn reproduces the R2y shift within 30%; R2x ≈ 0.
- A4: R1 <0.1% with loops still at the ×10 cap.
- A5: R1 moves >0.5% (k-ω m18n:600 ≈ −11.0 ±0.3).
- A6: the * persists and the cycle band stays put (round jet 0.0855–0.0866 in R1 and R2y, within 2e-5).
- A7: R5 differs from R1 by >2%.
- A8: |R2−R0| <2% while |coarse−R0| >2%.
- A9: R2y moves less than 0.05 point but Rw moves more than 0.3 point.
- A10: R0 differs from the committed log beyond the verify_logs tolerance.

Uncertainties: ±50% on the first-order estimates, because the convergence order is unknown. The node quantum comes from the grid ratio. The noise floor is set by R0's reproduction.

CLASSIFICATION RULE (per model and row)
- d(a,b) as grid_ok: on 1+e for error rows, a/b−1 otherwise.
- Vf = R2xy where run. Otherwise, for marched rows, R0 + (R2y−R0) + (R2x−R0); for the rest, R2y.
- CONVERGED needs all of: R0 reproduces the log; d(R1,R0) ≤2%; d(Vf,R0) ≤2%; every loop met its tolerance (or, at the ×10 cap, d(R1,R0) ≤0.1%); and R5, if run, within 0.5% of R1.
- NOT CONVERGED otherwise, tagged CAP, GRID-y, GRID-x, CYCLE, BRANCH or MACHINE.
- CLASSIFICATION CHANGES, reported alongside the first label: the band membership or bar mark of Vf differs from the committed cell. Here * comes from R1/R2's stop tests and † means d(Vf,R0) >2%.
- Add an EDGE note when the band edge lies within |Vf−R0| of Vf.
- The claim holds only if every cell is CONVERGED with no CLASSIFICATION CHANGES.

CONTROLS AND BASELINE
- Every shift is measured against R0 on the same machine, not against the committed log.
- R2y must reproduce mlconv n2401 (0.0541/0.0613/0.0622) and gridcheck g2 (0.06623, 0.10512). This proves the knobs reach the solvers.
- Principle and Result 61 wall rows must stay identical in R0. They come from two separate solvers.
- Principle mix0.6/0.9 and k-ω mixing-layer rows must stay within 0.1%; mlconv shows them converged.
- Sharing: Principle and Result 61 KKH are one computation. The K2 variants share their similarity and mixing-layer rows.
- Cost on 4 cores: R0 about 1.5 h; R2y and R2x about 2–3 h each. R1 is dominated by the Result 61 round jet and wake at 9000 iterates (about 6.5 core-hours, from 976 s and 1381 s per 900) and by S-A BL at picard ×10. Rn about 20 min.

RESIDUAL AMBIGUITY
- If the k-ω similarity * persists in R1, slow convergence (A5) cannot be told from a cycle (A6) without a relax sweep.
- Non-self-similarity and fit-window drift (marched wake, BL Re dependence) are not numerics; no run here tests them.
- The round-jet edge at ±0.0002 stays undecidable.

SEEN
- Read turbmom_scorecard_mlconv.log, turbmom_r61_gridcheck_sim(_r05).log, turbmom_r61_free_converged.log, r61_gridcheck.md.
- /tmp/claude-0/s/755704392552/scratchpad/margin.py: edge margins from both logs.
- /tmp/claude-0/s/755704392552/scratchpad/fo.py: first-order extrapolation from the json primary/coarse pairs.
- Inline python on turbmom_scorecard_k_r61.json: Result 61 BL primary vs coarse ≤0.03%. Every Result 61 wall, similarity and mixing value is bit-identical between primary and coarse, except KKH.
- Inline python on turbmom_scorecard_unified.json: every k-ω similarity row conv=False.

NOT CHECKED: sigma.similarity internals; S-A similarity cost; whether BL δ99 stays well below ymax at x_end; Result 52's grouped-log column, which progress.py also reads.
