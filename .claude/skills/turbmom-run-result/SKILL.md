---
name: turbmom-run-result
description: How a turbmom research session produces Result NN - commit the rule before solving, solve with convergence shown, stop at the decisive answer, verify, write up and report. Use whenever your task is to test a rule or an assumption and write RNN.md.
---
# Producing Result NN

Read `AGENTS.md`, `reports/turbmom_ops/lessons.md`, the reservation, and the results and code your task names. Set up with
`turbmom-env-setup`.

**Which kind of run?** A **law test** cites a derivation (DNN) that the judge rated SOUND and uses that derivation's
number, not a re-tuned one. An **assumption test** names one ledger assumption and claims nothing about a law.

**Which benchmark?** 1-D rows: `reports/turbmom_ops/b1d/SPEC.md`, which fixes the solver, grids and bands. Our own rules
are scored on it only after the three standard models, one judged and frozen version at a time (SPEC section 9). The in-house scorecard below is the older v7 reading.

1. **Search first.** Grep the results, derivations, ledger and `data/*/README*` for the quantity you will predict. If a committed file settles it, it is a reading, not a test.
   Write the words and the hits in RNN.md. **Then commit the rule before any held-out solve.** In `reports/turbmom_results/RNN.md`: the rule with every symbol
   defined; each constant and what fixed it; the one decisive criterion with its bands and their source; the expected
   outcome per row; the rows that are not blind, and what you have already seen; the grids. Push, then tell the
   coordinator.
2. **Code.** New ingredients are options, with a test that the option-off path is bit-identical. Reuse
   `src/turbmom/{unify,sigma,bl,walljet,scorecard}.py`.
3. **Solve** in `validation/turbmom_<topic>.py`, which writes everything it reports to a `.log`. Show two resolutions
   within 2% for every number (1-D rows: the tighter limit in SPEC.md), and log the range of the last iterates of a solve that does not converge. Mixing layers:
   n 2401/4801 with Richardson. Adverse-gradient march: dx 0.0025. Commit logs as they appear.
4. **Stop at the decisive answer**, once that number is converged. After a failure, start no further runs: write it up
   (a version scored on B1D still gets every row). After a pass,
   run the full score and the held-out checks:
   - `src/turbmom/heldout.py`: `heldout.run(model, row_cache=False)`; print `out["lines"]` into the log.
   - `src/turbmom/scorecard.py`: `score(model, "full")`, plus `mode="full_mlconv"` and `SC.unconverged(res)`. Usage:
     `reports/turbmom_results/scorecard.md`. For the v7 bar, set `apg_clip` on.
   - Caches (`row_cache=True`, fast mode) are for screening. Published numbers come from a fresh run.
5. **Verify.** `python tools/verify_logs.py --jobs 3 validation/<your scripts>` and `python -m pytest -q` both pass.
   Commit before verifying.
6. **Write up** in RNN.md: question, data, rule as committed, results including every failed row, the standard models on
   the same rows, verdict per criterion. After a failure add "Assumption that broke:" with the evidence. Put
   `Index line:` and, if the synthesis changes, `Findings bullet:` at the top; the coordinator files both. End with
   what went wrong in the process and what was not checked.
7. **Report** the verdict, key numbers, verification status and commit. Push to your own branch, never to main.

Do not end your turn with a job running unless a background watch will wake you. Message the coordinator when the rule is
committed, when the decisive test fails, when blocked, and when done.
