# v8 SU2 wall rows: plan amendment 1 (coordinator, owner decision 2026-12-21)

Applies to `reports/turbmom_ops/v8/plan.md` on `claude/v8-su2-wall-rows`. Written after `kw06_zpg_2d_G1` was
committed NOT CONVERGED at its 30000-iteration cap (cbb29af), and before any rerun.

The owner allowed one rerun of this row. That is the whole change.

1. **Row:** `kw06_zpg_2d` (SU2 k-ω 2006, zero-pressure-gradient plate, 2-D), no other row.
2. **Cap:** 60000 iterations for G1 and for G2. This is the same as the cap of the parallel rows (deviation 7).
3. **Nothing else changes:** the grid, inflow, CFL, chunking and stop test (deviation 9: S2 on the whole C_f(x) curve,
   max relative change < 1e-7 over a chunk, with the domain reaching past Re_θ 4061).
4. **Start:** G1 continues from its own 30000-iteration restart if it was kept, otherwise it starts again from the
   plan's start. Chunked runs with the restart kept are the same run, so either way it is one run to a 60000 cap.
   The helper records which start was used.
5. **G2** runs only if G1 meets the stop test, and starts from the converged G1 field (deviation 10).
6. **One attempt.** If G1 or G2 reaches 60000 without meeting the stop test, the row is marked `*`, its number is not
   used, and it is reported as unconverged (a negative result). There is no further retry and no change of numerics.
7. **Order:** this runs after the batch that is now running.
