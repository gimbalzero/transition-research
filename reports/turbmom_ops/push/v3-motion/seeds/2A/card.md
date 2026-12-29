# Card 2A with 1B: pulled lineage (Leofrun; screen-grade, unjudged, no flow solved)

**Core (sharpened).** At each height of a wall layer the streak family sits where a small disturbance of its own descent neither leaves nor grows in place, in the wall's frame of ln y. False if the family's equations have no such state on a log mean, or its slope moves with a free shape.
*Picture:* a relay that neither creeps up nor dies out; a small disturbance is carried.
**Nature needs:** a family similar in y, coupled up and down, at zero least speed (the only speed unchanged by clocks running at u*/y).
**Invaded:** nothing lies ahead in a steady layer; the disturbance invades the family itself. (The seed climbs yet breeds "finer ones", which go down.)

## Three results
1. **Exact repeat fights streamwise waves** (my derivation). Stretching by b maps a log mean to itself only with a boost u* c ln b (c = yU'/u*). A pattern invariant under this and steady in some frame is uniform in x. About it, linear theory keeps kx, so no daughter gets kx larger by b; and for kx = 0 the operator is triangular, **c in no eigenvalue**. No steady linear operator couples rungs, repeats in ln y and feels the shear.
2. **A one-way family has no zero speed.** Growth lambda = p e^g - d gives least lambda/g = p e^g > 0. Zero needs lambda = p e^g + q e^-g - d, so d = 2 sqrt(pq), q > p. With p = q it is plain neutrality.
3. **One rung per height carries no log** (page.md section 3): a second index, size, is needed to make heat.

## Forms (no calibrated constant)
**T, threshold streak** (per height). Streak u, rolls V=(v,w), width L, in U = c u* ln y:
- (V.grad)V + grad p - nu lap V = -div<ripple stresses>
- V.grad u + v U' - nu lap u = -div<ripple u>
- ripple (wave kx, amplitude a) linear about U+u, V; fastest growth over real kx is zero
- total stress, averaged over a rung period, = u*^2.

Unknowns: u, V, ripple shape, a, kx, c, L, rung ratio b. Conditions: three field equations, growth 0, its kx-derivative 0, stress. **L/y and b are left over.** No frame is needed. 1B's zero saddle growth "at the roll centre" needs one, and an x-uniform streak is steady in every frame: a choice. As written T lacks the size ladder, so fails result 3.
**L, carried lineage** (keeps "pulled"): energies on rungs, phases averaged: de_n/dt = (u*/y_n)(p e_{n-1} + q e_{n+1} - d e_n); d = 2 sqrt(pq). p, q, d **not derived**.
**K, over heights** (no b): a(y) = integral K(y/y';c) a(y') dy'/y'; Khat(g) = integral K(r) r^g dr/r; Khat = 1 and Khat' = 0. K **not derived**.
All terms of all forms are shear terms.

## Choices
| Choice | Status |
|---|---|
| speed zero | forced by unequal clocks |
| direction of front | free |
| frame | wall's in ln y; free in x for 1B; absent in T |
| shape, L, b | **free** (no b in K) |
| daughter shaped like parent | demand; existence not shown |
| pulled not pushed | **free** |
| p,q,d or K | **free** (not derived) |
| nets, kx search | numerical |

**Kappa** is not yet an output. It moves with L, b; in a toy with d = c, (p,q) = (0.4,1.6) gives 0.625, (0.2,1.8) gives 0.833, plain neutrality 0.5 for both. The logarithm is put in by the similarity ansatz; wall distance enters as "parent size proportional to y".

## Toy (toy.py)
Pulled chain: marched speeds follow least speed (+0.44 against +0.48; -0.06 against 0, the known slow approach). **Pushed** bistable chain: weakly coupled, speed is zero over alpha 0.4 to 0.6, so zero speed fixes nothing. Daughters that must grow before breeding would be pushed.

## Limits and finer motion
Laminar: a = 0 solves all, **nothing bars it**. No shear: no streak, no stress. Uniform speed: no change. Heat at y as y+ grows: only a size ladder, not written. Spin: rung law c(Omega y/u*), both walls, no switch; exact repeat lost.

## Reach
Channel, Couette, pipe: only where rungs are far smaller than the gap; **not met** by one finite equation. Boundary layer: local u*. Separation, jets, box: no answer. 2-D/3-D: rungs in local distance from the wall; not written.

## Our record
D78 (mean alone neutral) doesn't reach T (finite streak, stable mean); its worry about missing size separation does. Evander: "largest has no source" reaches any one-way form, not T's self-fed rungs; "level average, every swirl dies" needs random gains, absent in T, ignored in L and K. Neutral gain per size = L with p = q.

## Surprise
N rungs need d = 2 sqrt(pq) cos(pi/(N+1)) (exact, toy): factors 0.707, 0.940, 0.983 at N = 3, 8, 16, so the log slope drifts with Reynolds number as pi^2/(2(N+1)^2). **Sign not fixed**: the seed says more shear; with d proportional to c the toy gives less. A wall rung holding its own mode (+1.5: factor 1.204 at large N) removes the drift; then the wall sets c.

## Kill
T: no neutral streak state on a stable mean, or kappa moving over L with nothing to pick it. L, K: derived p >= q, or a pushed front. Core: the family grows in place, or only laminar solves it. (For the full chaotic flow it cannot hold, from memory: small disturbances grow.)

## Cost (estimates)
One rung of T: 1 to 4 core h; scan in L: 10 to 40. Channel Re_tau 180: 10 to 30; 5000: 30 to 60; size ladder extra, unknown.

**Weakest point:** the clause that makes this a front has no linear operator behind it.
**Nearest work** (not re-opened): Brunet-Derrida; Hwang-Eckhardt; Brandt et al.; Hall-Sherwin vortex-wave states (memory).
**Tried: 6 forms.** Dropped: global repeating operator, kx = 0 (no c); same, kx not 0 (no repeat); one-way nonlinear handover (zero speed becomes parent neutrality, no front). Kept: T, L, K.
**Known values** compared: none; wanting a logarithm chose the ansatz.
**PARKED:** missing a derived two-way kernel.

QUESTIONS FOR THE LIBRARIAN: (1) has the stretch-plus-boost argument of result 1 been made or judged here? (2) was a frame-free neutral-streak state per height tried?

Leofrun
