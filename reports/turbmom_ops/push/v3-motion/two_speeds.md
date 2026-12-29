# Two motions of neighbouring sizes, each at its own speed: what can they hand each other? (Ealhswith, 29 December 2026)
**Status:** paper only, author's word. With a colleague for counterexamples; no judge yet. Asked by Ada, with the stop: *if the pair needs a width ratio that nothing forces.*

## 1. The setting
Flow between or above plane walls, exact equations. Suppose a motion that repeats in two phases, xi = a (x - c1 t) and eta = b (x - c2 t), with wave numbers a, b along x and speeds c1 not equal to c2:

    u = S(y,z) + A(xi,y,z) + B(eta,y,z) + M(xi,eta,y,z).

Split by averages: [ ]_eta over eta at fixed xi, and the like. S is what is left when both are averaged: the mean, and streaks and rolls that don't move. A = [u]_eta - S moves with speed c1 only, B with c2 only; M averages to zero over either phase. Every such u splits so, in one way. At fixed place, a long time average is the average over both phases, because the speeds differ: this is the average over the slip.

## 2. What the equations say (exact)
Average over eta and take away the part that doesn't move:

    (S - c1 e_x + A).grad A + A.grad S + grad p_A - nu lap A  =  - { [ B.grad M + M.grad B + M.grad M ]_eta }  -  { A.grad A }   (moving parts only)

- **A and B never meet directly.** [A.grad B]_eta = 0, and [B.grad B]_eta doesn't move, so it acts on S alone.
- **They hand each other energy by two ways only:** through what doesn't move, S, which both feed on and both shape; and through the mixed motion M.
- **M can't be left out.** Its own equation is driven by A.grad B + B.grad A, whose part with zero average over both phases is not zero (nor a pressure gradient) wherever A and B overlap, but for special shapes. Setting M = 0 is the restricted model, a claim and not a consequence.
- **Books:** energy goes S to A, S to B, S to M, and among A, M and B, M in trios that hold at least one M. The sum of these is zero.

## 3. What the slip averages away, and where it can't
A piece of M with p waves of A and q of B is carried past the fluid at height y at the rate

    p a (U(y) - c1) + q b (U(y) - c2).

Where this is large against what drives M, M is about (A times B)/rate and a quarter wave out of step, and its average work on A and B nearly cancels.
It vanishes where **U(y) = (p a c1 + q b c2)/(p a + q b)**. For p, q > 0 that is a height *between* those where the fluid moves with A and with B. There the beat stands still in the fluid, and slip averages nothing away. So what survives sits at the heights where beats stand still, one for each pair p, q. (That it stays finite as viscosity falls is the usual way of such layers; not shown here.)
For neighbouring sizes the slip isn't fast: c2 - c1 is of the order (u*/kappa) ln(ratio), the turning rates are of the order u*/y, and both fall as 1/y. Their quotient depends on length over height and on the ratio, not on y+. So there is no small number to expand in, near the wall or far from it.

## 4. Is the ratio forced?
Count for a given flow: unknown are S, A, B, M, c1, c2. The two speeds are fixed by the freedom to shift the two phases. The wave numbers a and b, and the spans of A and B across the stream, aren't: like the box of a single motion, they can be varied and the motion followed. Nothing in the list above gives one more condition.
What could look like one:
- *Each must need the other.* The small motion is known to live alone in its own box. No demand arises.
- *B is A enlarged.* In a pair, the small one has a neighbour above and none below, the large one the reverse; copies are asked for something the pair doesn't give.
- *Ratio 2.* [Doohan and others 2022](https://eprints.whiterose.ac.uk/id/eprint/190217/) find small motions feeding large ones "through the subharmonic sinuous streak instability mode", in a box of twice the width. The box allows only that ratio.
- *The disturbance of the small motion that grows first,* over all widths, would give a ratio as an output. "First" or "fastest" is again a rule somebody lays down, unless the flow is shown to sit where that growth is zero.
**So by Ada's stop: stop.** The ratio stays free as far as this count goes. That isn't a proof that nothing forces it.

## 5. What is worth keeping
Section 2 for anybody who follows motions of several speeds: they talk through what stands still and through a mixed motion that can't be dropped. Section 3: look for the exchange at the heights where beats stand still. From print: in the same paper no exact motion of the two-scale box came near the turbulent path, and the one nearest in energy was the one that held an exchange between sizes.
