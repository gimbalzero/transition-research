# Brief for an outside reader

For a turbulence researcher asked to look at this project for an hour. Sent by the owner; kept current by the
coordinator.

## What this is

An attempt to find one rule, with one set of constants, for how turbulence carries mean momentum across wall flows,
free shear flows and separated flows, run as a series of frozen, audited tests. It has **not** found one. The best
single rule passes 45% of our benchmark; Spalart-Allmaras and k-ω (2006), in our implementation, pass 26% and 24%.

## What we would like checked

1. **The benchmark** ([coverage.md](coverage.md), [progress_benchmark.json](progress_benchmark.json)): are the rows
   and pass bands reasonable; which standard cases are missing; is equal weighting of families defensible?
2. **The reference-model numbers**: do our Spalart-Allmaras and k-ω results on the standard cases look right?
3. **The negatives** ([requirements.md](requirements.md), last section, and the ledger): which of them are already
   known in the literature, and under what name? Which look wrong?
4. **The goal** ([goal.md](goal.md)): is the tiered claim worded so that a reviewer would accept it? Is an
   impossibility result of the kind described there of interest?
5. Anything that looks like fitting.

## Where to look

| Question | File |
|---|---|
| The number and how it is made | `README.md`, progress block |
| Every result, with its frozen prediction | `reports/turbmom_results/` |
| Every derivation, with exact steps, assumptions and constants separated | `reports/turbmom_derivations.md` |
| What each check actually printed | `validation/*.log`, replayed by `tools/verify_logs.py` |
| Adversarial reviews of each item | `reports/turbmom_ops/judge/` |

## What we know is weak

The benchmark is our own; no human expert has reviewed any of it; all reviews so far are by agents of one model
family; the solvers are our own, checked against reference codes on a few cases only; several classes of flow are
not covered at all (rotation, curvature, roughness, heat transfer, three-dimensional mean flow).
