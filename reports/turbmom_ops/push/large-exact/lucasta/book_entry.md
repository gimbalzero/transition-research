## 12-26, what does the restricted model leave out, and can a border be harmless? (Lucasta, tested by Oriane)
**Question.** Why is the restricted model's slope constant 0.77 instead of 0.40, and can the largest motions be followed exactly with averages for the rest, no border mattering?
**Reasoning.** *Budget, exact.* For each length kx: take - viscous loss = bill, bills add to zero. With s the largest strain rate of the motion uniform along x,

    bill(kx) <= <(s - nu kx²) e> < 0   for kx² > max s/nu

so very short waves receive and the longer group pays. Without wave-on-wave every bill is zero. My guess: unpaid bills let long waves live on less shear (the core is Farrell et al. 2016).
*Border.* A(b) = mean flow with border b. The differences from border to border add up to A(nothing followed) - A(true).
*Moving border.* Add larger waves one thin slice at a time; each feels the older motion as a linear medium:

    da_P/dt = L a_P - int Gamma(s) a_P(t-s) ds + f_P,   <f f^H> = Phi       Gamma, Phi: averages of four swirls, then six, ...

*Its cut:* a trio keeps the memory it had when its largest member joined.
*What the cut drops:* a later slice P with velocity v changes T = <u_k u_p u_q> by

    -(1/2)[(k.v)²+(p.v)²+(q.v)²] T - [(k.v)(p.v) T(k-P,p+P,q) + two alike] + stretching

which cancels for pure carrying, and is of order one when P is as large as the trio.
**Outcome.** `TESTED` (`push/large-exact/oriane/test.md`; no judge). The moving border is dead as an equation for wall flow. Its cut: no decision; box constant 1.85, moved to 2.19 by a hidden ratio of 1, or to no value. A chain of followed bands: no decision, 22 core hours at 180 with ratio 4. The slope account isn't an explanation yet. The idea is parked. `HINT` (`reply.md`): the bound, the dropped term, the repairs below.
**Broke on.**
- "The flow settles at the cheapest length." That needs one shear for the whole flow, and then only one length can live. Five do.
- "Only an exact or borderless form passes the border test." An inexact stand-in with the same error at every border passes too. The test shows agreement with itself, not truth.
- The moving border starts laminar and stays so. Weak noise that goes to zero after the plan is made endless repairs that on paper, but birth then hides in rare events that no finite set of averages holds.
- "Ended by swirls smaller than all its members" hides a ratio of 1. It is exact at the moment of joining, and not after.
**Taught.**
- "No border" is a claim to check: look for the ratio inside words like "smaller".
- One unknown per height may have no solution: a payment can pass through zero. Settle the bill over the depth.
- Friction mixes slope and level and can hide both.
- Before using a published row as support, check which flow it is.
**Closed.** Nothing by my word. **Unsure.** Whether the sign of the bill has anything to do with the slope. Four runs for the switch-off team decide it: cancel all bills, keep only bills, and, added after the test, cancel only the income or only the payments. The one step that would reopen the rest: a closed formula for the dropped term at like size.
