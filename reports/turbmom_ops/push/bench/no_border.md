# Form 1c's steady equation without the border's jump: on paper (Emmeline, 26 December, first version 16:05 UTC; for Fitzwilliam to break)
**Unjudged. Asked by Ada.** Nothing was solved for a flow. The algebra was checked on random matrices only (`validation/turbmom_v2_bench_factors.py/.log`). Marks: **E** exact, **C** checked in numbers, **G** guess, **?** open.

## The answer in five lines
1. **Yes, the border can go, with no new number.** It is only there because the averages are stored as a matrix R. Stored as a factor, R = A A^H, every motion can be kept.
2. The jump is wholly ours. For all R > 0 the cap is a continuous function of R and S (E: M is the least of tr(S M) + tr(R M^-1) over 0 < M <= 1, strictly convex for R > 0, so it is unique and moves continuously): no motion ever switches its memory on or off.
3. What was called stiff is a square root: a weak motion's memory goes like sqrt(r), r its energy. In A it is a straight line.
4. **One part doesn't become smooth at r = 0, and that is in form 1c itself:** how a motion that nobody feeds answers a push. Its memory depends on ratios, not on r, so it has no single value at r = 0.
5. Kinks stay, where a motion begins to be cut. That Newton then succeeds is a guess.

## The cap in factors
B = what is left of A at some age before the cap, S = B B^H. The cap is the least change 0 < M <= 1 with M S M <= R.
 - **(1) E, C.** M S M <= A A^H holds exactly when **M B = A K with |K| <= 1** (Douglas). The survivors' factor is A times a contraction. K is the natural certificate: it treats a motion of size 1e-12 like one of size 1, and it isn't limited by the largest.
 - **(2) E, C.** If everything is cut, M S M = R, and **M B = A U, with U the unitary factor of A^H B** (polar decomposition). *Why:* M = A U B^-1 is hermitian and positive, because B^H A U = (B^H A A^H B)^1/2 is.
 - **(3) C.** Answer of the survivors M B to a change of R: 23, 230, 2300 for a weak motion of r = 1e-4, 1e-6, 1e-8, so it grows like 1/sqrt(r). To a change of A: 0.7 at all three. *This is the stiffness that stopped the search.*

## The weakest motions by hand
Let one motion e have energy r, going to zero.
| Case | Its memory | Limit |
|---|---|---|
| **Fed by others:** S_ee stays while r goes to 0 | M e goes like sqrt(r) (C: |M e|/sqrt(r) = 1.27 at three sizes) | fades to zero smoothly; to leading order the cap of the others is the same problem without e (E: M e must vanish, as M S M <= R gives a zero there). Leaving e out is then right, with an error like sqrt(r/S_ee) |
| **Left to itself:** S_ee = g² r | M_ee = min(1, 1/g), whatever r is (C: 1 at g = 0.5, 0.5 at g = 2, at r = 1e-4 and 1e-8) | none: it keeps its memory down to r = 0 |

So the border's rule, "below it no memory", is the right limit for the first kind and wrong by order one for the second. That is the jump. The cap is unchanged when r and all it is fed scale together, so near r = 0 only ratios count.

## The equation
Unknowns A (one matrix per wave and block) and U. With T(tau) = G(tau) A, the survivors' factor:

    0 = L R + R L^H + Y + Y^H,   R = A A^H,   Y = int dtau [ F G^H + S A T^H ],   F from T_p A_p^H and T_q A_q^H

 - **E.** The same equation as (E1): nothing is added, and R >= 0 by construction. No negative average can occur, so Honorine's swing (negative, then without memory, then positive) can't start.
 - **E.** Survivors enter F and the last term, and are smooth in A. The bare memory G enters twice: in F G^H, and as the partner's answer G_p in S. There case two applies.
 - **How to measure it.** The balance goes in as A^-1 (balance) A^-H, a change as A -> (1 + E) A or A (1 + E): every motion in its own size. **Not** as (balance) A = 0: that has false solutions wherever a column of A is zero.
 - **G.** In a real steady state this isn't stiff: a weak motion's gain equals its loss, so gain over r is a loss rate, however small r is. **In my check (i) it is:** its made-up stirring had nothing to do with r. So (i) may be harder than a real state. This is no excuse for the miss; it says what to test.
 - **A isn't unique** (A times any unitary matrix gives the same R). That leaves directions without effect; GMRES passes over them. E hermitian removes most of them.

## In place of the border
Nothing but the machine's precision: r is known relative to itself while the entries of A are, so down to about 1e-30 of the largest and not 1e-16. That isn't a number of the closure. *Test:* the answer must not change when A is given in another frame or with a few digits less.

## What it needs, what it costs
1. **A cap solver in factors** for the case between, some motions cut and some not. The present one certifies against the largest motion, so it ends near 1e-13. **? The main open step.** (1) and (2) say what it must give; I have no closed formula between them.
2. Every motion takes part: all 29 of a block, not only those above the border. Perhaps 1.5 to 3 times the cap's time (G).
3. The exchange, the fading and the waves stay as they are. Real time needs the same change only in the cap and in what is stored.

## What would show that it is wrong
 - Cap: K above 1, or a cheaper allowed M found by chance search; the present solver, where both work, must agree.
 - Same small steady state as C7 (border 1e-6 and 1e-8 must close in on it).
 - Checks (i), (ii), and one more fixed beforehand: a steady state with many cut motions that isn't made up, as a late state of the stirred case at a higher Re_tau.
 - If Newton still stops there, the kinks or case two are the cause, and the border was only the first obstacle.

**Questions for Fitzwilliam:** (a) the cap in factors between (1) and (2); (b) is case two harmless in your joint solve, where the memory is part of the unknowns; (c) is anything wrong with the argument for "continuous for all R > 0"?
**Not claimed:** that form 1c has a steady state; anything on a flow; that nobody has done this (the polar formula is known from optimal transport between Gaussians; not searched).
