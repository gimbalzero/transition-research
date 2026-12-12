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
