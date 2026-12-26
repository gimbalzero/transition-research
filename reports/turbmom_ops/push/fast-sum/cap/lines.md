# Lines for a cheaper cap (Fitzwilliam, 2026-12-26; pushed before any number of a new method)
The map is not touched: M is the least of tr(S M) + tr(R M^-1) over 0 < M <= 1 (`pieces/exact_motion/walls.md`, section 2). Only the way to find it.
Seen beforehand: the bench's solver takes 45 ms (median), 121 ms (mean), 723 ms (worst) on 93 maps of a made-up state in the bench's basis (39 unknowns a block, border 1e-6, 19 to 30 motions kept, 1 to 16 cut); nearly all of it in some 1200 inner steps per map.

| # | Test, on maps the method wasn't built on | Holds | Fails |
|---|---|---|---|
| K1 | Certified, at the bench's tolerance (lowest eigenvalue of R - MSM and price times room, both 1e-3 of the border), checked by code that shares nothing with the solver | all | under 99% |
| K2 | Same map as the bench's solver, where that one is certified: energy of the survivors and M applied to R, relative | <= 1e-4 | > 1e-2 |
| K3 | Mean time per map, one core, same matrices | at least 3 times less | less than 1.5 times |
| K4 | Worst map against the mean | reported | - |
| K5 | Border 1e-8, and made-up random averages (hard case) | reported: certified share, time | - |
| C | *Control:* the solver stopped after 2 steps must not be certified | - | if it is, K1 tests nothing |
Fresh maps: other waves, ages, strengths and mean flows than those used while building.

**Then ten evaluations of form 1c** in the bench at Re_tau 180 on the advised net, a made-up state, times and errors only; the row guard is asked before and after.
