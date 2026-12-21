# Parked: the 2-D and 3-D benchmark work

Parked on 2026-12-21 by the owner's decision: 1-D first, then 2-D, then 3-D, then cross-validation across dimensions.
Nothing here can change a 1-D score.

## Order when it resumes
1. **2-D set.** (a) The 1-D flows as 2-D slabs, to show the 2-D codes reproduce the 1-D answers. (b) NASA TMR cases.
   (c) Marched layers: zero- and adverse-pressure-gradient boundary layers, wall jet, jet in co-flow. (d) Separated flows.
2. **3-D set.** (a) The same flows extruded or as wedges. (b) 3-D mean flows: duct, 3-D bump.
3. **Cross-validation across dimensions.** Each flow that is 1-D on average is run in 1-D, 2-D and 3-D with one closure;
   the three answers agree within a tolerance fixed beforehand. A disagreement is a solver finding, not a 1-D fail.

## Where the work is
| Work | Branch or place | State |
|---|---|---|
| SU2 slabs and 3-D checks, S-A / k-ω / SST on F1, F2, F6 | `claude/b1d-su2-f1f2f6` (a0a6629) | all 165 units run, handed over; its supersonic scores used the old, wrong targets; k-ω and SST not settled on the mesh; the supersonic 3-D runs seen were 5-18% below 2-D and look unconverged |
| SU2 patches: Coriolis, transpiration wall | `claude/b1d-su2-patches` (829d47f) | done; main check script not yet replayed by the coordinator |
| SU2 setups: rotating pipe, curved channel, sink flow | `claude/b1d-su2-setups` (c15a87c) | stopped at the start; no setup ready, no patch written; handover on the branch |
| CFL3D, second code | `reports/turbmom_ops/cfl3d/` | flat plate and laminar channel verified |
| CFL3D turbulent channel | `cfl3d_channel_unreviewed/` | stopped part-way, scripts only, unreviewed; no number may be quoted |
| SU2 wall rows (v8) | `claude/v8-su2-wall-rows` (32491c5) | paused; restart note on the branch |
| 2-D bump, 3-D bump, duct | `claude/3d-baselines` (b8c6637) | paused; bump not converged |
| Solver verification suite | RESTART.md | queued |
