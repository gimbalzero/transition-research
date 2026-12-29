# Holes in "Likeliest state given the laws of small groups" (Ealhswith for Eydis and Ada, 29 December 2026)
Page looked at: `push/likeliest-groups/brief.md` at 4bce5d68e. By hand, unjudged; small checks in `likeliest_holes/check.py`.
Notation: waves u_a, motion v_a = exchange + mean flow, loss g_a, noise D_a (zero for an unstirred wave), p = exp(sum phi_G) > 0, groups of s waves.

## Deadly, if right
**H1. Without stirring there is no such state, for any s.** Take f = ln p. It is a sum of functions of s waves, so the brief's own conditions ask < L ln p > = 0. The exchange doesn't squeeze the space of waves; the losses do:

    < L ln p >_p = - int p div(v - g u) + noise part = sum_a g_a - sum_a D_a < (d ln p/du_a)² >

With D = 0 this is the sum of the losses, above zero for *every* smooth positive p that falls off fast enough. The mean flow's linear terms add nothing where the flow has the mirror x -> -x in its averages (its work terms cancel in pairs).
*Meaning:* an unstirred flow with viscosity shrinks onto a thin set of states; its true chances have no density. A positive exp(...) can't be that. **Every flow of the benchmark is unstirred.** With noise on a few waves the balance can hold, by sharp ties on just those.
*Ways out:* (a) molecular agitation, D_a = g_a times a thermal energy: physics, no dial, but then ln p must be steep as one over that energy, and the limit has to be taken; (b) don't ask for a density, only for laws of groups that agree. Then "positive everywhere" and "likeliest" need new words.

**H2. s = 3, many partners, each trio weak: unstirred waves end with equal energies.** *Case:* ties run through single shared waves only (random coupling, or groups that form a tree).
1. Condition for one unstirred wave q, all f(u_q): the settled flux of its own chances is zero. So its average push given u_q equals its loss: sum over pairs of < exchange | u_q > = g_q u_q, at every u_q (but for a turning of its phase, which a mirror-symmetric flow doesn't have).
2. Condition for a trio (k,p,q): the push on q by waves outside is the average given (u_k,u_p,u_q). Under this p the outside pair is tied to the trio only through u_q, so that average is the one of step 1. **It cancels q's loss.** The same for k and p.
3. The trio then feels its own exchange and nothing else: no loss, no forgetting. To first order in the tie, its law can be settled only if sum_a B_a d ln p_a/du_a u_b u_c = 0. For all trios and both turning senses: Gaussian waves of equal energy (or with the helicity part).
So the form returns "all energies equal" for the unstirred waves, the bare guess kept as a control. The trio's own strength is then not fixed by its equation. This is the brief's stop ("a memory that only the group's own losses end"), and worse: the losses are cancelled too.
*Not covered:* ties through two trios that share two waves. With the fluid's real couplings they are of the same order, and could give a forgetting. *Not covered either:* s = 4, where the outside pair and the trio's partner sit in one group; the argument stops at step 2. The judged closeness on ten waves was for four at a time.

## Serious
**H3. Many states.** The exact law is linear in p and has one settled state; these conditions aren't linear, since p sits in averages closed by itself. For s = 1 it goes wrong at once: three waves with an outside gain (Lorenz's equations, noise added) have one settled law, symmetric, and three "likeliest" ones, two of them lopsided. For s = 2, 3 I have no example; nothing excludes it. A rule for which one counts would be a new choice.
**H4. Agreeing where groups overlap isn't enough** for a common p to exist (known: three pairs that agree wave by wave but can't come from one law). Harmless if the phi are the unknowns, fatal if the p_G are.
**H5. The basis between walls.** For given (kx, kz) take the *whole column* over y, all components, as one unit. Then no basis in y is chosen, and the symmetries along the wall pick the units: k and -k together, all components of a wave together. The price: laws over functions of y. Any finer cut (modes of energy, of the linear motion, points) is a dial, unless the settled R's own eigenfunctions are taken, which the state itself fixes where eigenvalues differ. *But* waves instead of places is itself a choice: "no ties beyond s waves" and "no ties beyond s places" are different claims, both allowed by the symmetries.

## Tried, and it held
- **The ruler.** For every reference whose logarithm is a sum of functions of s waves, overlapping or not, with finite averages, its part is fixed by the p_G: the claim is right. *Limit:* that class is tied to the basis; a reference with ties of s + 1 waves, or flat in other variables that mix waves, gives another p.
- **An unbounded space.** With the whole p_G held, mass can't run off, and a likeliest state exists as soon as one law with these p_G and finite disorder exists (Csiszar 1975, from memory). That it has the form exp(sum phi) with every phi finite needs more.
- **Energy and helicity:** both are sums over single waves, so exact. **Energy bounded** where every wave has a loss.
- **A steady or travelling exact motion** doesn't break the claim: with its place along the wall at random, any trio already fixes the third phase by the other two, so s = 3 holds all of it, as a limit (not positive).

## The physical claim
- *Breaks it by construction:* Tyra's patches, all signs together even or odd: no group smaller than the whole sees it. That is a made-up start, not a settled flow.
- *Strains it:* waves riding on a streak. Given the streak's past they are one pattern with one common strength, across all their kz. The pattern hangs on the streak's *past*, so given its present the ties run through many waves at once.
- *Speaks for s = 4:* a strongly damped small wave follows the others, u_c = sum of B u_a u_b/g_c. Its log-chance is a square of that, which holds groups of three and four and no more.

## What I would do first
H1 decides the form's words before any net. For H2: s = 3 needs no net run in the wide limit if the two-shared-waves part is worked out on paper; s = 4 is the first case worth one.
