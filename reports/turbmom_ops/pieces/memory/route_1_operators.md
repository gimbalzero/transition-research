# Route 1 on fields: a stirrer that is itself carried, and does it settle? (2026-12-25, by hand, unjudged)

> **Judge (Vilhelm), sections 1 and 2:** the inequality is SOUND WITH LIMITS, the conclusions drawn from it UNSOUND; corrected below (`judge/version2_shared_stirring_derivation.md` on the coordinator's branch). Sections 3 to 5 not judged.

Asked by Ada after Henrike's form J failed (`pieces/shapes/page.md`, part 13, on `claude/piece-shapes`). No program was run for this page. What went before: [route_1.md](route_1.md).

## The equation on fields, no waves
V = fields without divergence that meet the walls. For a stirring field a: **K_a v = 2B(a,v) + L v**, the exact motion of a weak swirl v (L: main flow, turning, viscosity, pressure). V_a(s) = its propagator. T lives in V x V x V:
 **T = ∫ds E_a[ V_a(s) (x) V_a(s) (x) V_a(s) ] σ(R)**, one a for all three.
Energy: the sum over T of (u, B(u,u)) is zero for every T symmetric in its members. That uses the integral over space, not triads of waves, so it covers jets and spatial layers. To second order in a this is the operator of route_1.md. Form J is this with a frozen.

## 1. A stirrer that is carried
**What exactly must hold.** A uniform velocity c shifts any field v by D(s) v = v(x - cs). For the three to be unchanged up to that shift, V must obey V_(a,c)(s) = D(s) V_a(s). With stirring that varies in time this holds **if and only if the stirrer in the moving case is D(s) a(s)**: carried along. For a
frozen a it can't. So Henrike's finding is exact, and my statement 1 (carrying cancels) is true only to second order with one stirring wave.
**Where it enters my equation.** Second order has w_m, the time for which one stirring wave lasts. To the triad, wave m isn't one swirl but the fourth: between its two actions there are four waves, k - m, p, q and m, and they add to zero. Carrying cancels if w_m is the time of **these four together**, stirred by one and the same
field; a time taken along the fluid's path is blind to carrying as well (ruling). That settles the open point 1 of route_1.md.
**The price.** The time of three then needs the time of four, that of four the time of five, and so on. Every rung is blind to carrying, and the ladder has no end. Cutting it anywhere is an assumption, for instance "four last as long as three". It needs no number, but I have no physical reason for one cut over another. *Open.*

## 2. Does it settle?
**Not shown either way.** ~~A proof that its members don't.~~ Take N fields of equal energy, no viscosity, no main flow, any stirrer with Re tr K_a = 0, which holds on the average since a and -a are equally likely. Let λ_i be the eigenvalues of K_a. For **every s**, by Schur's and the mean inequality,
 tr[ V_a(s) V_a(s)^H ] >= Σ |exp(s λ_i)|² >= N exp(2 s Re tr K_a / N).
Averaged over a and -a this is >= N. **The total size of the weak swirls never falls below its start, however long one waits.** At small s it rises as (s²/2) tr (K_a + K_a^H)², so it grows whenever the stirrer strains. Viscosity adds the factor exp(-2 s ν <k²>) and no more.
- ~~T can then settle only because different stirrers send it different ways.~~ *Withdrawn after the ruling:* the bound is on a sum over all starts, not on one source; one start can shrink to almost nothing. With unequal energies the floor is lower, and with viscosity it vanishes as smaller sizes are kept. T can also leave the size
  being read. In Henrike's box it faded up to 6 gradient times and then grew. **I can't show that it settles.** That sentence stands, and no more.
- The first bend found in [route_1.md](route_1.md) (3.4 <S:S>) is right for the start and says nothing about later times.
- A temperature doesn't have this trouble: K_a is then only carrying, K_a^H = -K_a, and its size is kept exactly.

**Which assumption breaks.** *The stirrer gives and is never asked to pay.* A weak swirl takes energy from the strain of a, by the term v.grad a. In the flow the stirrer loses what the swirl gains. With a drawn beforehand and independent of the three, that bill is never sent. The term can't be left out: without it still
fluid doesn't stay still (Henrike).

## 3. Whether pieces 1, 2 and 6 fit together here (a proposal, not a result)
Celeste's rule says: *no correlation between now and then exceeds one.* Put on **each draw**, it is the missing bill: V_a(s) is replaced by its capped version, so that V_a R V_a^H <= R. In words: *a swirl can't hold more, from any stirrer, than the turbulence has for swirls like it.*
| Demand | With the shared stirrer and the cap on each draw |
|---|---|
| Settles | can't grow: measured with R, each member stays at or below one for every draw, so T does. That it goes **to zero** is still up to the averaging |
| Still fluid | the exact motion keeps it, and the cap returns only motions in the range of R (Henrike's argument) |
| Energy | the capped T is still symmetric in its members |
| Carrying | the cap doesn't see a shift that leaves R unchanged. The stirrer has to be carried too: section 1, **open** |
| Averages stay possible | by Celeste's argument, which is not a proof |
**The weak side, said now.** How often the cap acts isn't known ("growth is the rule" was not shown, ruling). If it acts often, it isn't a guard but half of the physics, and "clipping, the smallest change" becomes a choice that needs a reason. Celeste foresaw this for their own test (M4).

## 4. A passive temperature, said beforehand
Gideon's test: K_theta, mark 0.6 to 0.9. Known to me: conduction only 0.337; the fluid's own memory 0.76; longer memory lowers it.
- The trio is one velocity and two temperatures. Shared motion ends their correlation on the average without any pressure on the temperature: wave vectors are strained and turned all the same. So the answer isn't that of conduction only: **above 0.34.**
- Two of the three feel no Coriolis part, which was the larger half of the loss for three velocities. So the trio should last longer than three velocities do: **below 0.76.**
- That is a direction and a range, 0.34 to 0.76, by argument from large swirls only. **It may miss the mark at the low end.** No number can be given before section 1 has its cut.

## Where the route stands
**Form (a) isn't ready for a program.** It lacks a reason for the cut of the ladder, and without the cap a reason to settle. Two things are kept: the loss belongs to the three together with their stirrer; turning by large swirls and by the main flow enter in the same way.
**What would decide next, cheaply and on paper:** is there a physical reason for the cap on each draw, from the energy the stirrer loses? If the exact exchange between a stirrer and a weak swirl gives a bound of this form, pieces 1 and 2 have one origin. If it gives another bound, that one replaces the cap.

## 5. Does the energy the stirrer loses give the cap? (added 2026-12-25, by hand, unjudged)
**No, not in the form of section 3.**
- *Energy.* Stirrer and swirls together keep |a + v|². That bounds the total a swirl can gain, summed over all directions and places. It says nothing about one direction, and the cap is a statement for every direction. So the bill is real, but it isn't this bound.
- *What does give a bound for every direction* is Schwarz's inequality, taken inside the group of flows that share the draw a: with R_a the average of v v^H in that group and C_a its correlation between now and then,
 C_a R_a(s)^-1 C_a^H <= **R_a(t)**, and averaged over the draws E_a[R_a] <= R. The bound for one draw holds R_a and **not R**: a strong stirrer may well hold more in one direction than the average flow does.
- So "V_a R V_a^H <= R for each draw" isn't exact. It would cut off just the draws in which swirls are strongly strained. Exact is Celeste's inequality for the average, and the one above for each group.
- And V_a, the exact answer to a small kick, isn't a correlation. Nothing exact bounds it; it does grow in real turbulence. The cap applies to correlations. To use it on V_a is an assumption of its own.

**What follows.** The proposal of section 3 loses its hoped-for reason. If the draws are kept, R_a must be an unknown for each of them, as on [the page with large swirls as main flow](large_as_main_flow.md). If only averages are kept, Celeste's inequality stands as it is and doesn't need my route.
