# Task: version 2.2's exchange for small swirls in a steady streak on a shear
Read this page, `../../next-form/page.md` sections 1 and 2 (equations (1) to (8), with the corrections at its top), and for the answers G `../streak-strain/form22/` (page, lines, programs: you may reuse `form22.py.txt` after checking it). **Don't open `claim.md`, `exact.py.txt`, `exact.txt` here:** they hold the exact numbers and a prediction.

**Flow.** Mean shear S = 1: U = (y, 0, 0). Partner: a streak U_x = a(z), waves q = (0,0,+-d), steady, Gaussian, C_q = D e_x e_x^T at all times, 2 D d^2 = s^2, d much smaller than k (take d to 0). It is given: small swirls don't act on it. Small swirls k = (1, y0 - t, z).
**Exact motion of a small swirl** in the sum of both: du_k/dt = L_k u_k + sum_q V(k,q) a_q u_(k-q), with V from the Navier-Stokes term: V(k,q) u = -i P_k [ (k.e_x) u + e_x (q.u) ] (check it, pressure included; no viscosity).
**Version 2.2's energy equation** then is, as I read (1) and (2) with this partner (check the reading against the page; if you differ, say so and use yours):

    dR_k/dt = L_k R_k + R_k L_k^T + X_k + X_k^H
    X_k(t) = D sum_q V(k,q)(t) int_0^t dr G_m(t,r) [ R_m(r) V(k,q)(r)^H + V(m,-q)(r) R_k(r) ] G_k(t,r)^H ,     m = k - q

G from (3) to (8) for this partner (as in form22). Large terms ~ 1/d cancel between the two terms and the two signs of q: mind the accuracy, and show d going to 0.
**Start.** R_k(0) = P_k |k0|^-3 (with this weight the integral over y0 and z at k_x = 1 counts all directions of k0 alike). Trio zero at the start.

**Wanted,** for s = .5 and 1, at St = 1, 2, 4:
1. E = (1/2) int dy0 dz trace R and F = - int dy0 dz R_xy, each divided by E at the start;
2. the same **exactly**, by your own route (rays for each given streak gradient g, then the average over Gaussian g of rms s), over the same range of waves, so that the comparison isn't spoilt by the range;
3. the ratio of 2.2 to exact for both, and for comparison 2.2's equation with s = 0.

**Check first, before any number at finite s is read:** at small s the change of R with s^2 must agree with the exact one (the closure is exact at second order); show the miss falling with d, with the time step and with s. If it doesn't agree, find out whether the reading above, G, or the program is at fault, and report that before anything else.
**Hand in** programs as `.py.txt` or `.c.txt`, outputs, `result.md` with errors from step, d, range and number of directions.
