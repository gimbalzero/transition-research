# Form 1c's steady equation without the border's jump: on paper (Emmeline and Fitzwilliam, 26 December, second version 16:00 UTC)
**Unjudged. Asked by Ada.** Fitzwilliam's part, with the proof: `push/fast-sum/no_border/answer.md` on `claude/push-fast-sum` (85d5814a), marked (F). Emmeline went through that proof line by line and tested it with a third program; no fault found. Nothing was solved for a flow. The algebra was checked on random matrices only (`validation/turbmom_v2_bench_factors.py/.log`). Marks: **E** exact, **C** checked in numbers, **G** guess, **?** open.

## The answer in five lines
1. **Yes, the border can go, with no new number.** It is only there because the averages are stored as a matrix R. Stored as a factor, R = A A^H, every motion can be kept.
2. **In factors the cap has one short form, for none, some or all cut (F): the survivors are the point A K, |K| <= 1, nearest to what linear motion and fading left.** They move continuously with A, also where a motion is empty.
3. What was called stiff is a square root: a weak motion's memory goes like sqrt(r), r its energy. In A it is a straight line.
4. **One jump is left, and it is form 1c's own:** the bare memory of a motion that nobody feeds depends on ratios, not on r, so it has no single value at r = 0. For every r > 0 it is continuous.
5. Kinks stay, where a motion begins to be cut. That Newton then succeeds is a guess.

## The cap in factors
B = what is left of A at some age before the cap, S = B B^H. The cap is the M with the least tr(S M) + tr(R M^-1) over 0 < M <= 1; it gives M S M <= R.
 - **(0) E, C (F). M B = A K is the point nearest to B among all A K with |K| <= 1.** *In three lines:* put M = A Z^-1 A^H; then the least of tr(S M) + tr(R M^-1) over 0 < M <= 1 equals the largest of tr R + tr S - |B - A K|² over |K| <= 1, and the two meet where A K = M B. (Max and min may be exchanged: for R > 0 the K that matters is bounded, since Z >= A^H A.) This least sum is the definition of the cap. Nearest points of a closed convex set are unique, so the survivors are too, for R > 0 and at r = 0; for fixed A they never move further than B does.
 - **What it means (E).** |K| <= 1 says exactly that the averages at birth, at the present, and between the two can belong together: the joint matrix [R, C; C^H, R'] with C = A K A'^H has no negative average. **So the cap is the smallest change of the survivors, measured in energy, that keeps birth and present possible together.** Only for pairs of one birth and the present; nothing is said of three times at once.
 - **(1) E, C.** M S M <= A A^H holds exactly when **M B = A K with |K| <= 1** (Douglas). The survivors' factor is A times a contraction. K is the natural certificate: it treats a motion of size 1e-12 like one of size 1, and it isn't limited by the largest.
 - **(2) E, C.** If everything is cut, M S M = R, and **M B = A U, with U the unitary factor of A^H B** (polar decomposition). *Why:* M = A U B^-1 is hermitian and positive, because B^H A U = (B^H A A^H B)^1/2 is.
 - **(3) C.** Answer of the survivors M B to a change of R: 23, 230, 2300 for a weak motion of r = 1e-4, 1e-6, 1e-8, so it grows like 1/sqrt(r). To a change of A: 0.7 at all three. *Likely the stiffness that stopped the search; not shown.*

**M itself,** needed where the bare memory enters, is 1 except on the space of the cut motions, where (2) holds for the factors squeezed to it (F: E, C).
**Kinks:** where a size of K reaches 1.

## The weakest motions by hand
Let one motion e have energy r, going to zero.
| Case | Its memory | Limit |
|---|---|---|
| **Fed by others:** S_ee stays while r goes to 0 | M e goes like sqrt(r) (C: its size over sqrt(r) is 1.27 at three sizes) | fades to zero smoothly; to leading order the cap of the others is the same problem without e (E: M e must vanish, as M S M <= R gives a zero there). Leaving e out is then right, with an error like sqrt(r/S_ee) |
| **Left to itself:** S_ee = g² r | M_ee = min(1, 1/g), whatever r is (C: 1 at g = 0.5, 0.5 at g = 2, at r = 1e-4 and 1e-8) | none: it keeps its memory down to r = 0 |

So the border's rule, "below it no memory", is the right limit for the first kind and wrong by order one for the second. That is the jump. The cap is unchanged when r and all it is fed scale together, so near r = 0 only ratios count.

## The equation
Unknowns A (one matrix per wave and block) and U. With T(tau) = G(tau) A, the survivors' factor:

    0 = L R + R L^H + Y + Y^H,   R = A A^H,   Y = int dtau [ F G^H + S A T^H ],   F from T_p A_p^H and T_q A_q^H

 - **E.** The same equation as (E1): nothing is added, and R >= 0 by construction. No negative average can occur, so Honorine's swing (negative, then without memory, then positive) can't start.
 - **E.** Survivors enter F and the last term, and are smooth in A. The bare memory G enters twice: in F G^H, and as the partner's answer G_p in S. There case two applies.
 - **When does case two arise? (F)** Only for motions with S_ee/r of order one while r goes to 0. If the partners' gain feeds a motion at all, it is of the first kind. That a sum over trios feeds every motion is a guess; it can be tested on a state.
 - **How to measure it.** The balance goes in as A^-1 (balance) A^-H, a change as A -> (1 + E) A or A (1 + E): every motion in its own size. **Not** as (balance) A = 0: that has false solutions wherever a column of A is zero.
 - **G.** In a real steady state this isn't stiff: a weak motion's gain equals its loss, so gain over r is a loss rate, however small r is. **In my check (i) it is:** its made-up stirring had nothing to do with r. So (i) may be harder than a real state. This is no excuse for the miss; it says what to test.
 - **A isn't unique** (A times any unitary matrix gives the same R). That leaves directions without effect; GMRES passes over them. E hermitian removes most of them.

## In place of the border
Nothing but the machine's precision: r is known relative to itself while the entries of A are, so down to about 1e-30 of the largest and not 1e-16. That isn't a number of the closure. *Test:* the answer must not change when A is given in another frame or with a few digits less.

## What it needs, what it costs
1. **A cap solver that is right in every motion's own size.** *What* it must give is settled by (0). The present one certifies against the largest motion, so it ends near 1e-13; and the distance |B - A K| counts energy, so it hardly feels K in a weak motion. It must end on 1 - K K^H >= 0 and (Z - A^H A)(1 - K K^H) = 0 (F). **? The open step now is numerical, not one of form.**
2. Every motion takes part: all 29 of a block, not only those above the border. Perhaps 1.5 to 3 times the cap's time (G).
3. The exchange, the fading and the waves stay as they are. Real time needs the same change only in the cap and in what is stored.

## What would show that it is wrong
 - Cap: K above 1, or a nearer allowed point found by chance search; the present solver, where both work, must agree (it does on 12 random cases of Fitzwilliam's and 9 of mine, 0 to 6 motions cut).
 - Same small steady state as C7 (border 1e-6 and 1e-8 must close in on it).
 - Checks (i), (ii), and one more fixed beforehand: a steady state with many cut motions that isn't made up, as a late state of the stirred case at a higher Re_tau.
 - If Newton still stops there, the kinks or case two are the cause, and the border was only the first obstacle.

**Corrected from the first version.** (a) It had no form for the case between; (0) is that. (b) It said the cap itself has no limit at r = 0 for an unfed motion; true of the memory, not of the survivors. (c) "Unique, so continuous" lacked a step: the minimiser must stay away from M = 0, which it does for R > 0 because tr(R M^-1) grows without end there (F). (d) Fitzwilliam's joint solve holds the memory, so it is no evidence on the unfed motion.

**Not claimed:** that form 1c has a steady state; anything on a flow; that nobody has done this (the polar formula is known from optimal transport between Gaussians; not searched).
