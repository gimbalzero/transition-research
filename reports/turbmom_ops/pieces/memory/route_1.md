# Route 1 by hand: what three swirls share (2026-12-25, paper, unjudged)

Claim and outline: [routes.md](routes.md). **Statements 1 to 4 were written before the check was run.** Results go below the line.

## The operator
T_abc(k,p,q) = <u_a(k) u_b(p) u_c(q)>, k + p + q = 0. A stirring wave a(m) acts on one member by the exact linear motion with pressure:
 L(k;m) u = -i P(k) [ (a.k) u + a (m.u) ], u taken at k - m.
To second order, with <a a*> = r(m) P(m) and w_m the time for which this stirring lasts:
 dT/dt = source + sum over m of w_m [ sum_i L_i(m) L_i(-m) T(k,p,q) + sum_(i not j) L_i(m) L_j(-m) T(shifted) ],
shifted: member i at its wave minus m, member j plus m, the third unchanged. The i = j part is the loss of the older theories in fixed axes.

## Statements to check
1. **Carrying.** For m to zero the i = j and i not j parts cancel. Without the shared part the loss stays finite there, (a.k)² + (a.p)² + (a.q)²; with it, what remains falls at least as m² (a gradient).
2. **Turning by a large swirl** costs nothing: for a uniform turning gradient the summed first-order action on the isotropic source is zero.
3. **Straining by a large swirl** isn't zero on the source, as said beforehand: it spreads T.
4. **The source is exactly zero for three equal sizes,** since b_k + b_p + b_q = 0 there meets equal energies. Then form (b) of the outline, the operator's mean value on the source divided by the source's own size, has no value at the equal triad and none to trust near it.

If 4 holds, form (b) is out as written, by its own definition, whatever its Ko would be. Equal triads are then fed only by their neighbours, and only form (a), T solved over all shapes, is left.

---
## Result

Screen-grade, unjudged, by the maker. Script and log: `validation/turbmom_v2_memory_route1.py`.

| Statement | Result |
|---|---|
| 1. Carrying cancels | holds: without the shared part the loss stays at 0.66; with it, it falls as m² |
| 2. Turning by a large swirl costs nothing | **FAILS.** It moves the source at about a fifth of the rate of straining |
| 3. Straining spreads T | holds |
| 4. Source zero for three equal sizes | holds, to rounding. One side 10% longer: already 10% of its parts |

**Why 2 is wrong.** I mixed up an observer who turns with a swirl that turns. An observer changes nothing (control added afterwards: zero to rounding, see the log). Fluid that really turns acts on the small swirls inside it through the Coriolis part, and that is
exact motion, not an illusion. Their round two-point average doesn't notice at first order; their joint correlation does. The sentence "turning by a large swirl costs nothing" in [routes.md](routes.md) is withdrawn. The claim of the route changes with it:
what is shared *moves* the correlation without ending it in one single flow, but only plain carrying drops out altogether.

**Form (b) is out as written**, by statement 4. Left is form (a): T over all triad shapes, with equal triads fed by their neighbours. So on this route no triad has a time of its own. That matters for piece 2 and for cost between walls.

**Open before form (a) can be computed**
1. The time w_m for which a stirring wave lasts, *as felt by the triad*. In fixed axes the stirring wave is itself swept along by larger ones, together with the triad. Counting that as loss would bring the old error back by the side door. It needs the shared terms of four swirls, or a stated choice.
2. Energy: form (a) gives T, and any T of a real triad conserves. That the averages stay possible isn't shown.
3. Four functions of the triad's shape (mirror symmetry, round state), solved together. Size of the job: about a minute, by estimate only.
Predictions of [routes.md](routes.md) for Ko, C1 and C2 stand and will be tested on form (a), not on a repair of (b).
