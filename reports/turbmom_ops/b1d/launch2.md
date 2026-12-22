# Second scored run: SST on the wall flows

Written before any SST row was solved for a score. Source: the judge's [readiness ruling](../judge/b1d_run2_sst_gate.md). [SPEC.md](SPEC.md)
governs; the rules and accepted limits of [launch1.md](launch1.md) hold unless changed here.

## Rules fixed before launch

1. Same solver, row map, runner, adapter, publisher and scorer files as run 1. Scored on the second edition of the limits (117 rows, 112 of them wall
   rows that can run). The solve does not depend on the edition: every step-2 limit stays 0.1%.
2. SST is published **once, alone**, when every wall row has a record or a named machine fault, held rows are ruled blind, failed sink checks are read by hand and
   the sink-floor log has been read by the judge.
3. **Curved channel.** On coarse and fine grids SST's discretised equations have more than one steady state at Re_b 20,000 to 30,000 (the judge followed one case, R 3.5: a second
   state with concave C_f 2.0% lower). Whether the exact equations share this is not known. All ten scored rows are at Re_b 87,000, where every check was clean.
   - No accepted pair: "unconverged", not passed (SPEC). Listed apart as "no converged answer, cause open"; the count is given with and without such rows.
   - Accepted pair but a finer grid failed or moved: SPEC's status stands; the row is named and the count is given without it too.
   - Neither is called simply "SST's miss".
4. Nobody quotes a number from a record or a log before the published file exists.

## Beside the number

- Wall rows only, 112 scored, not blind; the second edition and its fixed text (SPEC section 13).
- Curved channel: the second code did not settle in 3 of 12 sweep cases, and the wording of rule 3.
- Rough pipe: `validation/turbmom_b1d_solver_rpfine.log`. Annulus 0.99: outside the sweep, SST not tried there.
- The sink-floor table (`turbmom_b1d_solver_sinkfloor`).
- S-A and k-ω under the same edition ([run1/scores_edition2.md](run1/scores_edition2.md)); no ranking on small differences.

## Tick list

- [x] Edition 2 merged with the difference check's wording; scorer, adapter and row tests green.
- [x] This page committed before the launch.
- [x] Launch checkout: the commit that adds this page, on its own; nothing is committed there until the run has ended. Tool hashes as in run 1;
      `--wall-root` a checkout of 97c94d4.
- [x] Fresh output directory, `--model sst --wall-only`, one machine and processor class, one thread per process.
- [x] Permission file written last, removed when the run has ended.
- [x] Before publishing: rule 2 ([sink-floor ruling](../judge/b1d_sinkfloor_gate.md); state in [run2](run2/README.md)).
