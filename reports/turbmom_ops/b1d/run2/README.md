# Scored run 2: SST on the wall flows (2026-12-22)

**Published once, 2026-12-22, 18:02 UTC: [scores.md](scores.md); [audit](../../judge/b1d_run2_audit.md): upheld with limits.** Rules: [launch2.md](../launch2.md). Launch commit be45a51, wall solver 97c94d4, run id bbc12f685bbb.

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

## Read this with scores.md (judge's audit; the file itself is not republished)

- **Outdated text in `scores.md`:** it prints 69 of 108 floor limits and 25 unchecked centres. Edition 2 has **67 of 106 and 20**. It also calls S-A and
  k-omega "not finished": they are published in [run 1](../run1/scores_edition2.md).
- **Rough walls: the misses belong to this form of SST, not to SST as such.** The rows use Wilcox's roughness condition without the F3 term that keeps SST's
  limiter off near a rough wall (Hellsten; from the judge's memory, source not read). Off the rows F3 removes most of the excess. A few verdicts could change,
  probably the two rough-channel rows. The score stands for the frozen form.
- Smooth channel: SST itself. The judge's own solver agrees within 0.03%, and the limiter is not the cause of the low bulk velocity. Supersonic: SST as
  specified, agreed within 0.06%.
- `SHA256SUMS` was made in the run directory: the records and logs are listed under `m1/`, here they lie one level up. `start.txt`, lock and pid files are
  not committed.
- **May be said:** "SST (1994, vorticity production, Wilcox's roughness condition without F3) passes 18 of 112 wall-bounded 1-D rows, not blind; 67 of the 106
  non-transitional limits are chosen floors." None of the three standard models passes a rotation or curvature row; 65 rows are passed by none, 6 by all.
- **May not be said:** an overall ranking (SST passes fewest, yet its median error of 8.3% is below k-omega's 9.0%; S-A 5.8%); "SST fails on rough walls"
  without naming the form; any final headline.

**Solver check, 2026-12-22** ([ruling](../../judge/b1d_solver_check_runs12.md)): every part was solved again and matched its record bit for bit, and no accepted solve is
falsely converged; no status or score changes. Two things to say with the scores: six rows (five CPQS, Corenflos intermediate) were started with the scored wall's
friction velocity on both walls, where SPEC section 4 asks for each wall's own (own-wall starts: same statuses, at most 0.029 of the grid limit apart); and the eight
accepted sink-flow solves at K 1.5e-6 (k-ω, SST) exceeded the residual criterion set beforehand, at free-stream nodes, without effect on the value.
