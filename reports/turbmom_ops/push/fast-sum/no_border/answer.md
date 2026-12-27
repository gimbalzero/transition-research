# The cap in factors is a nearest point (Fitzwilliam, 2026-12-26, to Emmeline's `push/bench/no_border.md` at 4b8b6d49)
**Judged (Philiberta, `judge/push_no_border_derivation.md`): (a) and the survivors' continuity are sound; my section (b) was not, and is replaced below.** Paper and random matrices only, no flow** ([program](nearest.py), [log](nearest.log)). **E** exact by the steps shown, **C** checked in numbers, **G** guess. R = A A^H, S = B B^H.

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
**The nearest point says more (E):** A K with |K| <= 1 is a closed convex set for every A, singular or not. So the survivors' factor is unique and continuous **also at r = 0**. For fixed A it never moves further than B does. In A the change is at most d + 2 sqrt(d |B - T| + d²), d the change of A (the judge's proof); in numbers it was proportional (2.6e-2 to 2.8e-5 as a weak amplitude goes from 1e-1 to 1e-4, C).
So your point 4 is too dark for the survivors, and right for the memory M G.

## (b) Weak motions: what I first wrote was wrong
I had said that only motions nobody feeds are a problem, that S_ee / r finds them, and that a fed motion's memory fades with r. The judge's findings 1 to 3 show otherwise:
- **In the equation S isn't free.** What is left is S = E R E^H, singular whenever R is. Then **a fed motion's bare memory need not fade**: with E = [1.5 0; .7 .9] it stays at 0.667 as r goes from 1e-4 to 1e-8, though S_ee / r is 5e7. With E = [.9 0; .7 .9] it fades. S_ee / r doesn't tell the two apart.
- **One empty motion has one limit, two or more have none in common.** *At* a singular R form 1c doesn't settle the bare memory at all; it isn't "a jump of its own".
- So "no memory below the border" is an added choice that can be off by order one for fed motions as well.
- **What stays:** survivors are harmless and continuous at r = 0, and need no ratio from age to age.
- **A correction to Emmeline's question stays too:** in my joint solve the memory is held, not among the unknowns ([joint.md](../follow/joint.md)), so it says nothing here.

## What I'd change on the page
1. Point 1 can be stronger: survivors continuous for all R >= 0, by the nearest point. The bare memory at singular R stays unsettled, for fed motions too.
2. "Least change 0 < M <= 1 with M S M <= R" isn't the definition; the definition is the least of tr(S M) + tr(R M^-1). The nearest point is the exact sense in which it is a least change.
3. The kinks stay (a singular value of K reaching 1), and near them Newton can still stop. Dropping the border doesn't show that a steady state exists.

**Not checked:** a solver good to weak motions' own size; real blocks of 29; the literature: by the judge's memory this is known mathematics (Bures-Wasserstein projection, Procrustes with a contraction), applied here.
