## 12-27, the working candidate written out between walls (Dietlind)

**Question.** What exactly is "the next form with 1c's cap" for a plane channel, what does it cost, and what is hidden in it?

**Reasoning.** Follow the nudged path in a mean flow U(y), keep all of second order in the partners. With g the answer, eta and eta' the path shifts by partners and by the nudge, v1 the bent swirl, d the mean drift, Λ lift, pressure and viscosity, L = Λ - U.grad:

    dg/dt = L g - h g + B[S] + B[Z] + B[D] + P (eta'.grad) F,      B[X] = P X^ - P U.grad X - L P X
    S = <(eta.grad) v1>,   Z = <(eta'1.grad) u> + <eta'_i eta_j d_i d_j u>,   D = (1/2)<eta_i eta_j> d_i d_j g + (d.grad) g
    F = <(u.grad) u>,      h g = - P <(eta.grad)(1-P)[u,g]>,       then the cap: G -> M G, M G R(s) G^H M <= R(t)

(X^ is X with its last field moved by Λ.) D and F vanish in the box, where averages are the same everywhere.

**Outcome.** *HINT, one hand.* The kernel agrees with the rate of the path reading at second order, linear answers inside, for a made-up U with curvature, no slip and viscosity (miss 1e-5 to 2e-9). Leaving out F misses by 12 to 90%. Cost at Re_tau 180, counted: 11 to 15 core hours for ten rounds with 24 ages, 56 to 78 with 60; with 8 points in the older age 9 to 11 and 23 to 29. In time it is out of reach.
**Broke on.** Nothing was run on it. Two weak points found by hand: D's coefficient grows with age (along the stream as age⁴ while partners last, then age³), without a sign; and P of the path reading slips at the wall, so G loses no slip at second order.
**Taught.**
- The box can't show terms that need averages varying with height. A wall form can't be read off the box form by replacing k with grad; the first sketch missed F.
- A term that commutes away in the box (the spread of paths) is the one to fear between walls.
- With nothing varying along the stream, v and w can't be kept alive by any trio memory, capped or not: that demand is met by the exact products alone, if averages stay possible.
- Laminar flow solves every such equation. "Which answer counts" must be said in words.
- The older wall form's divergence was mostly its badly resolved window edge; one growing direction inside was never explained.

**Unsure.** Whether the memory ends between walls (test 1); whether large swirls leave a ln Re_tau drift near the wall; whether 24 ages do; rounds needed.
**Files.** `page.md`, `wall_check.py/.log`, `count.py/.log`.
