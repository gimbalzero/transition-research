# Result 106, configuration R1: machine-class reference (nightly run 52283528278, job replay (R1))

**Status (2026-12-28 17:36 UTC):** 2 of 18 jobs finished and saved (emulated AVX2, 4 workers); expected end a few hours from 17:03; nothing odd.

## The four lines
`ratio:wake_jet`, `ratio:round_plane` and the two `spread_at_cap` values all come from two solves: S-A self-similar round
jet and plane wake (`sigma.similarity`). Both end at the cap of 40000 iterations on either machine class.

## Is anything resting on them?
- Result 106 labels the two jets and both ratios NOT CONVERGED (CAP, GRID-y, CYCLE, BRANCH) and counts them as failed.
- `turbmom_r106_verdict.py` reads the committed `.json` files, so a replay of R1 changes no verdict file.
- Result 113 (fix F2) replaced the two jets by marched values and recomputed both ratios from them. Result 116's
  candidate list takes these Result 113 values. `tools/error_size.py` reads them too.

So no verdict, bar or later result takes the cycling values.
