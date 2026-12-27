## 12-27, what is linear motion + pressure forgetting + cap between walls? (Swantje)
**Question.** The cheapest capped form is to go first between walls. Is it an equation of its own, on what sentence does it stand, what does it lose, and is it form 1c again?

**Reasoning.** Its loss is a pairing of two pressure gradients, c[a,g] having divergence 2 d_i a_j d_j g_i and the wall's own slope condition:

    <f, h g> = (1/2) sum_q < c[eta_q, f], c[u_q, g] >
    simple form:  <eta u^H> = int_0^a J(b) R G(b)^H db          partners' whole answer, main flow included, one-sided
    form 1c:      <eta u^H> = int_0^a A(b) R A(b)^H db          partners without main flow, two-sided: a square, so h only takes away

In a steady flow between walls k is fixed and R is the same at all times, so this is the only difference. Setting the change of linear motion along a path shift to zero, [eta.grad, L] = 0, and the mean force uniform, removes S, Z, D and F and leaves h.

**Outcome.** `HINT`, one hand, made-up averages, no line fixed beforehand.
- Same averages: the two forms' exchanges are equal without main flow, 1 to 8% apart at nu .02, 3 to 15% at nu .002. In a box the simple form is core 1 of the shear page.
- The sentence: "a carried swirl meets the pressure of its new place, but main flow, viscosity and mean force act as if it had stayed." Exact for round, inertial swirls; wrong by shear x lifetime. Against the exact second-order rate between walls, 24 partner pairs, the form misses .29 (no main flow, no viscosity: all of it F) to .94.
- S t³: A too low by 14 to 41%, B by 22 to 24%, the turning part missing.
- With the true pressure, h has no grip on u when neither wave varies along the stream. Lasting, lifted streaks then feed other waves through the one-sided h. In a sheared state at nu .002 the memory doesn't end by age 48, cap on; form 1c's does.

**Broke on.** "Linear motion + h ends by itself" (memory-end) holds at nu .02. Its run at nu/100 took 1-P as whatever the net can't hold; that makes streaks forget, which pressure can't do. Broken assumption: that leaving out S, Z, D and F leaves a pure loss.
**Taught.**
- Ask of every loss term whether it is a square. If it isn't, it can feed.
- On a net cut in height "1-P" has two meanings, right for two different problems. Test with motions uniform along the stream: pressure must leave u alone.
- Two forms can agree in the exchange to a few per cent and differ in whether they have a steady equation at all.
- Exactness at S t³ asks for a one-sided push of the partners, a sure end of memory for a two-sided one.

**Unsure.** Whether solved averages show the feeding; more waves and motions; whether S, Z, D cancel it when kept; whether 1c's misses change with this one term.
**Files.** `page.md`; `prog/two_h.py`, `true_pressure.py`, `who_lasts.py`, `near_wall.py`, `wall_left_out.py`, `many_partners.py`, logs beside them. `age.py` is Isentraud's, `wall_check.py` Dietlind's.
