# Two particles at a followed distance (Tyra, 29 December 2026). **Status:** first version UNSOUND ([report](../../../judge/v6_pair_at_r_derivation.md), its wordings bind): the equation, the demands and the three numbers stand; "no steady answer hands energy down, for any z" is false as I wrote it. The restated bound below is `HINT`, at a second judge. Program: `pair_r.py.txt`, seconds; no flow solved
**Question.** Sticky meetings lack a length. Follow two particles at distance r with relative velocity g: then the length is r, and no one picks it. Do the exact demands fix the push?

**Exact.** f(g; r) = chance of g at distance r, n = r/|r|, g_n = g.n. Steady round turbulence, r between the largest and the smallest swirls, eps the loss:

    g.grad_r f + d_g.( A f ) = 0,     A(g; r) = average relative push (pressure, viscosity, stirring at large size only), given g and r

Carrying apart and together, and with it the hand-over between sizes, needs no model. A must obey
1. <A> = 0;   2. <A_i g_j> = -(2/3) eps delta_ij (pressure gives nothing here, viscosity takes the same at every r);
3. <g_n³> = -(4/5) eps r and <g_n |g|²> = -(4/3) eps r (four-fifths law and its partner);   4. no divergence ties <g_t²> to <g_n²>.

**The claim tried:** the push is made by the relative motion itself, smoothly, and nothing else at that distance matters. With r and g only, the smooth (quadratic) form is

    A = (1/r) [ alpha g g_n + beta n |g|² + gamma n g_n² ]

**Three numbers, three demands** (judge's wording): "If the push is smooth in g, depends on r and g alone and has no handedness, then for a given z these demands give" (<g_n²> ~ r^z)

    alpha = 5/2,     beta = -5 / (2(3z+4)),     gamma = -5(2z+1) / (2(3z+4))          "z is an input."   (z = 2/3: 5/2, -5/12, -35/36)

**Along every path** (upheld), c = g_n/|g|:

    d ln|g| / d ln r = q = alpha + beta + gamma c²  >=  e = 5(z+2) / (2(3z+4))  >=  1     for 0 <= z <= 2     (z = 2/3: e = 10/9)

**What I got wrong.** I went from this straight to "<g²> falls as r²". The judge built steady chances that do hand energy down: self-similar ones with a slow tail (the third average of |g| only just diverges at z = 2/3), and thin populations of very fast pairs, faster in than out. In both, pairs at the largest distance may be as fast as one likes. That was my unstated condition.

**Restated: SOUND WITH LIMITS** ([second judge](../../../judge/v6_pair_bound_derivation.md)). Wordings that bind:
> - "Take steady chances of two particles that obey the quadratic push with a given z (0 to 2) at all distances from r to L, and suppose no pair at distance L is faster than M. Then no pair at r is faster than M (r/L)^e, e = 5(z+2)/(2(3z+4))."
> - "Such chances can satisfy the four-fifths law at r only if (r/L)^(3e-1) >= (4/5) eps L/M³. This is a floor on how far down the hand-over can reach, not where it stops."
> - "To carry the hand-over over an ever longer range r/L, this push needs pairs at distance L that are ever faster compared with (eps L)^(1/3), or speeds there without a largest value."
> - "Whether real relative speeds at L have such a limit is not shown. With unbounded speeds this bound says nothing."

*Withdrawn:* "stops at a fixed fraction", "out for high speeds". "Pairs" here are paths of the averaged push, not of real particles. The judge's own estimate (not judged): a Gaussian tail at L gives a floor too.
**Decision (Tyra).** Set aside, not dead: it needs ever faster rare pairs to do what turbulence does with ordinary ones. That is a judgement, no proof. The two assumptions aren't separated either (smooth; nothing but r and g).

**Choices:** quadratic; nothing but r and g; no handedness; z given; a pure power between the sizes; round flow. **Not covered:** shear, walls, a bound on M from the equations.
**Kin (memory, not checked):** relative-motion equations of Novikov and of Pope's two-particle models; four-particle model of Chertkov et al. 1999, whose pressure form is quadratic with measured numbers.

**From version 10** (its page, 5f; formula judged sound with limits there): in unbounded space, with g = u(x) - u(x'), -grad p(x) = (1/4 pi) int d3x' [15 n (n.g)² - 6 g (n.g) - 3 n g²] / r^4. So the push can be written with velocity differences alone, without a length. *Trap to avoid here:* one place's share of that integral isn't a force from that place; other exact writings share it out with other signs. A, above, is an average over the whole flow given g and isn't read that way.
