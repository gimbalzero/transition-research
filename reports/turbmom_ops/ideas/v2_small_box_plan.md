# Form 1c against the exact equations in the same small box: plan, part 1 (2026-12-25)

Replaces section 5 of [Isolde's page](round_3/what_next_isolde_2.md) after the [ruling](../judge/small_box_plan_gate.md) (not testable as written, ten conditions). **Part 1 uses the form's own program only: no simulation of the exact equations.** Part 2, the exact side, is written only if part 1 qualifies, goes back to the judge, and runs only with the owner's yes.

## Part 1: can this box test the form at all? (fixed before any run)
- **Form scored:** 1c as written, fading summed over all stirrers. Fading over the kept triads only is reported beside it.
- **Box:** that of the alive test, viscosity 1/20, start energy 1, nets 2.5 and 3, put-back every S t = 2 with entering waves at zero.
- **Quantity:** -uv summed over the waves, taken after put-back, averaged over the **late window S t = 60 to 120**. Values at S t = 5 and 10 are reported without a mark: there even no fading gives nearly the same.
- **Fading multiplied by** c = 0.5, 1, 2, in fading and nowhere else. A diagnosis, never a choice.
- **Alive:** the average k in the late window is above 0.05 of the start and doesn't fall by more than half between the window's two halves. *Dead* otherwise.
- **Qualifies** if, on both nets, all three states are alive and the late -uv changes by at least 1.5 times from c = 0.5 to 1 and again from 1 to 2, in the same direction, and that direction is the same on both nets.
- **Doesn't qualify** otherwise. Then this box can't tell a right memory from a wrong one by its momentum, the exact side isn't run for this purpose, and the owner is told so.
- **Checks:** step halved at c = 1 on both nets, late -uv within 5%; averages non-negative to 1e-6 of the start; energy budget closed within 1%.
- The values at c = 1 on both nets are committed as the form's prediction, whatever comes out.

**Result of part 1** (Ottmar, [report](../judge/small_box_part1.md)): **qualifies**, the first step by only 3 to 5%. Late -uv for c = 0.5, 1, 2: 0.587, 0.920, 1.578 (net 2.5) and 0.630, 0.980, 1.700 (net 3). The box feels the memory through the level of the turbulence, not through its shape.
**The form's prediction, committed here before any exact run: late -uv = 0.920 (net 2.5) and 0.980 (net 3).** With fading over the kept triads only: 0.839 and 0.919.

## Part 2: the exact side (not run; needs the owner's yes)

*Second [gate](../judge/small_box_plan_gate_2.md): with the judge's five wordings put in unchanged, as below, FROZEN WITH LIMITS. Limits: the test is blunt, only a grossly wrong memory gives a stop; the late step check is weak.*
- **Equation.** du_k/dt = linear motion as in the form (fixed shear, moving waves, pressure, viscosity 1/20) + P_k times the sum over exactly the form's stored triads and their mirrors of the exact quadratic term. Same put-back every S t = 2, entering waves at zero. No other force, no feedback on the mean shear.
- **Draws.** 256 for each net, Gaussian, round, solenoidal, energy 1 on average, not rescaled; seeds 1 to 256, the same for both nets as far as the waves are shared. The number is fixed; none is added.
- **Program.** New, by somebody who wrote none of the forms; nothing taken from hst_dns. Checks before the production draws: triads alone conserve energy to 1e-10; without triads the linear motion to 1e-6; without shear and viscosity, the second time derivative at the start of each wave's average energy, computed per draw without stepping, equals the form's exchange of its exact source, within 3 standard errors; the overall factor between them is 1 within 2%; step halved on 32 draws: late -uv at half step minus full step, per draw: the 99% interval of its average over the 32 draws, by resampling whole draws, contains zero; budget within 1%. A failed late check, the budget included, gives no mark. The ratios are still reported; no rerun with other steps, seeds or draws. (Judge's wording, third gate.)
- **Scheme.** Fourth-order Runge-Kutta, step 0.02; averages at S t = 60, 62, ..., 120. Halving the step changes each of 32 draws at S t = 2 by less than 1e-4, relative. Start evenly over waves with |k| <= 2.
- **Quantity.** -uv after put-back, averaged over S t = 60 to 120 and over **all** draws, dead ones included.
- Dead draw: energy in the waves with k_x ≠ 0, after put-back at S t = 120, below 0.001 of the average start energy. The share living at S t = 60 is printed too.
- **Error.** 95% interval by resampling whole draws, 2000 times.
- **Marks,** ratio form over exact, form 1c as scored (fading over all stirrers), both nets:
  - **Pass:** the whole interval inside 0.8 to 1.25 on both nets.
  - **Stop:** the whole interval outside 0.5 to 2 on both nets, on the same side.
  - **Between:** everything else, also if the nets disagree.
  - If fewer than half the draws live at S t = 120 on either net, the only word is 'the form lives where the exact equations mostly don't, in this box': no pass, stop or between. Otherwise Stop needs both ratios, over all and over living draws, wholly outside 0.5 to 2 on the same side on both nets. Pass uses all draws. (Judge's wording, third gate, before any run.)
  - The kept-triad version is reported by the same rule, without a verdict.
- **Printed:** the ratio, its interval, the share of living draws and the checks. **k, b and -uv/k are neither printed nor stored in the open,** so that nothing of the sealed run's hidden numbers (`b1d/hst_dns.md`) can be formed. Checks and timing print pass, fail or relative numbers only. Records and progress files are sealed, their hash committed, until the sealed run's first reading is committed or its plan formally closed. The form's own -uv/k is not used to guess the exact k.
- **May be claimed.** Pass: "In two coarse boxes at viscosity 1/20 form 1c's late momentum agrees with the exact equations on the same waves within 25%." Stop: "Form 1c as written misses there." **Not:** that the memory is right; anything on walls, rows or real shear flow, or on every closure with memory. A stop doesn't close the route: that goes to a judge and a referee. A pass allows only the planning of one coarse channel.
- **It chooses nothing:** no number of any form is set or changed by it.
- **Computing:** a trial of 4 draws is timed first; if the whole would take over three hours it stops and is reported.
