# Infra task: 2-D channel logs that differ on the CI runner (assignment, 2026-12-12)

Kind: infrastructure (solver robustness and log labelling). No rule, band, scorer, vault or bar changes. Defaults
stay bit-identical except where this file says otherwise, and any default change needs the coordinator's approval
before it is committed.

## Evidence (CI run 48892049463 on f26679a, job verify-logs (2))
1. `validation/turbmom_rans2d_channel.py`, k-ω 2006 rows. Committed log (local machine): 192 cells, y1+ 0.25, 2311
   iterations, C_f 0.005835, final dvel 1.4e-11; 240 cells, y1+ 0.10, 3004 iterations, C_f 0.005902. On CI: 192
   cells reached the 4000-iteration cap with C_f 0.000760 (−87%), dvel 7.3e-3, dturb 5.9e-2; 240 cells reached the
   cap with C_f 0.005190, dvel 1.2e-3. Same code, different rounding path. This is the same family as the fast-solver
   divergence fixed at 30ff024 (explicit SA cb2 source unbounded at large CFL) and the coarse-grid exposure noted then
   for the default solver.
2. `validation/turbmom_rans2d_curv_komega_channel.py`: C_f and the differences agree; only the iteration counts
   (columns "it 2d" and "it curv") differ (1723 vs 1150 etc.). These are solver-path numbers that are not labelled for
   `tools/verify_logs.py` (labels `iters`, `dvel`, `dturb`, see tools/verify_logs.py:15-37 and the fix at 0c005fb).

## Task
A. Diagnose item 1: reproduce the stall locally by perturbing the rounding path (e.g. the initial field scaled by
   1 + 1e-13 N(0,1), several seeds, and BLAS thread counts 1 and 2), find the mechanism (which term, which cells, which
   iteration), and fix the cause in the 2-D k-ω path (src/turbmom/rans2d.py and, if shared, rans2d_curv.py) behind an
   option, or as a default change if the default is unconverged by construction; in the latter case stop and send the
   coordinator the evidence before committing it. A stall that ends at the cap must never produce a value silently:
   the log must report non-convergence in a way the verifier compares.
B. Relabel item 2's iteration columns so that the verifier treats them as solver-path numbers (the word `iters`
   before each count), as done at 0c005fb; regenerate the log.
C. Regenerate `validation/turbmom_rans2d_channel.log` with the fix; show with ≥ 5 perturbed runs that every row
   converges and C_f agrees to verify_logs tolerance across them.
D. Tests: add a test that reproduces the stall mechanism at small size if possible; the full test suite passes; every
   log whose script imports a changed module is replayed by tools/verify_logs.py.
Never skip, loosen or exclude a log or test to make CI green.

## Outcome (infra session, 2026-12-12, branch research/turbmom-infra-rans2d-ci-stall)

**Mechanism.** The two scripts started Anderson mixing (depth 8, on the full state u, v, p, k, omega) at outer
iteration 0, from the uniform initial state (u = 0, k = 1e-4, omega = 1). Far from the fixed point the Anderson
extrapolation proposes negative k and omega: from outer iteration 4, in tens to hundreds of cells (192 cells, seed 1:
up to 528 k entries and 168 omega entries in one proposal, omega down to -1.8e5). `Solver.set_state` clips them to
their floors (1e-20, 1e-12). In the next step omega jumps by up to 13 orders of magnitude in those cells (dturb = 1),
Anderson's history then holds residuals of that size, and the accelerated map is no longer smooth. The iteration
wanders with dturb of order 1 for about 2000 iterations. It converges or not depending on the rounding path: the
unperturbed run here converges at 2311 iterations, as in the old log, while 1e-13 perturbations of the initial state
change the path by iteration 20-30 and stall it. The cause is not the k-omega source terms. Without Anderson the same
map converges monotonically: 192 cells reaches 1e-9 at iteration 4078, identical in two seeds, with the same C_f to
7 digits. The divergence guard (`guard={}`) does detect it: it raised FloatingPointError at iterations 113 and 127.
`rans2d_curv` has the same Anderson code and the same clipping `set_state`, and showed the same stall (below).

**Fix (no source change; solver defaults untouched).** Both scripts now start Anderson at outer iteration 400
(`anderson_start=400`, an existing option of `rans2d.Solver.solve` and `rans2d_curv.Solver.solve`). At iteration 400
the plain residual is about 4e-3. From there no proposal is ever clipped, and every solve converges in 547-1020
(rans2d) and 567-2267 (rans2d_curv) iterations, against 1495-3004 before. Mixing k and omega in log variables (a
prototype, not committed) removed the clipping but not the stall: 2 of 4 runs still reached the cap. So the transient,
not only the clipping, is what Anderson must not see. Both scripts now print 'stop test met' (yes / NO) for every row,
so a capped row changes the line's text and the replay reports it. The curvilinear script also prints the code-vs-code
differences as magnitudes, with a fixed-bounds 'within bounds' check (as validation/turbmom_rans2d_curv_channel.py
does): the sign of the C_f difference at the iteration tolerance flips with the rounding path, and a flipped sign
changed the line layout. Both scripts accept `TURBMOM_PERTURB_SEED=n`, which scales the initial k and omega by
1 + 1e-13 N(0,1).

**Evidence, validation/turbmom_rans2d_channel.py (cap 4000).** Old settings (Anderson from 0), perturbed: k-omega 192
cells capped in 3 of 3 seeds (C_f 0.00497, 0.00404, 0.00482); 240 cells in 1 of 3 (0.00171); 96 cells in 1 of 3
(0.00542); 160 cells converged in 3 of 3. SA converged in 6 of 6 but took 883-3924 iterations. New settings: iteration
count and C_f per row:

| run | SA 96 | SA 192 | kω 96 | kω 192 | kω 160 | kω 240 |
|---|---|---|---|---|---|---|
| committed log | 663, 0.005915 | 650, 0.005899 | 585, 0.005720 | 663, 0.005835 | 623, 0.005897 | 605, 0.005902 |
| seed 1 | 578 | 655 | 575 | 604 | 591 | 607 |
| seed 2 | 645 | 554 | 640 | 657 | 625 | 733 |
| seed 3 | 694 | 655 | 581 | 727 | 628 | 620 |
| seed 4 | 640 | 571 | 625 | 608 | 592 | 572 |
| seed 5 | 674 | 580 | 627 | 633 | 701 | 675 |
| 2 BLAS threads | 663 | 650 | 585 | 663 | 623 | 605 |

Every run met the stop test, and every C_f equals the committed one to the printed 6 digits. Every output, with the
seed line removed, has no line that differs from the committed log under tools/verify_logs.py's comparison. The C_f
values equal those of the old committed log (6 digits), so no result changes.

**Evidence, validation/turbmom_rans2d_curv_komega_channel.py (cap 8000).** Old settings, perturbed: in seed 2 the
first rans2d_curv solve reached the cap (C_f 0.005271, -7.8%), and in seed 3 the first rans2d solve did (C_f 0.005422,
-5.2%). New settings: seeds 1-5 and 2 BLAS threads all met the stop test and the bounds, with no differing line under
the replay's comparison. The C_f columns equal the old log's to 9 digits.

**Tests.** tests/test_rans2d_channel_anderson.py (about 8 s, 2 x 48 cells). It checks that Anderson from iteration 0
proposes non-positive k / omega, and that with anderson_start=400 no proposal is clipped and four perturbed starts all
converge to the same C_f (spread < 1e-6). At this size, Anderson from 0 stalled one of four seeds here (cap 4000,
C_f -6.6%). The test does not assert this, because it depends on the rounding path.

**For the coordinator.** Other callers that start Anderson at 0 on a k-omega or SA state from a uniform initial field
carry the same exposure. A grep of validation/ finds only these two scripts for KOmega2006; the hill and hump scripts
already use anderson_start=100. Changing the default of `solve` (for example, Anderson only after the residual falls
below a threshold) would change every caller's iteration path. It was not done here.
