# Task for the runner: a small swirl in a changing random gradient
Read only this page. Other pages in `push/purist-1/` hold predictions.

p and a are vectors in three dimensions, a.p = 0. dp/dt = -G^T p, da/dt = -G a + 2 p (p.(G a))/(p.p). G(t) is a 3 x 3 Gaussian random matrix with mean 0 and
`<G_ij(t) G_kl(s)>` = (4 d_ik d_jl - d_ij d_kl - d_il d_jk) x exp(-|t-s|/tau) (d is 1 for equal indices, else 0; the trace of G is always 0). Start: p = (0,0,1), a0 a unit vector normal to p, G from its steady law.
Let K = sqrt(6) tau. Wanted for K = .1, .15, .2, .3:
1. L = late decay rate of ln `<a.a0>`: the slope once it has stopped changing (well after several tau), and q = (1 - L/(6 tau))/K^2.
2. M = late growth rate of ln `<a.a>`, and r = (1 - M/(8 tau))/K^2.
3. q and r taken to K = 0 by a straight line in K^2, and by a parabola in K^2; both with errors.

**Way.** Exact update of G per step (Ornstein-Uhlenbeck); a smooth integrator for p and a with a step well below tau, and a fit that shows the step's effect is gone (two or three steps; the noise makes schemes lose order, so check, don't assume). Enough draws that q and r at K = .1 have errors below .15; using +G and -G paths together, or the known second-order part as control, is welcome if it is shown to leave the average unchanged. `<a.a>` has a heavy tail at late times: read the slope early enough, and say how the window was chosen. First check the covariance of G, and that a.p stays 0.
**Hand in:** program as `.c.txt` or `.py.txt`, numbers, `result.md` with errors, what went wrong, what you chose. Runs: minutes.
