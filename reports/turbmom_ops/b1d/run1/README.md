# Scored run 1: S-A and k-ω 2006 on the wall flows (2026-12-22)

**Judge's audit: upheld with limits** ([report](../../judge/b1d_run1_audit.md)); 22 rows re-solved, identical. Still open before it counts as
audited: the Corenflos target (below). The accidental run agrees with this one exactly in all 24 finished parts (1080 numbers, 0 differences;
[report](../../judge/b1d_accidental_comparison.md)); that is the same code, so no independent check. Quote [scores.md](scores.md) together with this page.

**Second edition of the limits (2026-12-22):** the same answers scored again, side by side, in [scores_edition2.md](scores_edition2.md).

## State with the scores

- **Count and what it means.** S-A 22 of 114, k-ω 20 of 114. Median error 6.2% and 9.4% (2.4% and 6.7% without rotation and curvature). 82 of the 114
  limits are chosen floors, mostly 0.5 to 2%, not measured uncertainties; many rows are pairs from one solution. The counts do not rank the two models, and several verdicts sit on
  the edge of the limit.
- **Not every miss is the model's.** The Corenflos Couette-type target (Re_tau 114.84 on both walls, 1% floor) lies 20% below what the benchmark's own Couette rows give
  at that Reynolds number (about 144): no rule can pass both. Under examination from the source; no count above depends on it.
- **Pipe.** The simulations lie 2.2 to 2.6% below Prandtl's friction law and the first three Superpipe rows 0.6 to 1.8% above it. S-A fails all
  six of the first and passes all six of the second.
- **Rotation.** With walls at rest neither model feels rotation; the misses there are expected.
- **k-ω on rough walls** also misses inside its stated range (-11% at r/k 252, k_s+ about 100).
- **Solver evidence.** Rough pipe k-ω near r/k 15: compared in `turbmom_b1d_solver_rpfine.log`, not in the sweep. Annulus 0.99: just outside the
  sweep, checked by the judge off-row. Rotating flows: one rotation rate per flow in the sweep.
- **Missing though SPEC says printed:** profile errors, and results with rotation and curvature corrections ("none given" in the tables).


- Run 34559957053a, 13:12 to 13:22 UTC, 176 parts, all written; no held row, no failed check solve, no machine fault.
- Launch commit f093d80 (main, row runner 3527e1b, wall solver 97c94d4); one machine, one processor class; permission file removed after
  the run. Rules, tick list and limits: [launch1.md](../launch1.md).
- By hand before publishing: official records exist for the four parts the accident left unended; no sink record has a failed check.
- Disclosed: a summary of the adapter's output printed grid values of annulus records (inner wall, radius ratios 0.0244 to 0.5, both models) to the coordinator just before the one publish call. The
  answers were already written and nothing was changed after it.
- Files: `records/`, `runs.jsonl`, `logs/` (shard logs), `answers.json` with its notes, `scores.md`; the publish call is in `../publishes.jsonl`.

**Solver check, 2026-12-22** ([ruling](../../judge/b1d_solver_check_runs12.md)): every part was solved again and matched its record bit for bit, and no accepted solve is
falsely converged; no status or score changes. Two things to say with the scores: six rows (five CPQS, Corenflos intermediate) were started with the scored wall's
friction velocity on both walls, where SPEC section 4 asks for each wall's own (own-wall starts: same statuses, at most 0.029 of the grid limit apart); and the eight
accepted sink-flow solves at K 1.5e-6 (k-ω, SST) exceeded the residual criterion set beforehand, at free-stream nodes, without effect on the value.

**Valid states, 2026-12-23** ([ruling](../../judge/b1d_kw_sink_omega_sign.md)): scores upheld. On an emulated AVX2 machine, one start of k-ω at K = 2.75e-6 gave states
with an invalid ω that the solver called converged; the published values come from valid states, and both rows fail either way. Injection/suction was left out of
the scan, and S-A, which has no ω, was not scanned.
