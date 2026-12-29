# Does the longer list of exact demands leave the swirls' exchange any freedom? (Solvor, 29 December 2026)
**UNJUDGED.** The question left open in [let_go.md](let_go.md). Paper only.

**Setting.** u = U + u', U the mean over x, its equation exact. The waves obey the exact linear equation about U plus an exchange M[u'] in place of the true N[u']. Both are free of divergence and have no flow through walls. D = M - N.

## A. Kelvin's theorem alone leaves nothing
Demand: round every closed loop carried by u, the circulation of u changes only by viscosity and the force, as in the real flow.
1. For the full equations the rate is the loop integral of (viscous term + force). With M in place of N it gains the loop integral of D.
2. This is zero for every loop only if curl D = 0 and D = grad f. As div D = 0 with no flow through the walls, D = 0, but for a uniform push along x or z; D holds no mean over x, and the mean flow's own balance fixes the one along z.
3. So M = N: **the full equations.** This holds for any M, also one with memory or not quadratic.

## B. Turning about the wall normal, for quadratic exchanges
Demands: (a) terms with U in them are exact; (b) the rule reads the same after any turn about the wall normal; (c) M is a sum over trios of waves, with coefficients that depend only on the trio (and heights).
1. (a) fixes the coefficient of every trio with a leg that doesn't vary along x.
2. Any trio can be turned until one leg doesn't vary along x. By (b) its coefficient is then the exact one.
3. So M = N again. The same argument covers the made-up family of let_go.md: c = 1.

It needs a layer without ends; a periodic box allows few turns.

## What follows, if it holds
An equation for **moving waves** that meets the whole list is the full flow. Each reduced one breaks Kelvin's theorem in single motions, the restricted model included. So the list can't be used to find a cheaper moving model; it can only say what such a model breaks.

## Where it doesn't reach
- **Averages.** A rule for averages has no single motions to test, and what Kelvin's theorem demands of averages is another matter: our book holds one judged try, the renaming rule for rings of pairs, which didn't settle the rings by itself (`../../theory_book/README.md`). The candidate of page.md section 3 and version 2's pairs are of this kind. Nothing here says they are free of choices, or wrong.
- **B falls** if the special direction is taken from the state (along the mean flow, say) and not fixed in the rule, or if M isn't quadratic. A doesn't.
- Whether it is right to demand Kelvin's theorem of a model of motions whose averages alone we want: a choice. Without it, and with loophole B, the question stays open.
- Nothing about T, or about how much the mean flow would feel.

**Searched in our own record:** Kelvin's theorem, circulation, renaming rule, turning about the wall normal. Hits: the renaming rule for rings (above), `../../judge/v4_letting_go_derivation.md`. This argument isn't there.
