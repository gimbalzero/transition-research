**JUDGED (30 Dec 05:07 UTC; Oddfrid, [report](../../../judge/v7_fast_wall_flows_derivation.md), whose wordings bind): UNSOUND as worded. The answer is "not known", not "yes, with a price".** The text below is left as judged.
*May be said:* "HINT. For pair equations on paths that feel large swirls only through their gradients and hold no size, and IF a middle-layer state exists, is possible, isolated and fades fast enough: a large swirl's foot bends as b = 1/ln(1/(k y0)), and the slope under the outer region may miss its limit by C/ln(y/y0) + D/ln(h/y0), C and D unknown, possibly zero. No join was found on paper where a number must be chosen; whether one is needed isn't known."
*What broke:* (1) M rests on the second order of the foot, which our own check had said is not solved. (2) If C isn't zero, a wall layer solved once has no constant to hand over: the mismatch grows as ln ln of the height of the join. (3) "Each wave has one home" is contradicted by `log-layer/derivation.md`: small waves live at every height above. (4) The count for the averages isn't done. (5) The outer part of a boundary layer feels the speed at first order. *Not new:* b, M's form and the two logarithms are in `log-layer/nogo.md` S11 to S13.

# Fast wall flows from parts (Aldis, version 7; section 19)

## 0. What our record has
`push/log-layer/` (judged with limits): the height-only layer of form 1c is closed on paper; a wave p seen at y << 1/p has solutions 1 and ln y; partner sums force slope b = 0 there; a real wall forgets only as b = -a/ln(p y_v); never solved. Its unjudged `nogo.md` S13: kappa y U' = 1 + C/L + D/L_h. `pairs-high-speed/`: pairs at fixed places keep no wall layer if slips survive, so paths only here. `inner-limit/`, `which-limit/`: the limit on G is a matrix condition over all heights, its ruler unforced. `fast-sum/`, `pairs-between-walls/`, `wall-averages/`: cost and whole-channel programs, no split. **Not there:** the count at the joins, what passes, the order of the error. No paper read.

## 1. The parts
u_tau = 1, y0 = the wall's length (a number times nu/u_tau), h the outer size, L = ln(y/y0), L_h = ln(h/y0), eps = 1/L_h, about 1/ln Re_tau. Every part has the same equations: 0 = L R + R L^H + Y + Y^H (+ births), G on paths, products exact.

| Part | Scaling | Wall side | Far side | Gives |
|---|---|---|---|---|
| I viscous | y+, k+ ; total stress 1; half space, all wave sizes | u = 0 | joins II | B, y0, y0x, y0z |
| II height only | R = k^-2 r(ky, ky', angle), G = k g(k tau; ...), nu = 0, U' = 1/(kappa y) | slow waves put no stress (b = 0) | joins III | kappa, a_u, a_w |
| III outer | y/h, kh; stress 1 - y/h in ducts; nu = 0; small-wave end kh <= K, K taken to the limit | v = 0; slope b on u, w | centre or free edge | outer speed law |

a is the variance of slip per e-fold of wave size among waves much larger than y (ASSUMPTION that it levels off; the record's P).

**Each wave has one home, y about 1/k** (argued). Far above it dies (pressure, exp(-ky)); below, a foot reaches the wall. No join cuts a wave as big as the height; only feet cross.

## 2. What a large swirl does to the layers under it
It breaks one thing: **a wall condition free of speed.** No slip bends the foot, u = A [1 + b ln(ky)], b = 1/ln(1/(k y0)). Along paths the uniform slip does nothing (exact). Its slow change in plane and time, its pressure gradient, the v that continuity forces and the noise small swirls feed back are powers of ky or y/h. **The slope b A / y stays**, on u and w, like a random mean shear.

A pair equation is linear in a large partner's R_p, and that partner acts only through gradients. So all it can ask of the large swirls is one matrix:

    M_ij(y) = y^2 < d_y u_i d_y u_j >, waves larger than y  =  a_ij (1/L - 1/L_h)

finite as h grows. Small to large passes the foot's stress law b(k). Nothing else. (ESTIMATE: orders of size; the path integrals over age aren't checked.)

## 3. Joins: conditions against free constants

| Join | What is free | What fixes it |
|---|---|---|
| mean, I-II | the added speed B | continuity of U (1 : 1). kappa is not free: I's far field obeys II's equations |
| mean, II-III | the centre or edge speed | continuity of U (1 : 1) |
| slow wave, each of u, w | two coefficients (of 1 and ln y) | the wall's relation b (1) and the outer amplitude A (1) |
| its v; its averages; its G | nothing new: v = -ik (integral of u); R = <A A^H> (1 + b ln)(1 + b ln)'; G leaves a slip alone up to age about y, then has the same foot | |
| statistics of I or III against II, as powers y^s | s not 0: set by the solve of the part on that side | s = 0: 1 and ln y only **if no other mode with Re s = 0 exists**. Not computed. One more would be an unforced constant, and the answer would be "no" |

With the limit conditions (b = 0, M = 0) the parts are independent. With real speed they are not: II and I at height y carry M = a/L - a/L_h, and III's wall carries b. So kappa y U' = 1 + C/L + D/L_h: the slope still knows the wall (C) and the outer size (D). C is the response of II to M and b; D's part from missing larger waves is minus C's part from M.

**First order costs nothing new.** For every wave with kh about 1, b = eps + O(eps^2), whatever y0; waves of size h add to M only eps^2. So under the outer region the first correction is the same in pipe, channel and boundary layer and needs only a and ln Re_tau: two linear solves about II (to M, to b) and one about III (to b), each once.

**Two hand checks.** (1) Toy foot: (y u')' - k^2 y u = -f(ky), u(y0) = 0 has u = u0 - u0(0) K0(ky)/K0(k y0), u0 free of wall flux, K0(z) = ln(2/z) - .577 + ... So u0 alone errs by eps, u0 - eps u0(0) K0 by eps^2, the wall relation kept whole by (k y0)^2. (2) a times the integral of dL/L^2 from L to L_h is a (1/L - 1/L_h); a factor q in h moves it by a ln q / L_h^2.

## 4. Error, and kinds of flow

| What is done | Error | at Re_tau 5000 / 165,700, times an unknown factor |
|---|---|---|
| parts with b = 0, M = 0, left separate | **1/ln** | .12 / .083 |
| plus the linear corrections | 1/ln^2 | .014 / .007 |
| b(k) and M passed whole, parts solved in turn | a power of y0/h; exponent not computed | |

The cost of every line is free of Re_tau: cuts in kh, k+ and y+ are numerical limits. Line 3 needs a solve at each speed, of fixed size. I's top must be given M(y_top) = a/ln(y_top/y0), or its own error there is a log too.

- **Pipe and channel** differ only inside III (waves round the axis and curvature; two walls). Same in kind.
- **Boundary layer differs in kind** (HINT): d delta/dx is about u_tau/U_e, so in a frame moving at U_e the layer grows by order one in the time of its own swirls. III is then a similar solution growing in time, with two-time averages that never settle, not a steady parallel one. I and II are unchanged to the orders above. A pressure gradient adds a number to III's list, given by the flow.

## 5. Choices, and the answer

| Choice | What forces it |
|---|---|
| three parts, no dividing height | two lengths, y0 and h; each wave has one home. Composite = I + III minus the common part II; no cut height enters |
| b = 0 in II | convergence of partner sums (record: an argument, not a proof) |
| b at real speed | no slip and friction on slow waves; y0 from I |
| which length is h | nothing at second order; fix it by the geometry before any result |
| expand in eps, or pass whole | numerical: the first is a truncation, reported with its order |
| end of III's small waves | numerical limit; its drain is the same equation's round range |
| which solution of II (rest is one; flat families exist) | **nothing yet: gap** |
| the limit on G, where one is used | **nothing** (record). The joins add no choice; they inherit this one |

**Answer: yes, with a price.** A fast wall flow can be put together from I and II solved once (II with two linear responses) and an outer part per geometry, with no constant chosen at any join. The parts are not independent: the slow waves' foot b and the large-swirl shear M pass between them, both given by the equation. Left separate they err as 1/ln; one linear step gives 1/ln^2.

**Conditions.** (1) II has a solution, isolated, with no further mode at Re s = 0. (2) Friction on a slow wave is positive (positive made-up states can break it). (3) Memories converge over ages. (4) a levels off and is finite. (5) The limit on G, a condition over all heights at once, changes one region by no more than a power when the other changes. (6) Everything about waves with ky about 1 at a join rests on the home rule, argued not proven.
**Not claimed:** any part solved; any size of C, D, a, y0; anything about real turbulence.

**Cheapest calculation that could refute it** (condition 5; made-up states, no solve). One large wave on a wall net with foot A(1 + b ln y). Apply the existing limit over all heights; then change only the lowest heights, inside thickness d. Line, to be pushed first: the change of the survivors above 4d, measured relative to R there, falls by at least 1.4 at each of three halvings of d. A plateau refutes "nothing else crosses". For a form with no limit, the same test on exchange and fading: what a partner p << 1/y adds must be b^2 |A|^2 times a fixed operator, with a remainder that falls as a power of py.

## Lab book entry
### Can a fast wall flow be put together from parts solved once? (Aldis, 30 December 2026)
**Question.** For pair equations on paths, is anything unforced at the joins? **Reasoning.** Each wave lives at y about 1/k; below, only its foot A(1 + b ln ky). Paths drop the slip; pair equations are linear in a large partner, so only M = a (1/L - 1/L_h) crosses downward and b upward.
**Outcome.** Yes with a price, under six conditions: separate parts err as 1/ln Re_tau; a linear step leaves 1/ln^2. **Label.** HINT, by hand, unjudged.
**What broke.** "Solved once and left alone": a no-slip wall is forgotten only as a logarithm. **Taught.** A log error linear in known things costs one linear solve, not a new solve per speed.
**Not checked.** Modes at Re s = 0; the limit's locality; ages; the boundary layer beyond scaling.
