# Parked: the 2-D and 3-D benchmark work

Parked on 2026-12-21 by the owner's decision: 1-D first, then 2-D, then 3-D, then cross-validation across dimensions.
Nothing here can change a 1-D score.

## Before anything starts: the same setup as 1-D (owner, 2026-12-21)
No 2-D work starts, and later no 3-D work, until that dimension has the same setup as 1-D, built in this order. No model
is scored in it before step 6. The 1-D version of each step is the pattern to copy.

| Step | What must exist | The 1-D pattern |
|---|---|---|
| 1. One governing page | flows, scored number, statuses, pass rule, score, reference models, what "checked off" means; it stands alone, so no other dimension can change a score in it | [`b1d/SPEC.md`](../b1d/SPEC.md) |
| 2. Rows with checked targets | every target traced to its primary source and checked by a second route where the data allow; row files rebuilt by a script | `b1d/rows.json`, `tools/b1d_rows.py`, `validation/turbmom_b1d_targets.py` |
| 3. Error limits from the sources | the largest of the source's own uncertainty, independent sources, and the source against itself; a floor only when neither of the first two exists | `tools/b1d_bands.py`, [`b1d/bands.md`](../b1d/bands.md) |
| 4. Judged and frozen | the judge passes page, rows and limits; later changes need the owner, are listed on the page and are judged again | SPEC sections 11 to 13, `judge/b1d_*` |
| 5. Verified solver and frozen scoring script | solver tolerances committed before the first run; exact and manufactured solutions; an independent second code, compared over a sweep of conditions ([`lessons.md`](../lessons.md), "Finding solver bugs"); the judge's audit. The scoring script is tested on made-up answers and frozen before real ones exist | SPEC section 8, `b1d/solver_verification_plan.md`, [`b1d/scoring.md`](../b1d/scoring.md) |
| 6. Standard models first | S-A, k-ω 2006 and SST are scored; our rule only on the owner's go, with its constants frozen | SPEC sections 7 and 9 |

What differs by dimension: SU2 is the solver of record and CFL3D the second code, convergence is shown on meshes, and the
rule's tensor form must reproduce its 1-D answers (R11). The parked results below were made before this setup existed: they
are starting material, not scores.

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

## The very last step: the Closure Challenge (owner, 2027-01-02)
After 1-D, 2-D and 3-D are solved and checked, the finished rule enters the public [Closure Challenge](https://github.com/rmcconke/ml-turbulence-benchmark) (arXiv 2603.28884): four periodic hills, three
ducts, the NASA hump; score = mean relative velocity error. Until then nobody opens its test-case data, or uses those exact cases to build, choose or check a rule: when the 2-D and 3-D setups are written, their flows are
compared with this list first. Entering means contact outside: the owner is asked before anything is sent. No prize is mentioned on its pages (looked up 2027-01-02).
**Already seen:** measurements and a simulation of the NASA hump have been in this repository (`data/hump_*`) since before this decision, so we are not blind on that case, and any entry says so. What we hold on the hills and ducts
is to be listed before the 2-D setup starts.
