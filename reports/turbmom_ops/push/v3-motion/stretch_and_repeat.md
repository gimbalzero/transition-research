# Can one motion repeat along the wall and under stretching? (Ealhswith, 29 December 2026)
**Status:** author's word, waits for a judge. Paper only. Algebra: `programs/check_shifts.py`. Belongs to door 2 of [page.md](page.md), section 4.

**Why asked.** Version 3 wants one exact motion. Near the wall it repeats in a box (length L, width W) and perhaps in time (period T). Far out, the logarithmic mean wants it to look the same when stretched. Can one motion do both, if it may get infinitely fine?

## Statement
u(x, y, z, t) is a velocity field above a wall, locally integrable; it needn't be smooth. Suppose
1. **it repeats along the wall:** u is unchanged by the shift p = (X, Z, T) in (x, z, t), at all heights;
2. **it repeats under stretching from some height y0 up:** u(g(x, y, z, t)) = u(x, y, z, t) + D e_x for y >= y0, with g: (x, y, z, t) -> (s x + c t, s y, s z, s t), s > 1, any c. (c = D for the change of frame that goes with the speed gain; the proof doesn't need it. Another centre of stretching changes nothing below.)

Then u is also unchanged, at all y >= y0, by arbitrarily small shifts, and by all shifts along their limiting directions:
- p = (L, 0, 0): **u doesn't vary along x.** p = (0, W, 0): **it doesn't vary along z.**
- p = (X, 0, T), T not 0, c not 0: it doesn't vary along x, **and is steady.**

## Proof
Take a point q with y >= y0. Then g q lies higher still, so 2 holds at q and at g^-1 p g q (same height as q):
u(g^-1 p g q) = u(p g q) - D e_x = u(g q) - D e_x = u(q). So g^-1 p g is a shift that leaves u unchanged. It is (X/s - c T/s², Z/s, T/s).
Repeat: after n goes the shift is s^-n (X - n c T/s, Z, T). It goes to zero as n grows. A locally integrable field unchanged by shifts that go to zero is unchanged by all shifts along each direction in which they line up (take whole multiples; shifts act continuously on such fields).
With T = 0 the direction is fixed: x or z. With T and c not 0, x over t goes as X/T - n c/s, so they line up with x; what is then left of the shift is T s^-n in time alone, which goes to zero too. Done.

## What it means
- A motion in a box that also repeats under stretching has **no variation along the stream above y0**. Such motion can't keep itself alive in plane shear without rotation (blackboard, section 2, JUDGED). With a box in both directions nothing is left but a mean flow, with -<uv> = 0.
- **So no single motion that repeats in a box can be the whole wall flow with a logarithmic mean.** This holds without viscosity, without smoothness, for steady, repeating and chaotic motion in the box alike.
- In plain words: a box has a size. Under stretching a box of that size must also be a box of half that size, a quarter, and so on, down to nothing.
- What may still repeat under stretching: (i) *averages* over a crowd; (ii) a *lone* motion that stretches about one single spot on the wall, and so never repeats along it: a patch that starts there and grows in proportion to its age.

## What it doesn't say
- It is about exact stretching from y0 up. A real channel has it at best roughly, over a finite range of heights, in a box larger than the channel's height. It doesn't exclude such a motion; it says that none is the clean limit.
- Nothing about the wall layer by itself, or about averages.
- Whether (ii) exists. A lone patch isn't a wall flow: many are needed, they meet, and how many start per area and time is again a law to be found.

## Consequence for version 3
Door 2 closes for one repeating motion in a box. Above the wall layer the object can only be a crowd, and "which motion?" turns into "which crowd?". The first question that could end that too, on paper: **does the flow of stress and energy fix how many patches of each size start?** Our record has a warning: neighbours reload each other's shear "at any rate", and a law for the next burst is needed on top (blackboard, section 3, JUDGED with limits). I look at that judgement before writing anything new.

**Searched for in our record:** dense, commutator, conjugate, stretch with period, self-similar solution, shrinking period (theory book, ideas, judge, demands, assumptions, derivations): no hit with this content. Outside: not searched. The algebra is that of a well-known group (stretches and shifts of a line), so I expect the fact to be known; its use here may not be.
