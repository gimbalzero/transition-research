# Plan: does the fifth form keep a channel turbulent? (2026-12-24, for the judge, nothing solved)

Equation: [fifth form](v2_equation_5.md), judged sound with limits as a stated, unsolved equation. Every 1-D row depends on this question, so it comes before pipes, spin or cost.

**Flow.** Plane channel, smooth walls, Re_tau 150. Not a benchmark row (row guard: nearest channel row 19.5% off). Its answer is published and known here: it can refute, it is not blind and never evidence of success.

**Order. Each step has to pass before the next.**
1. *Code against exact facts, about a minute each:* the exchange conserves energy between walls to round-off; no negative energy after 100 steps from random states; h Hermitian and non-negative; streaks, carrying and turning as on the page; linear part alone against known decay of Stokes modes; two waves against direct sampling of the random equation.
2. *Coarse run:* 32 heights, 24 x 24 waves, box 2 pi x pi half heights, 16 values of s.
3. *Finer run:* 48 heights, 32 x 32 waves, 24 values of s, same box. Then a box twice as large at the coarse spacing.

**Start.** Units: half gap and friction velocity. Laminar profile plus random smooth solenoidal motion of kinetic energy 0.1 (weak-1) or 10 (strong-1, strong-2: two shapes); and a made-up blunt profile, 16(1 − y^8), with energy 4 (developed). All fixed in `tools/v2_plane_run.py`. Order: strong-1, developed, strong-2, weak-1. weak-1 may die without counting as a failure: a channel at this Re_tau is stable to weak disturbances.

**Steady** = over the last 3 time units (h/u_tau), bulk velocity and energy each vary by less than 0.5%, after t = 6. Longest run t = 30. **Died** = energy below 1e-6. Step 0.02; the final state is continued with 0.01 for 3 units and must move by less than 1%.

**Outcomes, fixed now**
| Outcome | Meaning |
|---|---|
| Turbulence dies from strong-1, strong-2 and developed | the fifth form fails. The core (fading = change of size) goes to someone else for judgement |
| It grows without limit, or energies go negative | code or form at fault; steps in 1 decide which |
| End state depends on the start by more than 2% in bulk velocity | no answer yet; reported as such |
| Two resolutions differ by more than 2% | unconverged; no number quoted |
| Friction off by more than version 1's 2.9% at this Re_tau | alive, but worse than version 1 here; the fading rate is not adjusted |
| Within that | alive; next is a flow nobody here has compared, chosen by the judge |

Nothing in the equation, the choices or this table changes after the first solution is seen. No constant is touched in any outcome.

**Step 1, state.** Code `src/turbmom/v2_plane.py`; checks `validation/turbmom_v2_plane_checks` and `_checks2`, demands written first. Hold: decay of Stokes modes; exchange, damping and fading rate against plain sums over all triads; weight of the exchange against the true Navier-Stokes term on sampled Gaussian fields (14 waves within 1 standard error; half and double weight rejected); energy conserved; h Hermitian, non-negative; streaks passive, with a control that fails as it must; carrying; turning by 90 degrees; no negative energy after 100 steps; energy budget and time step at first order or better; mirror symmetry and single precision change nothing that matters.
 Missed once: the energy budget with steps of 0.001 to 0.004 (1 to 2%); the state was too fast for them; it holds with finer steps, same demand. 12 values of s were too few, so 16 and 24.
 Replaced: "two waves against direct sampling of the random equation" by the sampling test above, which checks the weight but not the averaging over infinitely many copies.
**Left out:** stirring into the plane-average wave (0, 0) in h, and fluctuations of the plane average. R is taken mirror symmetric in y, as a plain channel's averages are.

**Cost, measured:** 2.2 s per value of s at the coarse size, 35 s per step, so about 6 hours for 12 time units; the finer run is estimated at 3 to 5 times more per step (not timed). Saves every 20 minutes, resume bit-identical (`--resume-test`).

**Before step 2:** a judge rules on this plan and the code. The runner refuses to start without the coordinator's permission file, written after that ruling.
