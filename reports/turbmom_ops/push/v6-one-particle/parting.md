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
Burgers' equation in one dimension, nu -> 0. No pressure; copies followed back from a shock part at once, forward they merge. From memory, and being looked up: for starts whose velocity is a Markov process along the line, the velocity *stays* Markov at all later times, and its chances obey a closed kinetic equation for merging shocks, with no fitted number (Bertoin; Carraro & Duchon; Menon & Srinivasan).
**Why that matters.** T1 says a rule on present chances must claim which states the flow visits. There the claim, "Markov along the line", is not a guess: the motion *keeps* it, and it does so only with the direction that nu -> 0 picks. So the right question for the fluid may be:
> **Which class of random flows does the fluid's motion, with viscosity going to zero, carry into itself?** A closure is then what the motion does inside that class.

*Against it, before anyone else says it:* in three dimensions there is no order along a line for "Markov" to use; pressure ties everything; and the one class known to be kept by the ideal equations, the Gaussian resting state with equal energy in all waves, hands nothing on.

## Plan
1. Read how the Burgers result works: what exactly is kept, what the direction does, what breaks with pressure or a second dimension. (Ravn, out now.)
2. By hand: write that proof in the language of copies. Is "copies followed back part only at shocks" the reason why the class is kept?
3. Then ask for the least thing in the fluid that could play the part of "Markov along the line". If nothing can, say so.
**Stop for this page:** the class is kept only because a line has an order, or because there is no pressure.
