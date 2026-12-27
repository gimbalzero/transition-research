## 12-26, can the largest motions be followed exactly, with no border mattering? (Imogen's team: Lucasta; tested by Oriane, judged by Wendeline)
**Question.** The restricted model drops what waves do to each other and gets a slope constant of 0.77 instead of 0.40. Which dropped piece does it? And is there a form in which every size is large for its smaller neighbours and small for its larger ones?

**Reasoning.** *Budget, exact.* For each length kx: take - viscous loss = bill, and the bills add to zero. With s the largest squeezing rate of the motion uniform along x,

    bill(kx) <= <(s - nu kx²) e> < 0   for kx² > max s/nu        (e = twice the energy; border at most 8.9 wall units long)

*Border.* A(b) = mean flow with border b. Equal A at two borders means equal error at both, zero or not.
*Moving border.* Let larger waves join one thin slice at a time; each feels the older motion as a linear medium:

    da_P/dt = L a_P - int Gamma(s) a_P(t-s) ds + f_P ,   <f f^H> = Phi         Gamma, Phi: averages of four swirls, then six, ...

*Its cut:* a trio keeps the memory it had when its largest member joined. What the cut drops: a later wave P with velocity v changes T = <u_k u_p u_q> by

    -(1/2)[(k.v)²+(p.v)²+(q.v)²] T - [(k.v)(p.v) T(k-P,p+P,q) + two alike] + terms with grad v        (averaged over P and -P)

which cancels for carrying by a very long wave, and not for a wave of the trio's own size.

**Outcome.** No form survives; the idea is parked. `TESTED` (`push/large-exact/oriane/test.md`): the moving border is dead as an equation for wall flow. Its cut is undecided: box constant 1.85, moved to 2.19 by a hidden ratio of 1, or to no value. A chain of followed bands is undecided.
`JUDGED` sound with limits (`judge/splits_derivation.md`, use only its wordings): the bound on bills; what equal answers at two borders show; the laminar start; a sharp finite size ratio isn't an exact consequence of the equations. The slope error stays unexplained.

**Broke on.**
- "The flow settles at the cheapest length." With one shear for the whole flow only one length can live, and the published flows keep five or six.
- The moving border starts from swirls too small to live, so it follows laminar flow wherever that is linearly stable.
- "Smaller than all its members" hides a ratio of 1. It is exact at the moment of joining, and not after.

**Taught.**
- "No border" is a claim to check: look for the ratio inside words like "smaller".
- The border test (mark 3.3) shows that a form agrees with itself, not that it is right.
- On one made-up trio a wave of like size strengthened it instead of ending it (the judge's number, no second code). Don't assume the sign.
- Before using a published row as support, check which flow it is. And search the judged rulings your own brief cites: statement 4 was mostly there already.

**Closed.** Nothing but the exact forms named. **Unsure.** Whether payments between lengths have anything to do with the slope: runs that would tell are in the report, not planned. The one step that would reopen the rest is a closed formula for the dropped term at like size, with no free ratio.
**Files.** `push/large-exact/` (report, card, reply, lines, test, published work).
