# Two particles at a followed distance (Tyra, 29 December 2026). `HINT`, by hand, unjudged. Program: `pair_r.py.txt`, seconds; no flow solved
**Question.** Sticky meetings lack a length. Follow two particles at distance r with relative velocity g: then the length is r, and no one picks it. Do the exact demands fix the push?

**Exact.** f(g; r) = chance of g at distance r, n = r/|r|, g_n = g.n. Steady round turbulence, r between the largest and the smallest swirls, eps the loss:

    g.grad_r f + d_g.( A f ) = 0,     A(g; r) = average relative push (pressure, viscosity, stirring at large size only), given g and r

Carrying apart and together, and with it the hand-over between sizes, needs no model. A must obey
1. <A> = 0;   2. <A_i g_j> = -(2/3) eps delta_ij (pressure gives nothing here, viscosity takes the same at every r);
3. <g_n³> = -(4/5) eps r and <g_n |g|²> = -(4/3) eps r (four-fifths law and its partner);   4. no divergence ties <g_t²> to <g_n²>.

**The claim tried:** the push is made by the relative motion itself, smoothly, and nothing else at that distance matters. With r and g only, the smooth (quadratic) form is

    A = (1/r) [ alpha g g_n + beta n |g|² + gamma n g_n² ]

**Three numbers, three demands: all fixed.** With <g_n²> ~ r^z:

    alpha = 5/2,     beta = -5 / (2(3z+4)),     gamma = -5(2z+1) / (2(3z+4))          (z = 2/3: 5/2, -5/12, -35/36)

Nothing is chosen, no time is put in, and eps drops out. *This is the first form here in which exact demands alone fixed every number.*

**And it is out.** Along the path of a pair, with c = g_n/|g|:

    d ln|g| / d ln r = alpha + beta + gamma c²  >=  5(z+2) / (2(3z+4))  >=  1     for 0 <= z <= 2
    dc/dt = (|g|/r)(1-c²)(1 + beta + gamma c²),   at rest at c = ±1 and at c² = (1+beta)/(-gamma) = 0.6 (z = 2/3)

Every path comes from large distance or ends there. So |g(r)| <= |g(L)| r/L for each pair, hence <g²> falls at least as fast as r² towards small r: a *smooth* flow. But the four-fifths law asks <|g|³> >= (4/5) eps r, far more. **No steady answer hands energy down, for any z.** (Paths followed by program: 40 random pairs, least power 1.23.)

**The assumption that broke:** smoothness of the push in g. Pairs that approach and pairs that part would have to be pushed by different laws; a quadratic push treats g and -g alike, so whatever it does on the way in it undoes on the way out.
**What stays free if smoothness goes:** A = (|g|²/r) Phi(c, |g|/u_r), a whole function, against three demands at each r. That is a stop by the brief's measure for forms at a followed distance, *unless* a physical claim gives Phi.

**Choices:** quadratic (nothing forces it; it is the claim); between the sizes only; round flow; no scatter of velocities at zero distance. **Not covered:** shear, walls.
**Kin (memory, not checked):** relative-motion equations of Novikov and of Pope's two-particle models; four-particle model of Chertkov et al. 1999, whose pressure form is quadratic with measured numbers.

**From version 10** (its page, 5f; formula judged sound with limits there): in unbounded space, with g = u(x) - u(x'), -grad p(x) = (1/4 pi) int d3x' [15 n (n.g)² - 6 g (n.g) - 3 n g²] / r^4. So the push can be written with velocity differences alone, without a length. *Trap to avoid here:* one place's share of that integral isn't a force from that place; other exact writings share it out with other signs. A, above, is an average over the whole flow given g and isn't read that way.
