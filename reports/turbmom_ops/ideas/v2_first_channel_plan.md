# Plan: does the fifth form keep a channel turbulent? (2026-12-24, second version after the gate ruling, nothing solved)

**ON HOLD (owner, 2026-12-24): more paper tests first. No run is started.** See [v2_weak_shear.md](v2_weak_shear.md).

> **Judge, second version: coarse run ALLOW WITH CONDITIONS, follow-ups ALLOW WITH CONDITIONS** ([report](../judge/version2_first_channel_gate_2.md)). Its two deciding points are fixed below (outcome table, `COUNTS` computed by the runner). No permission to start: the owner decides.
> **Judge, first version: DON'T ALLOW** ([report](../judge/version2_first_channel_gate.md)). The terms are coded right; the marching, "died", two planned runs and the friction line were not good enough. This version answers that. **No run is allowed yet:** it needs a new ruling, and the owner's rule "equation first, from first principles" is not met as worded, so a run of many hours is the owner's decision.

Equation: [fifth form](v2_equation_5.md), judged sound with limits as a stated, unsolved equation. Every 1-D row depends on this question, so it comes before pipes, spin or cost.

**Flow.** Plane channel, smooth walls, Re_tau 150. Not a benchmark row (row guard: nearest channel row 19.5% off). Its answer is published and known here: it can refute, it is not blind and never evidence of success.

**Order. Each step has to pass before the next.**
1. Code against exact facts (below).
2. *Coarse:* 24 x 24 waves (up to +-11), 28 wall-normal modes on 48 points, 16 values of s, box 2 pi x pi half gaps, step 0.02. Starts strong-1, developed, strong-2, weak-1.
3. *Step:* the coarse end state continued with 0.01 for 3 units.  *Finer:* 32 x 32, 40 modes, 24 values of s.  *Wider:* size `wide`, box twice as long and wide, same spacing.

**Start.** Units: half gap and friction velocity. Laminar profile plus random smooth solenoidal motion of kinetic energy 0.1 (weak-1) or 10 (strong-1, strong-2: two shapes); and a made-up blunt profile, 16(1 − y^8), with energy 4 (developed). All fixed in `tools/v2_plane_run.py`. Order: strong-1, developed, strong-2, weak-1. weak-1 may die without counting as a failure: a channel at this Re_tau is stable to weak disturbances.

**End of a run,** decided by the runner: *steady*: over the last 3 units (h/u_tau) bulk velocity varies by less than 0.2% and energy by less than 0.5%, after t = 6. *Died*: for 5 units the turbulent stress carries less than 1% of the total stress and the energy falls all the time, after t = 6. *Negative energy*: below -1e-8 of the largest. *Grew*: energy above 1e4. *Time over*: t = 30. *Continued*: only for the continuation with step 0.01, after its 3 units.

**A run counts** if, over its last 3 units, the largest distance of h from its own equation is below 1%, and the sum of the energy-budget misses is below 1% of the work of the driving. The runner computes both and prints `COUNTS: yes` or `no`, and the same two numbers for the whole run.

**Outcomes, fixed now. Two stages; in each, the first line that fits counts.**

*Stage A: strong-1, strong-2 and developed at the coarse size, step 0.02*
| Outcome | Meaning |
|---|---|
| A run ends by negative energy or growth, or doesn't count | nothing about the equation; numerics first |
| A run ends by time over | no answer |
| Some die, others are steady | more than one state; reported, no friction quoted. Stop |
| All three die | nothing about the equation yet: stage B1 |
| All three are steady | stage B2 |

*Stage B1, after three deaths: strong-1 from its start, finer, wider (`wide`, `--box 2`), and coarse with step 0.01*
| Outcome | Meaning |
|---|---|
| Any doesn't count, grows, goes negative or ends by time over | no answer |
| Any is steady | resolution, box or step decides life or death: no answer about the equation |
| All die | the fifth form, with its listed choices, doesn't sustain a channel at Re_tau 150 from these starts. "Fading = change of size" goes to someone else for judgement. h distance and budget misses of the whole runs, early phase included, are reported for both steps: a large step loses too much energy early |

*Stage B2, after three steady states: strong-1's state continued with step 0.01 (`--continue-from`), and strong-1 finer and wider*
| Outcome | Meaning |
|---|---|
| Any doesn't count, grows, goes negative or ends by time over (the continuation ends as *continued*) | no answer |
| Finer or wider dies | no answer |
| Bulk velocities, the three of stage A included, differ by more than 1% | unconverged, no number quoted |
| All agree | alive at one Re_tau. Friction is reported beside the published value and its spread, about 3%. No ranking against version 1 |

One step of each follow-up size is timed before it is started.

weak-1 may die without counting as a failure: a channel at this Re_tau is stable to weak disturbances.

**End of a run,** decided by the runner: *steady*: over the last 3 units (h/u_tau) bulk velocity varies by less than 0.2% and energy by less than 0.5%, after t = 6. *Died*: for 5 units the turbulent stress carries less than 1% of the total stress and the energy falls all the time, after t = 6. *Negative energy*: below -1e-8 of the largest. *Grew*: energy above 1e4. *Time over*: t = 30. *Continued*: only for the continuation with step 0.01, after its 3 units.

**A run counts only if** h is within 1% of its own equation and the energy budget closes within 1% of the driving over its last 3 units (both printed every step).

**Outcomes, fixed now, read from the top; the first that fits counts**
| Outcome | Meaning |
|---|---|
| Any run ends by negative energy or growth, or doesn't count | nothing about the equation; numerics first |
| Any of strong-1, strong-2, developed ends by time over | no answer |
| All three die at the coarse size | nothing about the equation yet; strong-1 is run finer, wider and with step 0.01 |
| They die there too | the fifth form, with its listed choices, doesn't sustain a channel at Re_tau 150 from these starts. "Fading = change of size" goes to someone else for judgement |
| Coarse, finer, wider or the smaller step disagree on life or death | no answer |
| Some starts die, others live | more than one state; reported, no friction quoted |
| All live, but bulk velocities differ by more than 1% between starts, sizes, boxes or steps | unconverged, no number quoted |
| All live and agree | alive at one Re_tau. Friction is reported beside the published value and its spread. No ranking against version 1: its 2.9% is at equal bulk velocity and within the spread of sources |

weak-1 may die without counting: laminar flow is stable to weak disturbances here.

Nothing in the equation, the choices or this table changes after the first solution is seen. No constant is touched in any outcome.

**Step 1, state.** Code `src/turbmom/v2_plane.py`; checks `validation/turbmom_v2_plane_checks` and `_checks2`, demands written first. Hold: decay of Stokes modes; exchange, damping and fading rate against plain sums over all triads; weight of the exchange against the true Navier-Stokes term on sampled Gaussian fields (14 waves within 1 standard error; half and double weight rejected); energy conserved; h Hermitian, non-negative; streaks passive, with a control that fails as it must; carrying; turning by 90 degrees; no negative energy after 100 steps; energy budget and time step at first order or better; mirror symmetry and single precision change nothing that matters.
 Missed once: the energy budget with steps of 0.001 to 0.004 (1 to 2%); it holds with finer steps, same demand. 12 values of s were too few, so 16 and 24.
 **New marching after the ruling** (`_checks3`): D and Q held over a step and solved exactly, predictor and corrector, h averaged with its last value. Without driving, energy never rises with step 0.02 at Re_tau 100 and 300, and is within 0.2% of step 0.005; second order. **Missed:** h to 0.1% in 10 repeats from 0 or 30 times the answer (0.1% and 0.5%); it does reach the same answer within 0.2%, and runs begin with up to 30 repeats.
 Replaced: "two waves against direct sampling of the random equation" by the sampling test above, which checks the weight but not the averaging over infinitely many copies.
**Left out:** stirring into the plane-average wave (0, 0) in h, and fluctuations of the plane average. R is taken mirror symmetric in y, as a plain channel's averages are.

**Changed after the second ruling, so the judge looks once more before a start:** within a step, h is now repeated until it fits its own equation to 1% (at most 8 times). Reason: in tiny dying cases h lagged by 5 to 20%, so a death could never have counted. Now below 1% in the three tiny cases tried.
 Seen on the way, on 14 waves at Re_tau 80, from the weak start: energy grew from 0.1 to about 70 in 1.5 units. Not evidence of anything: far too few waves, no convergence.

**Cost.** Two evaluations (more while the state changes fast) of 35 s per step of 0.02, so about an hour per time unit at the coarse size: half a day or more per start, longer for a dying one, several days for the whole table on one machine; finer and wider several times more. Estimate from the timed exchange; full steps not timed at this size.

**Before step 2:** a judge rules on this plan and the code. The runner refuses to start without the coordinator's permission file, written after that ruling.
