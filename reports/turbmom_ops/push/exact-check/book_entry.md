## 12-26, does form 1c exchange the right amounts when it is given a true flow? (Aurelio; second program by Benedetta; entry PROVISIONAL, not audited, box C missing)
**Question.** In a steady flow the exchange among swirls is known without a guess, from averages alone. Give form 1c the true averages. Does it return that exchange?

**Reasoning.**

    dR/dt = 0   ->   N_x = -(L[U] R + R L[U]^H)                          exact, wave by wave, both heights
    also        N_x = <n c^H> + h.c.,   n the simulation's own products    exact, the second route
    form 1c     N_f = Y + Y^H,   Y = int_0^inf dtau [ F(tau) + S(tau) R ] G(tau)^H
                dG/dtau = (L - h(tau)) G,  then cut so that G R G^H <= R      h: fading made from R alone

A small simulated box is itself a closed set of exact equations, so the form can be given all its waves and no others: no trio is missing on either side. U, R, geometry and viscosity go in; everything over time is the form's. Nothing is solved.
r is the slope of N_f on N_x, d the summed distance over the summed size. Lines fixed first: r outside 0.8 to 1.25, or d above 0.25, with the whole interval.

**Outcome.** `HINT` until audited. Flow in box D (pi x pi/2, Re_tau 150, one resolution, a flow of its own): the energy each wave gets misses (r 1.27 +- 0.04, d 0.51 +- 0.09), by height more so (r 1.50 +- 0.07, d 0.63 +- 0.07). What feeds -uv isn't shown wrong (r 1.09 +- 0.04, d 0.25 +- 0.04, on its line), which isn't support.
So D's averages aren't a steady state of form 1c on D's waves. Nothing follows for a channel, for the form's own solution or for pair equations. A diagnosis: true R and U stand where the form should predict them.
**Broke on.** The exchange as a whole; which assumption (one fading for all, the cut, products of independent swirls) isn't known from this.
**Taught.**
- A small box, taken with all its waves, tests an exchange exactly. A wide box with a few saved waves can't.
- A total can look right while the parts don't: what feeds -uv, added over waves, comes out near while the hand-over between waves is off by half its size.
- Two routes to the exact side and two controls with known answers (one right, one wrong) make the word worth reading.
- I expected the uv part to miss. It didn't show.

**Closed.** Nothing by my word. **Unsure.** Whether box C says the same; the cause.
**Whoever changes the form with this table in view** has a new idea and can't test it on D or C.
**Files.** `push/exact-check/` (plan, amendment, report, logs, second program).
