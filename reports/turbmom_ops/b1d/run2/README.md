# Scored run 2: SST on the wall flows (2026-12-22)

**Published once, 2026-12-22, 18:02 UTC: [scores.md](scores.md); audit by the judge pending.** Rules: [launch2.md](../launch2.md). Launch commit be45a51, wall solver 97c94d4, run id bbc12f685bbb.

- 88 of 88 parts written, about 15:31 to 15:43 UTC, one machine; no failed part, no machine fault, no repeat. Permission file removed after the run.
- The adapter holds no row, reports no failed check solve and no finer-grid label, so there is nothing to rule blind. The curved channel's
  ten rows have no failed or moved finer grid.
- No value was displayed or opened before that. `SHA256SUMS` fixes every file of the run directory as it stood before publication.
- The sink-floor log is read ([ruling](../../judge/b1d_sinkfloor_gate.md)); all of launch2.md's rule 2 is met. `scores.md` was made once, after the commit
  that added the statements below (c30efe4).

## What stands beside SST's score (written before publication)

- Everything under "Beside the number" in [launch2.md](../launch2.md); curved-channel count with and without affected rows: no row is affected.
- SST's sink-flow results depend on a numerical floor on omega (1e-7 U_e/L). From 1e-7 to 1e-3 the answer changes by no more than 0.0001%. At 1e-8 and
  1e-9 Re_θ does not converge, and without a floor SST is unconverged. So the limit of no floor is not shown. Tested at K 2e-6 only, which is not a scored
  row. k-omega converges at every floor. Table: `validation/turbmom_b1d_solver_sinkfloor.log` (branch claude/b1d-solver-1d, ab3ef15).
- An unconverged sink row, if there is one, is "no converged answer, cause open", not simply SST's miss.
