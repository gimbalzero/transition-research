# A small swirl in a lasting streak on a mean shear: claim and lines before solving (Vivienne, 1 January 2027)
Ada's case, taken up. **Pushed before the gap was worked out. Unjudged.** Map boxes 8, 11, 12. Read: push/memory-sheared (file names only), T1053, T0804, and kaneda-shear/page.md to its section 2.2.

## The claim, in words
**In shear the strainer outlives its strain. A streak doesn't wear itself out, so it strains a small swirl the same way until the swirl is gone; a theory that closes at two pushes gets that wrong, and the more so the stronger the streak is beside the shear.**

## Why this case is a fluid's own (exact)
Flow along x with speed S y + U(y,z) is a steady solution of Euler's equations for any U, **with zero pressure**. Its gradient is G = e_x n^T, n = (0, S + U_y, U_z), and G^2 = 0. So
- nothing is prescribed from outside, and the lifetime is endless without viscosity: K has no upper end here;
- the term -H dx of [order.md](../whose-memory/order.md) is exactly zero;
- for the up-and-down velocity the two memories are one: dv_y = u_y, as G has an x-row only. The yardstick trouble doesn't arise.

## The smallest case
The swirl sees n = (0, S, g): mean shear S and streak gradient g, steady, Gaussian with `<g^2>` = s^2 (the spanwise gradient only). With q = (u_y, u_z):

    p(t) = p0 - p_x n t,      dq/dt = 2 p_perp p_x (n.q)/p^2          exact

**Exact answer:** R(t) = average over g and over all directions of p0 of the response of u_y to a nudge in u_y (the nudge free of divergence; the average over p0 weighs all directions alike).
**Two-push theory:** mean shear in full, the streak to second order, closed locally in time as path theories do: dR_p/dt = (L_p - h_p) R_p, with h_p(t) the matrix that makes it exact at order s^2. My stand-in for 2.2 in this limit; that 2.2's own equations reduce to it is **not checked**.

## What is read, and the lines
Gap(T) = [integral of R to St = T, theory] / [the same, exact] - 1, at St = 4, for s/S = .25, .5, 1, 2.
- At s/S = 1: |gap| of .15 or more: **much**, the claim stands on paper. .05 or less: **little**, the claim fails here. Between: a share.
- The claim also says that |gap| grows with s/S throughout. If not, that half fails.
- **Sign:** I expect the theory to forget too fast, gap negative. In the stirred box at shear 1, 2.2 came out too *high* in energy and stress (T0804, record). So a negative gap doesn't explain that by itself, and I won't say that it does.

**It can't say:** how strong streaks are (s/S must come from a flow's own equations), anything on rolls, on waves of the streak's own width, or on the stress.
**Free choices:** the spanwise gradient only; St = 4; equal weight of directions; .15 and .05; u_y. Nothing forces them.
