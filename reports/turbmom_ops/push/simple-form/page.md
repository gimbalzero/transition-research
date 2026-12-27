# Linear motion + pressure forgetting + cap between walls: what it is, what it gives up (Swantje, 27 December 2026)
**HINT: one hand, unjudged. Averages made up, 3 to 18 motions a kind, no line fixed beforehand, no flow solved.** Read at 011cceef.

1. **It is form 1c with one change:** partners push with C = G R instead of A R A^H. In a box that is Ottilia's core 1. Between walls, same steady averages: no difference without main flow; in the exchange 1 to 8% at nu .02, 3 to 15% at .002. What counted against 1c counts here.
2. **The change costs something new.** 1c's h is a square and can only make a swirl forget. This h has no sign: lifted streaks can *feed* other waves through it. With the true wall pressure and nu .002, **its memory doesn't end** in a sheared made-up state, at three mode numbers, cap on; 1c's does.
3. One sentence yields h without S, Z, D, F, but it is false wherever shear times lifetime isn't small, so at every height of a wall layer.
4. Against the exact second-order rate between walls (24 partner pairs together) it misses .29 without main flow and viscosity, .67 to .94 with both; no memory at all is 1.
5. **My view:** not a new candidate. Judge the one change as an amendment to 1c, after the ten-minute test in section 7.

## 1. The form
Half gap 1, friction velocity 1, nu = 1/Re_tau, y from -1 to 1, U(±1) = 0, U steady. k = (k_x, k_z) fixed, both signs, R_-k = conj R_k; a sum over waves is an integral, or a net's sum without (0,0). N_k(p,q) = P[(u_p.grad)u_q + (u_q.grad)u_p]. L: carrying and lifting by U, viscosity, pressure, no slip.

    (1) nu U' - <uv> = -y
    (2) 0 = L R + R L^H + Y + Y^H
    (3) Y_k = (1/2) sum_{p+q=k} N_k(p,q) int_0^inf da { C_p C_q [G_k N_k(p,q)]^H + G_p N_p(k,-q) C_k* C_q + the same with p, q exchanged },   C(a) = G(a) R
    (4) dG/da = (L - h) G,  G(0) = 1;   after every step G -> M G, M the least of tr(E M) + tr(R M^-1), 0 < M <= 1, E = G R G^H
    (5) h g = - P <(eta(a).grad)(1-P)[u,g]>,   <eta(a) u^H> = int_0^a J(b) C(b)^H db,  J: carried by U, a_x gains b U' a_y
        that is  <f, h g> = (1/2) sum_q < c[eta_q, f], c[u_q, g] >,   c[a,g] = the gradient whose divergence is 2 d_i a_j d_j g_i, slope as at a wall

The last line needs only the normal parts of f, g, eta to vanish at the wall (checked with an f that slips).
**1c as derived** has in (5) <eta u^H> = int A R A^H, dA/db = (1/2)(viscosity - h) A: no main flow, no cap. Nothing else differs in a steady state; while averages change, 1c also puts today's R for the past one. (Kunhild's "1c" keeps G there, so in a steady state it *is* the simple form.)
**Cut nets.** No share to choose: each (k,q) has its own h, with (k,-q) or without. Two choices stay: whether q counts when k+q is outside the net, and **what 1-P is.** Taken as "what the net's motions can't hold" (memory-end's program) it also forgets streaks, which pressure can't touch; that is right for equations cut in height, not for a wall flow, and falls with more modes (3.34, 2.75, 2.73 towards 2.71).

| Same R, last age 8, cap on, true pressure | S x lifetime | exchange differs | energy by wave | answers at one lifetime |
|---|---|---|---|---|
| no main flow (3 states) | 0 | <.0005 | <=.001 | 0 |
| U0 3, nu .02 (6 cells) | 6 to 11 | .011 to .022 | .005 to .047 | .10 to .23 |
| U0 6, nu .02 (3) | 15 to 33 | .032 to .077 | .015 to .024 | .25 to .67 |
| U0 3, nu .002 (3) | 9 to 20 | .034 to **.153** | .003 to .107 | .24 to .68 |

Solved averages could drift further apart; not tried.

## 2. The assumption
**"A swirl that is carried away meets the pressure of the place it has come to, but main flow, viscosity and the swirls' mean force go on acting on it as if it had stayed."** In formulas: B = 0 and F uniform. It removes S, Z, D and F and nothing else. Without main flow and viscosity B is zero by itself; h + F is then exact (3e-14), and in a round field, where F = 0, h alone. So it is a real statement with a real home: round, inertial swirls. What it drops is, against h, of order *shear x lifetime* and *viscosity x lifetime*. Main flow is kept on each swirl and dropped on its shift: consistent, but no physics I know asks for it. At walls I would call it false, not approximate.

## 3. Two columns
| Demand | Kept | Lost |
|---|---|---|
| Energy; uniform speed | both, for any G (Y moves 3e-15 for a speed of 8.5) | - |
| Large slow partner | fades as (q/k)² (judged for h) | wrong tensor at that order, as 1c |
| Possible averages | cap as in 1c, for pairs of times | no proof; without cap broken |
| Shear at S t² | exact, only linear motion enters | - |
| Shear at S t³, over the unsheared rate; k = 2, 4, 8, made-up spectrum | nothing exactly | A .64 .66 .66 (exact 1.08 .94 .76; 1c 1.43 1.44 1.44); B 1.52 1.62 1.73 (exact 1.94 2.11 2.29; 1c 1.60 1.71 1.82); **C 0, exact 1** |
| Turning | exact in L; motion in a turning frame alike (by hand) | C is where it first meets forgetting: all of it |
| No shear, round | Kaneda's equation, as 1c | the viscous term at second order; its small negative tail goes too |
| No shear, walls | h | F at once (.29), S, Z, D through viscosity (.46 in all) |
| Strong shear, R -> 0 | exact linear motion | with partners the miss grows with age: .72, .84, .94 at .3, .6, 1.2 (U0 3) |
| Wall powers, y³ | yes, if the exchange stays smooth | the y² term of the memory's legs, as 1c |
| Nothing varies along the stream / across | dies / keeps squared vorticity, for R >= 0 | - |
| Mirror | yes | - |

## 4. Gaps and unspoken assumptions of the candidate's ruling
- **Vanish:** gap 1 (fields that slip: h needs normal parts only, and no L P X is left). **Closed by writing:** 2, 6, 7. **Stay:** 3 (singular M), 4 (cap in small steps), 5 (last age), 8 (which solution).
- *Assumptions, all six stay.* (i) C = G R now also decides the sign of h. (iii) A second-order rate at all ages: the spread's power of age is gone, the lifted shift inside (5) isn't. (iv) Paths: slip and spread go as terms, not as physics.
- **New:** the sentence of section 2; h without a sign; what 1-P is on a net.

## 5. Between walls
- *Slip.* Before P the force is zero at the wall; after P it slips (.3 to .4 of its rms). It is a bounded force, so viscosity takes it up and G keeps no slip. It bends G's y² term, no more. It feeds no slip.
- *Close to the wall h hardly acts.* Motions packed within .4, .2, .1: h .05, .02, .01, viscosity 5, 10, 16.
- *Streaks.* If neither swirl nor partner varies along the stream, pressure has no x-part and no grip on u: **h on u is exactly 0,** rolls are forgotten. Only partners that vary along the stream make streaks forget; else viscosity does. That fits kept streaks in 1c's Re_tau 150 search.
- *Then streaks feed.* A lasting streak's shift, lifted by U', grows with age; (5) pairs it with the streak itself. Largest feeding rate of h, sheared state, nu .002: 1.2 at age 6, 6.9 at 24.

| Sheared state, net N1, last age 24 | change of Y, 6 to 12, 12 to 24 | energy left at 24 |
|---|---|---|
| simple form, 3, 4, 5 modes a kind | .16 .31; .06 .07; .18 .20 (half step .16 .30) | .19, .17, .21 |
| to age 48 | (12 to 24) .26, (24 to 48) .50 | .21 |
| 1c as derived, 3, 4, 5 modes; also nu .0002 | <=.002, .000 | 1e-4, 2e-4 |
| simple, but streak partners as in 1c | .007, .000 | 2e-3 |
| simple, nu .02 | .0003, .0000 | .006, held level by the cap |

  Net N2 gives .07 .08. Linear motion alone decays. With 1-P as the net's leftover all these "end": **the "alive" of memory-end stands for its cells (nu .02), not for small viscosity.** Without cap my run broke off.

## 6. High speed, by scaling only
With height the only size, everything in (1) to (5) scales with y and the shear. *S x lifetime is then one number, the same at every height and speed:* what the sentence drops never becomes small. Partner sums: a swirl of size l has slope about V/(y ln(l/y_v)) at height y (y_v viscous; judged under assumptions). h needs slopes; its large partners sum as 1/ln², which converges. So no drift with ln Re_tau from this count, only a slow 1/ln y+ approach, as in 1c. That count leaves out shifts lifted by U'. D's part of the feared drift goes with D; it was a guess and may converge too. F is zero there anyway, since <uv> and <vv> don't change with height. If a solution exists the slope comes out; whether one does is as open as for 1c.

## 7. Cost, and what could kill it
Per round at Re_tau 180, 24 ages, from 1c's two timed rounds: .35 to .45 core hours (same sums; J is a phase). Ages 15% apart, 24 of them to about 1.6 (read off the Re_tau 150 search, my assumption).

| Last age | ages | 10 rounds | 22 rounds |
|---|---|---|---|
| 1.6, too short: streaks keep 97% | 24 | 3.5 to 4.5 | 8 to 10 |
| 6.7: about half kept there | 34 | 5 to 6.4 | 11 to 14 |
| 45: viscosity alone takes a streak with k_z = 4 to 1% | 47 | 7 to 9 | 15 to 19 |

If the memory doesn't end there is no such number. No full solve has been done; rounds are a guess.
**Cheapest kill, no benchmark flow:** section 5 by another hand with lines fixed first, then the same with R *solved* for: 5 waves, 5 motions, U held, a made-up stirring that only gives energy, nu .02, .006, .002, last age 24, 48, 96, true pressure, 1c beside it. Seconds a march (timed), under ten core minutes for 20 rounds (counted). If Y still changes by over 5% at the last doubling, at two mode numbers and half the step, it kills *the simple form as a steady equation in shear at that viscosity*, not h, not 1c. A pass shows neither rightness nor turbulence. Only then the gated test against exact draws.

## 8. Judgement
*For a gate:* one path term, defined at walls; removes 1c's jump after a sudden addition and part of its S t³ error in A; no fitted number; nearly free. *Against:* the exchange is 1c's within a few per cent where both end; B gets worse, C stays zero; the sentence is false at walls; in sheared states the memory may not end, where 1c's does. 1c's known misses, in weak shear and in energy by wave, are far larger than the difference seen here; whether they carry over wasn't tested. **The exact demand asks for a one-sided push, an ending memory for a two-sided one: that is the choice, and I know no sentence that settles it.** So: a short ruling on the amendment, no derivation gate as a new form. I don't declare it dead.

**Checks:** my march against memory-end's for the simple form: .7% in the exchange. **Not checked:** a second hand; solved averages; more than 5 waves or 5 modes in marches; whether S, Z, D cancel the feeding (their run says the whole form doesn't end either); print. Nothing refused.
