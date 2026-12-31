JUDGE REPORT  mode=GATE  item=reports/turbmom_ops/ideas/v2_first_channel_plan.md  commit=358afc49ae07
VERDICT: NOT TESTABLE as written. Coarse run: DON'T ALLOW at this commit. Finer run: DON'T ALLOW.
Reason: the exchange, fading and linear terms are coded correctly, but the outcome "died" can't practically be reached before the time limit, the end check and the larger box can't be run with the runner, and a step of 0.02 made energy from nothing in one of my tests.

RULINGS

1. Code against the page: RIGHT at the level of the terms. The time marching is not shown adequate.
 - Read and agreed: noise weight (1/(sum of three)), A_s with P(h+V)P, the scalar memory in D_s, C = lnL a.grad - a.grad lnL, conjugate transpose, <uv> in the mean flow, 3/2 padding, Gauss points.
 - The committed linear check has no mean flow. My own: Orr-Sommerfeld at Re 10000 gives c = 0.23752649 + 0.00373967i (the known value); largest streak growth at Re 1000, kz = 2 is 196.03 at t = 76 (known: about 196). Shear and carrying are right.
 - h is not solved. Each step uses the h of the step before, starting from h = 0 (finding 4).

2. Checks: most can fail, and both logs reproduce exactly. The triad sums, the sampling test and its two controls are strong. "No negative energy" and "streaks passive" hold by construction. Not covered: shear in the linear part (now checked by me), whether h has settled, and the step of 0.02 at run-like strength. "Demands written first" can't be verified: demands and logs arrive in the same commits.

3. Numerics: NOT good enough for "died" to speak about the equation.
 - Sum over s: enough. Worst error 0.4 to 0.8% coarse, 0.03% fine, on the real viscous range with h up to 1000 added.
 - Box (942 x 471 wall units) and waves (shortest 86 x 43) are marginal but not absurd; one coarse run can't separate them from the equation.
 - Wave (0,0) as a result in h: about 0.4% of h (median), 2.3% at most, in a made-up state with 16 x 16 waves. Small there; it grows as fewer waves carry the energy.
 - Before "died" may be said of the equation: death at both resolutions, in the larger box and with a smaller step; h shown settled; an energy budget that closes along the run.

4. Rules: NOT complete, not fully fixed, and the runner doesn't do all the plan says (findings 1, 2, 5, 6).

5. The 2.9% line: NOT proper as written (finding 5). The "not blind" status is told rightly.

6. Project rules: rows, closed data and "nothing fitted" are respected. "Equation first" is not met as worded (finding 7).

7. Claims: see the end.

FINDINGS

1. [decides] "Died" is practically unreachable. Without any exchange, the slowest wave on the coarse and fine sets loses energy at 0.0462 per time unit at Re_tau 150: 298 units from energy 1 to 1e-6. The run stops at 30, where that wave still has 25% of its energy. The exchange is quadratic in R, so it gives no help once motion is weak. A dying run ends as "time over" (tools/v2_plane_run.py, `why = "time over"`), which is missing from the outcome table. The decisive negative outcome would then be argued after the fact.

2. [decides] The runner can't do two planned steps.
 - Continuing the final state with step 0.01: the step is part of the saved tag. I tried it on a tiny case: "saved run is another case".
 - "A box twice as large at the coarse spacing": `--box 2 --size coarse` keeps 24 x 24 waves, so the spacing doubles. No size with 48 x 48 waves exists.

3. [decides] Step 0.02 is not shown safe and can create energy. Test: 6 x 6 waves, 7 modes, runner's strong-1 start. Total energy minus (start + work of the driving) must be negative.
   | Re_tau | step | after 0.02 | after 0.2 |
   |---|---|---|---|
   | 100 | 0.02 | +0.03 | -17.5 |
   | 100 | 0.0025 | -1.40 | -20.7 |
   | 300 | 0.02 | +6.2 | +2360 |
   | 300 | 0.005 | -2.2 | -79 |
   At 300 with 0.02 the energy then passed 1e4, the runner's "grew without limit". Re_tau 150 lies between; I did not run it, and the coarse set has faster waves than mine. The committed budget check holds only at steps of 2.5e-4 and less, 80 times smaller than the plan's. A check with 0.01 at the end doesn't cover the early phase, which decides whether a start survives.

4. [decides] h swings between two values from step to step. With a frozen made-up state at viscosity 1/150 (6 x 6 waves) its mean trace runs 48, 3.3, 24, 5.9, 17, 7.7 ... towards 11.0 and needs about 20 repeats for 1%. At 1/1000 it is still 21 against 8.6 after 30. The swing fades with the number of steps, not with time, so "h" on the page isn't what the early run uses. Marching at Re_tau 300, step 0.02, with h solved each time gave energy 17.0 instead of 21.5 after one step and half as much after ten. Nothing in plan, checks or runner watches this.

5. [decides, for the friction rows] The 2.9% line.
 - Version 1's figure is friction at equal Re_b (b1d/screens/low_re_channel.py:29). This run fixes Re_tau. "Friction off by" isn't defined, no data file or comparing script is named: two readers get different percentages.
 - Tolerances are too wide: 2% in bulk velocity is about 4% in friction. "Steady" allows about 1.2% remaining drift in bulk velocity, about 2.4% in friction (my estimate, relaxation time about 9 units).
 - The target has one source, and it lies 2.9% below Dean's correlation (ideas/v2_low_re_damping.md:221). Version 1's figure is screen-grade. A result near the line is not distinguishable from version 1.

6. [limits] Other gaps in the table.
 - Mixed deaths (one or two of three starts) and "time over" have no row.
 - "Grew without limit" is 1e4 only in the runner. Negative energies are never tested during a run.
 - "Unconverged" and "died" don't say which wins if only one resolution dies.
 - The row guard also compares the resulting Re_b; a bulk velocity of about 16.3 to 17.0 is within 2% of a row (Re_b 2495) and would stop the run's report (by reading).
 - The next flow is "chosen by the judge": judges don't design tests here.

7. [limits; the coordinator has to settle it] CLAUDE.md: no long job "before version 2's governing equation stands on paper from first principles". The equation is judged sound with limits as a stated equation, and that ruling forbids calling it first-principles. So this condition is not met as worded. A run of 6 to 15 hours per start is a long job. It needs a written decision, with reason, by whoever holds that authority; my ruling can't replace it. There is also no blind prediction (research rule 1), so the run is exploration: screen-grade, never evidence (rule 5).

8. [minor] "32 heights" is 28 v-modes on 48 points, "48" is 40 on 66; "24 x 24 waves" reaches +-11. "Energy 10" is integrated over both half gaps. allowed.txt is checked only for existence, not for commit or case.

WHAT THE RESULT MAY CLAIM (once the deciding findings are closed and judged again)
 - Dies at every resolution, box and step tried: this equation, with its listed choices, doesn't sustain a channel at Re_tau 150 from these starts. Not that "fading = change of size" is dead.
 - Dies at coarse only: nothing about the equation.
 - Grows, or negative energy: nothing about the equation until the step and h are excluded.
 - Depends on start, or unconverged: no answer.
 - Alive and converged: it sustains a channel at one Re_tau, known beforehand.
WHAT IT MAY NOT CLAIM
 - Derived, predicted, blind, first-principles; better or worse than version 1 inside the uncertainties of finding 5; anything on rows, log slope, other flows; any number from the coarse run alone.

RAN: both check scripts (identical to the logs), --resume-test (identical), own a.py to g.py in this directory.
NOT CHECKED: any solve at Re_tau 150; time and memory of the finer run; findings 3 and 4 on the coarse wave set; single precision over many steps; convergence of infinitely many copies; verify_logs itself (I ran the scripts directly and compared). c.py was cut off by its time limit and d.py too; only what they had printed is used.
SCRATCH: directory kept because the report is in it. Repository untouched; no process of others touched.
