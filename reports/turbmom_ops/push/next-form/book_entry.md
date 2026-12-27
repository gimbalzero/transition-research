## 12-27, one truncation for forgetting and scattering (Sieglinde)

**Question.** Do the partners' past and the pressure at scattered waves, both missing in 1c, come out of one assumption, for any gradient and any age?

**Reasoning.** Put main flow and viscosity into the zeroth order, follow the nudged path, keep all of second order in the partners. With m = k + q, B_w = 2 w w^T A/w² - nu (w² - k²) + (A^T - A) k k^T/k²:

    dG_k/dt = (L_k - h) G_k + P_k sum_q [ B_m S_q + B_q Z_q ]
    c_q(t,r) = int_s^t C_q(r,r') k(r') dr',   C_q(t,r) = G_q(t,r) R_q(r)
    h = 2 sum_q (k.c_q(t,t)) (P_k q)(P_k q)^T/m²
    S_q = int G_m(t,r) [k.c_q(t,r) + c_q(t,r) q^T] G_k(r,s) dr
    Z_q = int { c_q(r,t)* q^T - C_q(t,r)* [k j^T + j q^T] } G_k(r,s) dr,   j(r) = int_r^t G_m(r1,r)^T q(r1) dr1

S: the bent swirl, brought back by the same path shift. Z: the nudge shifts the partners' paths. B: what the piece feels at m and not at k. Assumption in words: a swirl meets the same pair twice, and in between all move like average swirls.

**Outcome.** *HINT, one hand.* With linear answers inside, it is exact at second order at all ages, for any gradient, with viscosity (miss 2e-6 or less); S t³ follows, with the judge's three numbers per shell. Putting full answers in is **not unique**: the turning reading at k = 6.3 on a made-up spectrum is .0095 or .0120, and a cheap third way blows up. Averages don't stay possible without a cap (-4% on one trio). In strong made-up shear one answer reaches 14.7 where linear motion leaves .01. The memory costs about J times 1c's, J the number of ages.
**Broke on.** Not tested against a flow. Its own faults: nothing bounds the scattered part once shear times lifetime passes about 4; the smallest swirls' answer dips to -.005 through the viscous part.
**Taught.**
- The scattered part needs no new variable, but it has a history. Any version without history either divides by a dying answer or chooses a shape.
- Check a kernel at all ages against the exact equations at its own order, not only the first power of time. It took a second of computing.
- C = G R has a second low-order exception beside viscosity: main flow. Trios that hang together at the start feel the pressure at their own waves.
- Keeping "everything of the same order" also brings a viscous term into Kaneda's theory. Its share falls with viscosity (.056 to .005 for viscous ends 20 to 320 times the unit wave).
- One direction around the axis isn't enough for a round average: my first round runs had that fault, and I threw them out.

**Unsure.** Whether growth in strong shear is real or the truncation's; test it first, on given stirrers with exact draws. Our earlier wall form of this family diverged there. The solved box constant, walls, momentum in weak shear.
**Files.** `page.md`, `programs/`.
