# Plan: does the fifth form keep a channel turbulent? (2026-12-24, DRAFT, not judged, nothing solved)

Equation: [fifth form](v2_equation_5.md), judged sound with limits as a stated, unsolved equation. Every 1-D row depends on this question, so it comes before pipes, spin or cost.

**Flow.** Plane channel, smooth walls, Re_tau 150. Not a benchmark row (row guard: nearest channel row 19.5% off). Its answer is published and known here: it can refute, it is not blind and never evidence of success.

**Order. Each step has to pass before the next.**
1. *Code against exact facts, about a minute each:* the exchange conserves energy between walls to round-off; no negative energy after 100 steps from random states; h Hermitian and non-negative; streaks, carrying and turning as on the page; linear part alone against known decay of Stokes modes; two waves against direct sampling of the random equation.
2. *Coarse run:* 32 heights, 24 x 24 waves, box 2 pi x pi half heights, 16 values of s.
3. *Finer run:* 48 heights, 32 x 32 waves, 24 values of s, same box. Then a box twice as large at the coarse spacing.

**Start.** Laminar profile plus random solenoidal motion, kinetic energy 1 and 10 times u_tau^2, two random shapes; and one start from a made-up turbulent-like profile. All must end in the same state.

**Outcomes, fixed now**
| Outcome | Meaning |
|---|---|
| Turbulence dies from every start | the fifth form fails. The core (fading = change of size) goes to someone else for judgement |
| It grows without limit, or energies go negative | code or form at fault; steps in 1 decide which |
| End state depends on the start by more than 2% in bulk velocity | no answer yet; reported as such |
| Two resolutions differ by more than 2% | unconverged; no number quoted |
| Friction off by more than version 1's 2.9% at this Re_tau | alive, but worse than version 1 here; the fading rate is not adjusted |
| Within that | alive; next is a flow nobody here has compared, chosen by the judge |

Nothing in the equation, the choices or this table changes after the first solution is seen. No constant is touched in any outcome.

**Cost, from timed parts on this machine (4 cores):** coarse: sandwich product 0.05 s, one two-height field transform 0.08 s; finer: 0.20 and 0.18 s. With about 25 transforms per value of s that is about half a minute per evaluation coarse and one to two minutes finer; several hundred evaluations make it hours coarse and about a day finer. The count of transforms and steps is an estimate; the code will show it. Runs go through `tools/run_resumable.sh`.

**Step 1, state (`src/turbmom/v2_plane.py`, `validation/turbmom_v2_plane_checks`):** all checks written before the run hold: decay of Stokes modes; exchange, damping and fading rate against plain sums over all triads; energy conserved; h Hermitian and non-negative; streaks passive, with a control that fails as it must; no negative energy after 100 steps with shear. 12 values of s turned out too few (2.8% error in 1/x over a range of 1e4; 16 give 0.4%), so 16 and 24 are used. **Left out of h: stirring into the plane-average wave (0, 0), which carries no fluctuation here.** Not done from the list: carrying and turning on this code, two waves against direct sampling, a time-step check.

**Cost, corrected:** measured 9.7 s per value of s at the coarse size, so about 2.6 minutes per evaluation, five times the estimate above; several hundred evaluations would take most of a day coarse. The code uses neither the channel's two mirror symmetries nor single precision yet; both come before any run.

**Before step 2:** this plan and the code go to a judge.
