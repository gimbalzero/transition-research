# When the reference drops out: whole joint laws instead of lists of averages (Eydis)
**JUDGED: parts 1 to 3 sound with limits ([Osthryth](../../judge/push_v8_hand_results_derivation.md), whose wordings bind). Written 29 December 2026, while the test in [lines.md](lines.md) was still running.** Not an equation. Novelty unsearched; I expect the parts to be known (Markov fields; domain decomposition).

**In words.** A list of averages leaves gaps, and the reference fills them. Give instead the whole joint law of neighbours, and the likeliest continuation no longer asks for a reference. For flow between walls the right neighbours are layers, and what two layers share is only what happens on the plane between them.

**1. The reference drops out.** Three groups 1, 2, 3; given are the joint laws p12 and p23, agreeing on p2. Put q = p12 p23/p2. For any reference r in which 1 and 3 share nothing beyond 2,

    D(p|r) = D(p|q) + <ln q/r>_p,   ln q/r = (function of 1,2) + (function of 2,3)

so the last term is fixed by what is given, and p = q is the only least one, *whatever r is.* The condition on r is needed: a reference with its own tie between 1 and 3 would show.

**2. For the fluid this isn't a guess but exact on a local net at fixed driving, if the groups are histories.** Take the velocity *and the pull (stress and pressure)* on one plane y = Y, over all time and along the whole plane: S. Below and above, the equations with molecular agitation (local, no memory) are driven by agitation that has nothing in common on the two sides. Given S, the flow below obeys its own equations with S as its edge, the flow above likewise. So, starts forgotten,

    P[below, above | S] = P[below | S] P[above | S]

*Limits (judge):* a net with local differences, since agitated flow without a smallest size isn't defined; pressure gradient or wall speeds held. **At fixed flow rate it fails:** the pressure gradient then ties the two sides together. One steady state assumed.
*What must be in S:* on a net, velocity on as many planes as the difference scheme reaches; pressure is global and enters through the pull. The pull includes the agitation's own part. Velocity at one instant isn't enough.

**3. What it would ask of a law.** Let W_b[S] and W_a[S] be the weights with which the flow below and above can live with S. Then P[S] = W_b[S] W_a[S], and carrying a plane from Y to l Y is a fixed linear operation K_l on weights, given by exact motion in the layer between. Where height is the only size, I conjecture that K_l carries W_b into itself after rescaling by y and u_tau and a shift by the velocity difference, which is itself the unknown. Whether such a fixed point exists, is single or attracts isn't shown, so nothing is claimed on the log slope.

**4. What is missing, plainly.**
- W lives on histories of a whole plane: nothing here can be computed. It is a restatement, as exact and as heavy as the motion.
- Every closing step (W Gaussian, say) is again a guess. The only honest use I see: exact motion in a layer, edges drawn from the likeliest law with the right averages, and the layer made thicker until the edges' law stops mattering. That makes the guess a numerical limit, but costs a simulation of the layer, small swirls included.
- Large swirls cross many layers; whether the edges' law fades with thickness isn't known, and slips forget a no-slip wall only as 1/ln.
- Follows real motion, so it touches version 3; the counting by size touches version 5.

**What would stop it:** a fault in 2 (what S must hold); or edges that never stop mattering. **Cheapest test:** a chain of swirls coupled to neighbours only, exact draws of the whole against a middle piece with likeliest edges, longer and longer pieces.

## 5. What is published, and what I decide (29 December 2026)
[Ingrith's search](../../prior_art_reports/v8_plane_histories_before.md): parts 1 and 2 are known (N1), and weights over histories have been computed on chains and graphs with few states a site. Not found for any fluid.
**Decision: PARKED as an equation, kept as a yardstick.** Not declared dead. Reasons: (a) a plane of fluid has too many waves for such weights (Ingrith's count, untested); (b) a layer run with matched edges is a simulation, and the nearest one published had to be given the velocity difference, which is what we want to know; (c) a chain with neighbours only would work and tell us nothing on planes, so by our rule it isn't run.
**Would reopen it:** a way to write the weight of a plane's history with few numbers that follows from the equations and isn't pairs again.
