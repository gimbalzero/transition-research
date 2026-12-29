# Hjordis' card: paths and what the constraint forces (29 December 2026; from the report and its addendum, shortened by Tyra; `HINT`, by hand, unjudged, nothing run)
**Finding.** No push that depends on places only feeds the wall-normal motion, for any number of particles: with independent labels the places are independent of the velocities. So what is needed is the companion's **velocity**.

## C1. Least push on a pair
*Claim:* on average over flows, fluid at two places pushes each other no more than even filling and the already known one-particle pushes force.
f2(v,w;x,y) = chance of u(x) = v and u(y) = w; a = average push (pressure and viscosity) at x given both, b the same at y.

    d_t f2 + v.grad_x f2 + w.grad_y f2 + d_v.[(a+G) f2] + d_w.[(b+G) f2] = 0,     a makes  int |a|² f2 dv dw  least, subject to
    (i)   E[a|w] = known from f2 (Poisson's equation for the push at x given w at y)
    (ii)  E[a|v] = known from f2 (the same with y at x)
    (iii) div_y E[w a | v] = 0
    =>    a = phi(v) + chi(w) + (w.grad_y) mu(y; x, v)

*Exact in it:* one-place equation; all two-place second averages, rapid and slow pressure included; so energy, P, momentum. Far places independent, ride, fading with strength. Rapid shear for a Gaussian pair.
*Not forced:* stop at pairs; least square applied to averages over flows; completeness of the identities. *Other forms:* without (iii) (fails: divergence appears); the same for three places.
*Unique:* convex cost; the push of any real ensemble with this f2 is allowed. *Cost between walls:* 10 variables.
*Weakest:* nothing visibly damps third averages; the disorder budget isn't checked. *Kills the claim:* the true push lies largely outside this shape in flows that occur.

## C2. Particles carry impulse, not velocity (parked)
Constantin-Iyer: dX = u dt + sqrt(2 nu) dW, impulse m with u = the part of m without divergence. Exact in each flow; the wall-normal impulse is fed by shear with no pressure. Missing: E[u|m].

## C3. The companion is the likeliest eddy
Neighbour's flow predicted linearly from v'; R by its exact pair equation. Two objects of 4 variables, cheap. *By hand (Hjordis):* for lopsided-free states no hand-over between sizes. Same object as Ketil's K2, form A.

## A demand to add
div_y E[u(y) a(x) | u(x) = v] = 0. Exact, one line.
