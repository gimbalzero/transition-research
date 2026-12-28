# Result 106, configuration R1: machine-class reference (nightly run 52283528278, job replay (R1))

**Status (2026-12-28):** done. `validation/turbmom_r106_R1.x86v3-haswell.log` is in; see the note in [nightly_drift.md](nightly_drift.md).

## The four lines
`ratio:wake_jet`, `ratio:round_plane` and the two `spread_at_cap` values all come from two solves: S-A self-similar round
jet and plane wake (`sigma.similarity`). Both end at the cap of 40000 iterations on either machine class.

## Is anything resting on them?
- Result 106 labels the two jets and both ratios NOT CONVERGED (CAP, GRID-y, CYCLE, BRANCH) and counts them as failed.
- `turbmom_r106_verdict.py` reads the committed `.json` files, so a replay of R1 changes no verdict file.
- Result 113 (fix F2) replaced the two jets by marched values and recomputed both ratios from them. Result 116's
  candidate list takes these Result 113 values. `tools/error_size.py` reads them too.

So no verdict, bar or later result takes the cycling values.

## Checks on the reference
- Own run, emulated AVX2 class (`numpy simd X86_V3, openblas Haswell`), pinned packages, one thread per worker, 18 jobs.
- Against the ordinary `.log`: 4 of 951 lines beyond tolerance, the four of the nightly; each equals CI's line exactly.
- Restart from saved jobs: byte-identical log, both with all 18 reused and with 14 reused and 4 solved again.
- Not done: a second full run through `tools/verify_logs.py`. CI's other 947 lines were not printed, so they are known only
  to agree with the ordinary `.log` within tolerance.
- The S-A jet values `S:round_jet` and `S:plane_wake` also move between the classes, but inside the absolute tolerance 0.1.
