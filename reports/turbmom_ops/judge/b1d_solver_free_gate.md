JUDGE REPORT  mode=AUDIT  item=B1D free-shear solver  commit=d1855ca3

**VERDICT: UPHELD WITH LIMITS for S-A and SST. NOT UPHELD for k-omega 2006, on every free-shear flow.**

One-sentence reason: the equations are right, but the k-omega iteration accepts states that do not satisfy them. Two starts, the grid pair, the tolerance test and the finer grids can all agree on such a state.

I solved no scored row with an unmodified model. I used the mixing layer at r = 0.05, 0.3, 0.55 and 0.65. For jets and the plane wake I changed one model constant: limiter C 0.80, 0.92 or 0.95 instead of 0.875, sigma_w2 0.95, or cb1 0.15. I compared nothing with a target.

## FINDINGS

**1. [decides, k-omega] False convergence.**
- **Mechanism.** `Layer.newton` (src/turbmom/b1d_free.py) clips a falling k, w or n~ to 0.2 of its old value. It then measures the change after the clip, relative to the field maximum. A node whose k is being driven to zero therefore looks converged. The residual is stored in `FreeRun.record`, but it is never tested or reported.
- **What it looks like.** At r = 0.3 one front node has k = 2e-32, with neighbours near 1e-13 and 1e-7. The omega residual there is 0.2 (up to 4 in other solves). A true solution has about 1e-11.
- Marching again from the accepted state and then running Newton gives a true root with k at its ambient floor:

| Off-row case, k-omega, limit 0.1% | Status given | Residual accepted | S error, same grid and edge values |
|---|---|---|---|
| plane jet, C 0.92, both starts | turbulent | 4 | **0.47%** (measured on start 1) |
| mixing r = 0.65, both starts | turbulent | 30 | 0.047% (measured on start 1) |
| mixing r = 0.3, start 1 | **unconverged** (step 3) | 2 to 4 before the tight solve | 0.063% |
| plane wake, C 0.92, start 1 | turbulent | 1e-3 | 0.013% |
| plane wake, C 0.80, ambient level 1, start 1 | accepted level | 1 | **13%** below start 2 |

- In the plane-jet case the two starts agree. The ambient change (9.7e-4) just passes, and the next grid moves S by 8e-6. No check in the procedure sees the 0.47% error, which is almost five times the limit.
- The error is small against the bands (13 to 30%). The status, however, is wrong or accidental: r = 0.3 comes out "unconverged" purely from this fault.
- r = 0.55 and 0.65 lie on either side of the scored r = 0.6, and both accept false states on the way.
- The committed row log shows similar signs, which I infer and did not check:
  - plane-wake k-omega changes by 8.0e-2 (start 1) and 1.5e-1 (start 2) at ambient level 1;
  - its starts stop at levels 6 and 4;
  - the k-omega tolerance changes at r = 0, 0.6 and 0.9 are about 1e-11, against about 1e-15 elsewhere.
- The plan's "Departure" removed the local-value measure, which targets exactly this. Its reason was that residuals at r = 0.6 and 0.9 "are small". No log shows them, and at r = 0.55 and 0.65 they are 5 to 40. The page admits it has no local guard, but not that this happens.
- S-A and SST are clean. In 16 SST runs and 11 S-A runs the largest residual was 4e-10.

**2. [limits] Equations: correct.**
- I re-derived the mean and transported equations for jets, small-deficit wakes and mixing layers, and all the S definitions. They match the sheet and both codes.
- k-omega: cross-diffusion (1/8, positive part only), limiter 7/8, limiter absent from the diffusivities, f_beta, and chi = |1/4 U_r^2 (V/r)|/(beta* omega)^3 are all right. SST with F1 = F2 = 0 is right, as is S-A with d = infinity.
- The model forms were checked from my own knowledge. I did not open Wilcox, Menter or TMR.

**3. [limits] The manufactured failures (question 2). None shows a wrong equation or a solver fault.**
- **Partial limiter sets: mostly the test.** The source is averaged with 64 points per cell across a jump, which leaves a first-order error of its own. With 4096 points (2048 for the round jet) and 4 to 6 grids per octave, the worst plane-jet f error is 8.2e-5, 2.6e-5, 7.2e-6, 2.2e-6 (n from 400, 800, 1600, 3200). That is order about 1.75. With 64 points it is 9.8e-5, 4.0e-5, 2.2e-5, 1.1e-5, which is first order. A single pair of grids is also noisy, because the switch falls differently between nodes.
- **High sets: badly conditioned, not faulty.** With the better source every form converges to n of about 3200 and above, except one of four grids on mixing r = 0. (Mixing r = 0.3 was run only to about 2700.) Wake S and k and w fall at roughly second order; f in jets and wakes only at first order. I did not test n = 12800.
- **SST plane wake: the helper is right.** Over many grids it is second order (worst S error 4.1e-5, 1.3e-5, 2.6e-6, 7.8e-7).
- **Size of the error these could hide in S:** at most about 6e-5 at n = 400 to 800 and 5e-6 at n = 3200 (wake sets). The step-2 limit is 1e-3 for every scored row. This does not block scoring.
- **Honesty:** the committed criterion was kept and the failing lines stay marked as failed. The "partial" set was added after the first failures, and the plan says so.

**4. [limits] Round-wake k-omega (question 5): a property of the equations. The helper's explanation is wrong.**
- It fails equally with the stress limiter switched off (C = 1e-6), in both codes at ambient level 0. A cycle in the limited region is therefore not the cause.
- With the cross-diffusion coefficient at 0.3 instead of 0.125 it converges, with or without the limiter.
- Lowering the coefficient, S grows more than fourfold and faster and faster. The branch stops at 0.163, on two grids, and at the same place with the limiter on. The value 0.125 lies beyond that.
- This fits a simple estimate. Without production, k-omega turbulence decays as x^-1.27, while the similarity needs x^-(2(m+1)/(m+2)). The two cross at m = 0.74, and the log shows success at m = 0.5 and failure at 0.75.
- This is strong evidence, not a proof. "Unconverged" is the correct status.

**5. [limits] Procedure against SPEC section 4 (question 3).**
- Starts, edge values, level sequence, domain factor and domain doublings, grid doubling, tolerance test and laminar test are as written.
- The ambient sequence and domain are settled on 400 intervals only, as SPEC allows.
- The committed row run used 2e-4, not the 1e-3 used for scoring. At 1e-3 the path stops at other levels and can give another status. I found no wrong S-A or SST status at 1e-3.
- I found no false "laminar" in about 50 off-row runs. That is a sample, not a proof.

**6. [limits] Two codes (question 4).**
- The 8 not compared are all k-omega: round wake (4); r = 0.15, start 2, j = 3 and 4; r = 0.45, start 2, j = 3 and 4. None is a scored flow. The last four lie next to r = 0 and 0.6.
- **Misstatement:** the page says "first code only" for r = 0.15 and 0.45. At r = 0.15, j = 3, the first code failed too, on the tolerance test. That is the same status as my r = 0.3 failure.
- The second code is independent in method: graded mesh, once-integrated momentum, complex-step Jacobian, and convergence judged on the unclipped local step. It shares the equation sheet and smooths the starting profile. It does not run the SPEC sequence, so the procedure has one code.
- My own comparisons with changed constants, S-A and SST on both jets and the plane wake: largest difference 4.7e-4. On k-omega plane jet at C 0.95 it is 5.9e-4. The 0.1% test is too coarse to catch most of finding 1.

**7. [limits] Finer grids (question 6).** At d1855ca3 the solver does not go on to 3200 and has no labels, although SPEC on main requires both.

**8. [limits] Replay.**
- I replayed `exact`, `mms`, `mms2` and `mms_limiters`: all OK.
- Depending on the pending replays:
  - `spec`: "both starts converge" on the row flows;
  - `compare`: "88 agree", and with it the section 8 second-code condition;
  - `roundwake`: the m sweep;
  - `warm`: "8 of 21 changed".

**9. [minor] Exposure (question 7).**
- All five scored flows were solved with all three models during development.
- An earlier session printed their S to its screen at n = 200. That is disclosed in `solver_verification.md` and mentioned in the plan.
- `solver_verification_free.md` section 7 covers only its own session and does not point there. Its "no S was printed by any script" is not true of the draft code.
- The two logs that solve the row flows print no S. The git-ignored cache files do hold S of the rows.

**10. Difference d1855ca3..9902878f** (read after forming my view)
- It changes no status and no value. The old SPEC log lines are untouched and only label lines are added.
- **It breaks the row runner on main.** `tools/b1d_run_rows.py verification` (mixing_r03, S-A) stops with "the recorded solves do not match the solver's history at 'grid n=1600'". The same command at d1855ca3 completes with SST.
- "No label" on the k-omega rows is not reassurance, because labels do not see false convergence (finding 1).
- Section 1a corrects the r = 0.15 misstatement; the main table and section 5 still carry it. Section 1b's "solver" verdict on the partial sets is not supported (finding 3).

## TABLE

| Flow | S-A | k-omega 2006 | SST |
|---|---|---|---|
| plane jet | may be scored now | not run until change 1 | may be scored now |
| round jet | may be scored now | not run until change 1 | may be scored now |
| plane wake | may be scored now | not run until change 1 | may be scored now |
| mixing r = 0 | may be scored now | not run until change 1 | may be scored now |
| mixing r = 0.6 | may be scored now | not run until change 1 | may be scored now |
| round wake (reported) | now | report "unconverged"; no value | now |
| mixing r = 0.9 (reported) | now | not run until change 1 | now |

- "Now" means the solver's answer is good enough. The run itself also needs change 2.
- If the pending `compare` replay disagrees, the pair concerned goes back to "not run".
- No pair needs "single-code". The second-code evidence for mixing layers is at neighbouring r.

## SMALLEST LIST OF WHAT MUST CHANGE
1. k-omega: no state may count as converged unless it satisfies the discrete equations at every node. Show this off-row at the 0.1% limit (r = 0.3 from both starts, and neighbours of each scored flow), with residuals in the log. Then rerun `spec` and `compare` for k-omega.
2. The solver with finer grids and the row runner must work together, shown on r = 0.3.
3. Correct the page: r = 0.15, the cause of the round-wake failure, the "residuals are small" statement, and the exposure pointer.
4. Finish the replays of `spec` and `compare`.

**MAY CLAIM:** the coded equations are the named models. S-A and SST converge to true discrete solutions from both starts in every off-row case I ran. Where both codes answer, they agree within 0.1%.

**MAY NOT CLAIM:** that k-omega converges from both starts on the row flows; that agreement of starts, grids or labels proves a solution; that the stress limiter causes the round-wake failure; that the round wake is proven to have no k-omega solution; that a pass is a prediction (these are calibration flows).

## NOT CHECKED
- Replays of `spec`, `compare`, `roundwake`, `warm` (the first two solve scored rows) and `mmsfine`.
- Residuals on the actual k-omega rows: not solved, as instructed.
- Round-jet k-omega at C 0.92. At C 0.80, start 1 was clean.
- S-A at r = 0.65, and start 2 at r = 0.55.
- My own second-code runs for S-A and SST on mixing layers.
- Manufactured sets at n = 12800 with the better source.
- Original model papers and TMR.
- Clean-up: my worktree is removed and no repository file changed. I also ran `git worktree prune`, which drops records of worktrees whose directories no longer exist; I did not list them beforehand. My scratch scripts are in /tmp/claude-0/s/755704392552/scratchpad/jwork.
