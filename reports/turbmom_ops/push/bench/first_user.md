# The first user: a closure with one loss rate put in by hand (Emmeline, 2026-12-26)
> **Changed openly, 2026-12-26.** With q = 10 the row guard refuses this flow: the stirring puts the bulk velocity below the guard's floor. A refusal stands (Ada). **Rule, fixed and pushed before any solve under it:** q is halved from 10 (5, 2.5, 1.25, ...) until
> `tools/b1d_row_guard.py` accepts Re_tau and Re_b together in one call, for both states asked below. The first such q is the test for both programs.
> **The exchange must show:** the energy with exchange must differ from the one without by at least 5%. If it doesn't at the accepted q, Re_tau is changed instead and Ada is told.
> **Outcome of the rule:** 5 refused, **q = 2.5 accepted** for both states; the exchange shows.
**A test problem, no physics.** The number mu is made up. The page is complete: a second program can be written from it alone. No result of the first program is given here.

**Flow.** Plane channel, y from -1 to 1, smooth walls, viscosity nu = 1/20, driving force 1 per volume along x (so the wall stress is 1). Mean flow U(y), U(+-1) = 0.
Fluctuations are periodic in x and z with lengths pi and pi/2: waves k = (kx, kz) = (2 m, 4 n), m, n = -2 ... 2, without (0, 0). Only these 24 waves are kept; a pair whose sum isn't among them does nothing.
u(x, y, z, t) = sum over k of u_k(y, t) exp(i(kx x + kz z)), u_-k = conj u_k, solenoidal, zero at the walls. R_k(y, y') = <u_k(y) u_k(y')^H>, a 3 x 3 kernel.

**Linear operator.** L_k u = P[-i kx U u - U' v e_x] + nu P(d²/dy² - kx² - kz²) u, that is linearised Navier-Stokes with pressure and no slip.
**Products.** N_k = -P sum over p + q = k of (u_p . grad) u_q. P: the part without divergence and with no flow through the walls.

**Closure.** G_k(tau) solves dG/dtau = (L_k - mu) G, G(0) = 1 on solenoidal no-slip fields, with **mu = 5**. C_k(tau) = G_k(tau) R_k, that is <u_k(t) u_k(t - tau)^H>. The steady equations are

    0 = L R + R L^H + Y + Y^H + Q
    Y_k = int_0^inf dtau [F_k(tau) + S_k(tau) R_k] G_k(tau)^H
    F_k(tau): the correlation <N_k(t) N_k(t - tau)^H> if the u_p were independent Gaussian fields with <u_p(t) u_p(t - tau)^H> = C_p(tau)
    S_k(tau): what N_k(t) becomes, on average over the same fields, when u_k = v is added at time t - tau: v and the fields push
              dN_p = -P[(v . grad) u_(p-k) + (u_(p-k) . grad) v] for every p; this has become G_p(tau) dN_p at time t, and meets u_(k-p) there:
              S_k v = < -P sum_p [(G_p dN_p) . grad u_(k-p) + u_(k-p) . grad (G_p dN_p)] >
    nu U' - <uv> = -y,      <uv> = sum over all 24 waves of the (x, y) part of R_k(y, y)

**Stirring Q,** given, white in time: for each k other than 0, Q_k(y, y') = q sum over four fields f of f(y) f(y')^H with **q = 2.5**, from the rule above:
- for g = (1 - y²)² and g = y (1 - y²)²: f = (i kx g', K² g, i kz g')/K²;  K² = kx² + kz²
- for e = 1 - y² and e = y (1 - y²): f = (-i kz e, 0, i kx e)/K

Two states are asked: **with the exchange Y, and with Y = 0** (linear response).

**Wanted,** converged to 0.1% in heights and ages: bulk velocity (mean of U over y); energy (1/2) sum over k of int_-1^1 tr R dy; the same split into uu, vv, ww; the largest |<uv>| over y. And how the steady state was found, and whether R has negative eigenvalues.
**Line for the comparison, fixed now:** bulk velocity and energy within 0.5% (state with exchange), 0.2% (linear response).
