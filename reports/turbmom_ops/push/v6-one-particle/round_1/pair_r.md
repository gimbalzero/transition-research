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

**Restated.**
> Let the relative speed of any two particles at distance L be at most M. Then for this push every pair at every r < L has |g| <= M (r/L)^e, so <|g|³> <= M³ (r/L)^(3e), whatever the weights. The four-fifths law needs <|g|³> >= (4/5) eps r. So energy can be handed down only as far as
>
>     (r/L)^(3e-1)  >=  (4/5) eps L / M³          (z = 2/3: power 7/3)

*Why.* c > 0 stays c > 0 along a path, since c moves towards sqrt((1+beta)/(-gamma)) there; so an outgoing pair keeps going out until it reaches L, and on the way ln|g| gains at least e ln(L/r). An incoming pair is the same path backwards. Every pair at r is one or the other, pairs born at zero distance included.
*What it means.* The handing down stops at a fixed fraction of L that depends on M³/(eps L) alone, **however small the viscosity.** For handing down over an ever longer range, the fastest pairs at the *largest* distance would have to grow without limit against (eps L)^(1/3). Physical claim against that, stated in words: relative speeds at the largest distance don't grow so. *If that holds, the form is out for high speeds.* With M = 10 (eps L)^(1/3) it stops at r/L = 0.05.
*Not said:* that smoothness broke, or that approaching and parting pairs need different laws (withdrawn: "a lopsided average push can come from lopsided chances", judge). The form rests on two assumptions, smooth and nothing but r and g; which one fails isn't separated.

**Choices:** quadratic; nothing but r and g; no handedness; z given; a pure power between the sizes; round flow. **Not covered:** shear, walls, a bound on M from the equations.
**Kin (memory, not checked):** relative-motion equations of Novikov and of Pope's two-particle models; four-particle model of Chertkov et al. 1999, whose pressure form is quadratic with measured numbers.

**From version 10** (its page, 5f; formula judged sound with limits there): in unbounded space, with g = u(x) - u(x'), -grad p(x) = (1/4 pi) int d3x' [15 n (n.g)² - 6 g (n.g) - 3 n g²] / r^4. So the push can be written with velocity differences alone, without a length. *Trap to avoid here:* one place's share of that integral isn't a force from that place; other exact writings share it out with other signs. A, above, is an average over the whole flow given g and isn't read that way.
