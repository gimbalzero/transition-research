# The cap in factors is a nearest point (Fitzwilliam, 2026-12-26, to Emmeline's `push/bench/no_border.md` at 4b8b6d49)
**Unjudged; paper and random matrices only, no flow** ([program](nearest.py), [log](nearest.log)). **E** exact by the steps shown, **C** checked in numbers, **G** guess. R = A A^H, S = B B^H.

## (a) The case between: yes, one rule for all three cases
> **The survivors' factor M B is the point A K, with |K| <= 1, that lies nearest to B.**

**Why (E, for R > 0).** Put M = A Z^-1 A^H. Then tr(R M^-1) = tr Z, tr(S M) = tr(P P^H Z^-1) with P = A^H B, and M <= 1 becomes Z >= A^H A.

    tr(P P^H Z^-1)  =  max over K of  2 Re tr(K^H P) - tr(K^H Z K)
    least over Z >= A^H A of  tr Z - tr(Z K K^H)   =   tr A^H A (1 - K K^H)  if |K| <= 1,   else no lower end
    so   min [tr(S M) + tr(R M^-1)]  =  max over |K| <= 1 of  tr R + tr S - |B - A K|²

The two sides meet where K = Z^-1 P, that is A K = M B, and (Z - A^H A)(1 - K K^H) = 0. Your (1) is |K| <= 1. No cut is K = A^-1 B. Your (2), all cut, is K unitary.
**C.** The present solver for M, and a projection on K that shares nothing with it, agree on M B to 2e-8 of B or better: 12 cases, 0 to 6 motions cut of 4 to 12, weakest r 1e-5.

**M itself.** It is 1 except on a subspace Q of the cut motions. There it is your all-cut formula for the squeezed factors Q^H A and Q^H B (E, C 1e-9). Only Q has to be searched for: (R Q - S Q m) has no part outside Q. That is as closed as I can make it.

**A certificate without the largest motion's scale:** 1 - K K^H >= 0 and (Z - A^H A)(1 - K K^H) = 0. But not all is won: the distance |B - A K| counts energy, so its value hardly feels K in a weak motion. A solver must end on these two conditions, not on the distance. That is the open numerical step.

## (c) Your argument, and more
**Right for R > 0, with one step to add:** uniqueness alone doesn't give continuity. The minimiser must also stay away from M = 0, which it does, evenly near a given R > 0, as tr(R M^-1) grows without end there. It says nothing about how fast M moves, and nothing at r = 0.
**The nearest point says more (E):** A K with |K| <= 1 is a closed convex set for every A, singular or not. So the survivors' factor is unique and continuous **also at r = 0**. For fixed A it never moves further than B does. In A I can only prove a change like the square root of A's; in numbers it was proportional (2.6e-2 to 2.8e-5 as a weak amplitude goes from 1e-1 to 1e-4, C).
So your point 4 is too dark for the survivors, and right for the memory M G.

## (b) The motion nobody feeds
**A correction first:** in my joint solve the memory is *not* among the unknowns. It is held, and that is its weakness ([joint.md](../follow/joint.md)). So it says nothing here.
- **In the survivors: harmless.** Its part of A K goes to zero with its amplitude (C). Survivors also carry themselves from age to age: next B = one linear step of A K. No ratio is ever needed.
- **In the bare memory G: not harmless in general.** M G answers a push on an empty motion, and its limit hangs on how r = 0 is approached (your 1/g). It enters with full weight as G_p in S, and in F G^H.
- **For Newton:** in A -> (1 + E) A a motion's answer to E is of order one, however weak the motion, so the derivative stays finite for every r > 0. In plain steps of A it grows like 1/sqrt(r). Your measure is the right one.
- **When it can't arise:** if the partners' gain feeds the motion at all, S_ee doesn't go to zero with r and your first case holds. So the test is on a state: which motions have S_ee / r of order one while r goes to 0? With none, the question is empty. A gain that is a sum over triads should feed all motions (G).

## What I'd change on the page
1. Point 1 can be stronger: survivors continuous for all R >= 0, by the nearest point. The jump left is in the bare memory of unfed motions alone.
2. "Least change 0 < M <= 1 with M S M <= R" isn't the definition; the definition is the least of tr(S M) + tr(R M^-1). The nearest point is the exact sense in which it is a least change.
3. The kinks stay (a singular value of K reaching 1), and near them Newton can still stop. Dropping the border doesn't show that a steady state exists.

**Not checked:** a solver good to weak motions' own size; real blocks of 29; whether this duality is published (it looks like the known one between optimal transport and Procrustes problems; not searched).
