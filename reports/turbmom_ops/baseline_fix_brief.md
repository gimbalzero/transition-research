# Baseline fixes and re-scoring: work order (coordinator, 2026-12-15)

Owner instruction of 2026-12-15: fix what the baseline verification found
([baseline_verification.md](baseline_verification.md) sections 4.2 and 5), then re-score. This is claim-lane work: it
changes numbers on the scoreboard, so it is Result 113 with a reservation frozen before any re-scored number is seen.

## Facts already established (coordinator checks, this commit)

- The principle's flat-plate rows (path `r52`, `bl.march` with closure `stress_length`) are step-converged: errors at
  the nine Re_theta stations change by at most 0.02 percentage points between `zpg_dx` 0.02, 0.01 and 0.005. The
  S-A step error is specific to `bl.march(closure="sa")`.
- Not yet checked: the K-series (`klbl.march`) rows, the principle's and K2B's pressure-gradient rows, and every
  marched free-shear row of our own rules (wake, wall jet, mixing layers) for the same defects (step dependence, stop
  before self-similarity, freestream setting, stop-test flag).

## What Result 113 must do

1. **Reservation first** (`reports/turbmom_results/R113.md`, pushed and acknowledged by the coordinator before any
   re-scored cell is computed): each fix as a scorecard option with the default unchanged; the convergence criterion
   that every re-scored cell must meet (two resolutions within 2%, R106 conventions); the rule for a cell that still
   does not converge (it stays unscored-failed and is listed, never estimated).
2. **Fixes, behind options, for the reference models** (numbering of section 4.2):
   1. S-A boundary-layer step: converged step or Richardson in the step, for the ZPG, high-Re and APG rows.
   2. S-A round jet and plane wake: a converged path (physical-coordinate march, or a damped outer iteration).
   3. Mixing layers, both models: a similarity solver, or leave the cells flagged as "recipe not converged" if no
      converged path is reached. Do not report a non-converged value as the model's.
   4. k-ω marched wake: freestream ω small enough that the rate is independent of it (show the independence).
   5. `sigma.similarity` stop test for closure `komega`: a test on S, as an option.
   6. k-ω round jet −2.5%: trace if cheap (limiter strain, χ_ω form); otherwise leave and state.
3. **The same audit on our own rules, with the same strictness.** For every scored model on the board (principle,
   K2B and the other listed rows): step and stop checks on each marched row, the stop-test flag on each similarity
   row, the freestream setting on each row that has one. A defect found there is fixed and re-scored by the same
   rule. No fix is applied to the reference models that is withheld from ours, or the reverse.
4. **Re-score every column** with the fixes on, by the audited-reading convention of Result 109, and give the table
   old score, new score, and the cells that moved, per model. Regenerate `scoreboard.md` only through `lines.json`.
5. Committed logs that `tools/verify_logs.py` reproduces; defaults bit-identical with the options off (show it).

The coordinator runs the judge (GATE on the reservation, AUDIT on the result) and merges. Sources: lawful copies only.
