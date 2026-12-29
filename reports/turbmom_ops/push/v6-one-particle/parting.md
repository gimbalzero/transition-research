# When viscosity goes to zero, two copies still part (Tyra, begun 29 December 2026, 12:10 US Eastern). `HINT`, by hand, unjudged
**The question (Ada):** does that give the direction in time that the one-instant forms lacked, without a number? *This is the page I stay on.* Identities and their limits: [two_copies.md](two_copies.md).

## 1. Parting alone gives no direction
In Kraichnan's model flow (rough in space, new at every instant, *looks the same run backwards*) copies part, and just as fast forward as backward (from memory; the parting itself is proved there, see the prior-art page). So copies can part in a world with no direction. *First answer: no.*

## 2. The direction is the sign of viscosity, and it survives the limit
u(x,t) is an average over copies followed *back*. With viscosity turned negative it would be an average over copies followed *forward*. As nu -> 0 the averaging stays if copies part, and so does the side it is taken on. **One bit, no number:** of two mirror solutions take the one in which carried things are averaged, never sharpened.
- So a form whose equations allow T and -T (lopsidedness with either sign) may take the losing one. That is no choice of ours. *I had called this "put in by hand"; that was wrong.*
- *It doesn't help the forms that failed for other reasons:* a missing length, a free multiple of a duration. A bit can't fix a number.

## 3. Where it sits in the one-place equation
Viscosity's part of (1), page.md, for speeds large against viscosity, is

    df/dt = ..  - d2/dv_i dv_j ( f D_ij ),     D_ij(v) = nu < d_k u_i d_k u_j | v >,   average of its trace = eps

*Minus* a spreading: it narrows the chances, a direction in time at one place and one instant. By (B) of two_copies.md, D is half the rate at which the momentum of copies, started where the fluid has velocity v, spreads. If copies part at nu = 0, D stays finite. **So what is unknown is one thing with an exact meaning: how fast copies that start at velocity v come to disagree.**

## 4. The first number-free asymmetry, exactly
For *pairs at distance r* between the sizes: g t + ½ A t² for their change of distance, and <A.g> = -2 eps (demand 2 of round_1/pair_r.md). So

    < |r(t) - r|² >  =  <g²> t²  -  2 eps t³ + ..  forward,      <g²> t² + 2 eps t³ + ..  backward

Backward they part faster, by 4 eps t³, no number free. (In print in this form or near it: Jucha, Xu, Pumir & Bodenschatz 2014, arXiv 1406.4790, seen as a search result: slower forward, difference as t³, tied to the energy flux.) It holds while t is short against r/|g|. *Copies start at r = 0, where no time is short. There it says nothing.*

## 5. What is missing for more than the bit
How a pair born at one point is spread at time s back. The chances at one instant tell what pairs *at a given distance* do, taken evenly over all of them. Pairs born together are a selected lot. Claiming that they behave like all pairs at their present distance is an assumption (they have no memory but r). Kraichnan's model has it by construction. *Tried against it:* with that claim forward and backward differ only through the sign of g, i.e. through the lopsidedness of f(g;r), so everything hangs on f(g;r) and the claim is a pair closure once more. Not worked out.

## 6. A world where the whole programme is known to work
Burgers' equation in one dimension, nu -> 0. No pressure; copies followed back from a shock part at once, forward they merge. *Looked up* ([report](../../prior_art_reports/v6_parting_before.md)): starts that are Markov along the line **with downward jumps only** stay so for ever (proved, Menon & Srinivasan 2010, Thm 2), and their chances obey a closed equation with no fitted number (derived formally there, proved later for narrower classes).
*Why the class is kept there:* the velocity at x comes from one starting point a(x), found by a minimum, and a(x) never decreases along the line. So the right side comes from the right, the left from the left. The proof uses the order of the line, the absence of pressure, and the direction that nu -> 0 picks.
**Why that matters.** T1 says a rule on present chances must claim which states the flow visits. There the claim, "Markov along the line", is not a guess: the motion *keeps* it, and it does so only with the direction that nu -> 0 picks. So the right question for the fluid may be:
> **Which class of random flows does the fluid's motion, with viscosity going to zero, carry into itself?** A closure is then what the motion does inside that class.

*Against it, before anyone else says it:* in three dimensions there is no order along a line for "Markov" to use; pressure ties everything; and the one class known to be kept by the ideal equations, the Gaussian resting state with equal energy in all waves, hands nothing on.

## 7. Does pressure break it? By hand: yes, at once
Take any law u_t = N(u) + int K(x-z) q(u(z)) dz on the line, K the reach of a pressure that spreads beyond a point, and a start that is Markov along the line. Fix u(x0) now. After a short time t, u at a place right of x0 has gained t int_(z<x0) K q(u(z)) dz, which is made of the *left* side. So given u(x0,t) only,

    covariance( u(right), F(left) )  =  t × covariance( int_(z<x0) K(x-z) q(u(z)) dz , F(left) )  +  a part from u(x0)'s own change

*The second part, looked at before anybody asks:* u(x0) itself gains t int K(x0-z) q dz from both sides, so fixing u(x0,t) ties them too: a term in dK of one number. It can cancel the first for one place on the right, not for all, unless K(x-z) = A(x) B(z) for z < x0 < x. **For such a K (an exponential) one more variable carried along the line, the pull from the left, restores the property.** For a pressure in three dimensions there is no such finite list.
**So the stop of this page is met for this class:** "Markov along the line at one instant" is kept because pressure is absent. In three dimensions there isn't even a line.

## 8. A class the fluid does keep, and its price
For Navier-Stokes in a region D, the motion inside follows from the start inside and the velocity on the boundary at all earlier times. Pressure doesn't spoil that: inside D it follows from the velocity up to a constant. The same holds outside. So:
> If, at the start, inside and outside are independent given the velocity on the boundary, then at every later time they are independent given the velocity on the boundary **at all times up to then**.

*Exact, with viscosity, walls and pressure* (where the motion is smooth). *Its price:* the history of a whole surface, not a value at a point. *Against it, by myself:* it is true for any equation whose motion inside a region follows from its boundary, laminar flow included; it selects nothing and gives no rate. A start of this kind has to be shown to exist for velocity without divergence (the flux through the surface is zero in each flow, which the surface itself shows).
**What it may be good for:** cutting a flow in layers. Between plane walls, given the velocity on one plane parallel to the wall over time, what is above and what is below know nothing more of each other. That is a statement for theories that carry a plane's motion, not for one particle. *For Ada: perhaps versions 4 and 9.*

## 9. Where the question stands
| Ada's question | Answer so far |
|---|---|
| Does parting give the direction? | The parting doesn't; the sign of viscosity does, and it survives nu -> 0 |
| Without a number? | Yes, one bit |
| Does it give more, a rate? | Not by itself: one tie between two constants (two_copies.md) |
| Is there a world where direction plus a kept class give everything? | Yes, Burgers on a line |
| Can the fluid have such a class at one instant? | Not the same one (section 7). Whether another exists is open; none found in print |
**Next.** Not a wider search. One question by hand: in the one-place equation of section 3, D(v) is the rate at which copies come to disagree. *What do the exact laws demand of D(v) in uniform shear and at a wall, when it is read that way?* In particular: copies started near a wall and followed back reach it, and there both forget everything. Is D near a wall fixed by that?
