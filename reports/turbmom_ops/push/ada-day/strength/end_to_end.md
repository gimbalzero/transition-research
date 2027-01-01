# The loop on paper, end to end (Ada, 1 January 2027; unjudged)
**JUDGED 1 January 2027: unsound as worded** ([report](../../../judge/push_loop_on_paper_derivation.md), Ermelinde; only its safe wordings may be used). **Stands:** the algebra of sections 2 and 3, for an evenly strong crowd and small strain over a memory. **Falls:** section 4 as the strength of a steady flow, and its stability (both assumed); "any strength" of streak; "always grow"; section 6's cause (with the real roundness the formula gives .44, with the measured push .94, the flow 1.07); section 7's "one thing". **The fault behind it:** the crowd's own energy budget was never written: k l S<t> (1 + g^2/S^2) = 3.66 C sqrt(R), so small swirls and a short memory clash unless the streak is far steeper than the shear. R is at least 4/3 in a steady crowd. What follows is left as written.
No run was made for this page. Algebra checked by exact sums ([paper.py.txt](paper.py.txt), [paper.txt](paper.txt)). Numbers from earlier runs appear only in section 6, after the answer.

## 1. Assumptions, all of them
A. The crowd's swirls are small beside the streak's width 1/k and forget fast beside 1/S. *(A limit, not a picture of a real flow.)*
B. Each is born round, then only stretched and turned by the local mean flow, until it is forgotten. *(The physical claim. Could be wrong.)*
C. The rest is exact: the equations, averages over the crowd.
Crowd: speed u0 in each direction; t the age of a swirl; <t>, <t^2> averages over ages; R = <t^2>/<t>^2. R >= 1 always; 2 if forgetting is equally likely at any age.

## 2. What a round swirl does in shear S, cross gradient g of a streak, gradient alpha of a roll (exact to second order)
    <uv> = -(2/5) S t u0^2 + ...        <uw> = -(2/5) g t u0^2 - (1/7) S alpha t^2 u0^2
    <vw> = -(2/5) alpha t u0^2 - (12/35) S g t^2 u0^2
So **one viscosity, nu_c = (2/5) u0^2 <t>, drags on the shear, on the streak and on the roll.** What was a guess in page.md section 3 is exact in this limit. And the push on the roll, the 12/35, is the turned shear: <v^2> - <w^2> = -(12/35) S^2 t^2 u0^2. Both are linear in g: **a strong streak obeys the same law as a weak one.**

## 3. Streak a and roll v of wavenumber k
    da/dt = -S v - k^2 nu_c a
    dv/dt = -k^2 (12/35) u0^2 <t^2> S a - k^2 nu_c v
(viscosity left out; the 1/7 term is smaller by (S t)^2). Solutions grow as exp(sigma t), sigma = k S u0 sqrt(12<t^2>/35) - k^2 nu_c.
- **Wide pairs always grow** (k small). A shear without walls or box has no steady state; its largest motions widen without end. *(The growth is known: Elperin, Kleeorin, Rogachevskii 2003; our buckling-sheets page.)*
- In a box or under a wall the widest wave that fits has some k. It grows, breaks into crowd, u0 rises, and it stops growing when sigma = 0.

## 4. The strength
sigma = 0:  k^2 (4/25) u0^4 <t>^2 = (12/35) u0^2 <t^2> S^2. The age drops out:

    **u0^2 = (15/7) R (S/k)^2**

*The speed of the swirls follows from the shear and the width alone.* No fitted number; how long a swirl lives doesn't matter, only the shape R of the law of ages. It is stable: a weaker crowd lets the pair grow and is fed, a stronger one starves it.

## 5. The drag, and where paper stops
Exact: total stress = (loss of energy)/S. Loss = C u0^3/l, l the size of the crowd's swirls. So

    **stress = (15 R/7)^(3/2) (C/(k l)) (S/k)^2**

The last factor C/(k l) says how fast the crowd loses its energy. Sections 1 to 4 can't give it: they never ask where a swirl's energy goes.
**Why no cleverer bookkeeping will.** Multiply the swirl-on-swirl term among the *crowd* by any number lambda, and leave their ride and stretching by the mean flow as it is. Energy is still conserved, dimensions, shear, budgets and everything in sections 2 to 4 stay; the rate of loss changes with lambda. So an argument built only from those can't fix the loss. It must use how swirls act on *each other*: the closure problem itself, now standing in one place.
The same for a wall: k = c/y; kappa needs C/(k l), R and c.

## 6. Held against what we already know
Box 3:2:1, viscosity .04, net 20: u0^2 = 1.07 (S/k)^2. Paper: **2.1 with R = 1, 4.3 with R = 2. Two to four times too much energy,** 1.4 to 2 times too much speed. Right order, wrong size.
*What breaks.* The crowd's stress there is .37 u0^2. By section 2 that asks S<t> = .94, and then <w^2> - <v^2> = .30 u0^2 or more. The flow has .065 / 1.07 = .06. **Real swirls are five times rounder than assumption B makes them.** Something makes them round again while it lets them keep their stress. Also S<t> near 1 isn't small, and the crowd isn't small beside the streak: assumption A fails as well. (Oddly the measured push is larger than the turned shear gives, by about 2; not explained.)

## 7. Conclusion
1. **Settled on paper, inside the limit A, given B:** one viscosity brakes all three; the push is the turned shear; the strength of the swirls is fixed by the loop, without their lifetime.
2. **Not an equation for the goal:** it misses by 2 to 4 in energy, and it can't give the drag.
3. **What is missing is one thing with two faces:** what swirls do to each other. (a) how fast they lose energy; (b) how they make each other round again. Both are questions on the crowd alone, in a plain shear, without streak or roll.
4. So the loop moves the closure problem from "the whole flow" to "the crowd". It doesn't remove it.

**Free choices:** B; second order; round birth; R left open. **Not checked by anybody else.** Novelty (looked up afterwards, [prior_art.md](../../crowd-alone/prior_art.md)): N1. Sections 3 and 4 are the growth condition of Elperin et al. 2003 solved for the swirls' speed; only its reading as the level where a flow settles wasn't found in print.
