# Second job: two closures for round decay without shear (tensor equations; reduce them yourself)
Conventions as in equations.md: <u_i u_j> = int d3k R_ij(k,t); round state R = U(k,t) P(k), G(k,t,s) = g(k,t,s) P(k). Sums over q are int d3q over all q (both signs come with it); m = k + q. P(k) = 1 - k k^T/k². All averages real.

## A. "The form": Kaneda's step with a viscous scattered part
    (1) dU_k/dt = -2 nu k² U_k + X_k        X from equation (19) of equations.md, with C(t,s) = G(t,s) R(s) for t >= s  (that part you have already)
    (2) C_q(t,r) = G_q(t,r) R_q(r) for t >= r,   C_q(r,t) = C_q(t,r)^T
    (3) dG_k(t,s)/dt = ( -nu k² - h ) G_k(t,s) + P_k sum_q [ B_m S_q + B_q Z_q ],     G_k(s,s) = P_k
    (4) c_q(t,r) = int_s^t dr' C_q(r,r') k
    (5) h = 2 sum_q ( k . c_q(t,t) ) (P_k q)(P_k q)^T / m²
    (6) S_q = int_s^t dr G_m(t,r) [ k.c_q(t,r) + c_q(t,r) q^T ] G_k(r,s)
    (7) Z_q = int_s^t dr { - c_q(r,t) q^T - C_q(t,r) [ k j^T + j q^T ] } G_k(r,s),    j(r) = int_r^t dr1 G_m(r1,r)^T q
    (8) B_w = - nu ( w² - k² )      for w = m or q
In (4) and (7) the first argument pair matters: c_q(t,r) uses C_q(r, .) integrated from s to t; c_q(r,t) uses C_q(t, .) integrated from s to r.
(5) alone is the memory loss of the first page with c = 2.

## B. "Pairs": the ordinary direct interaction, read at fixed places, with its own two-time averages C(t,s), not G R
    dG_k(t,s)/dt = -nu k² G_k(t,s) - int_s^t dr Sig_k(t,r) G_k(r,s)
    dC_k(t,s)/dt = -nu k² C_k(t,s) - int_0^t dr Sig_k(t,r) C_k(r,s) + int_0^s dr D_k(t,r) G_k(s,r)^T            t >= s
    dR_k/dt at equal times = twice the right side at s = t (viscosity included)
    Sig_k(t,r) = P_k sum_q [ (k.C_q k) G_m + (G_m C_q^T k) q^T + (C_q k)(G_m^T k)^T + (C_q G_m^T k) q^T ]_(t,r) P_k
    D_k(t,r)   = P_k sum_(p+q=k) [ (k.C_q k) C_p + (C_p k)(C_q^T k)^T ]_(t,r) P_k

## Start and wanted
E(k,0) proportional to k^4 exp(-2 k²/9), one component <u'^2> = (1/3) <u_i u_i> = 1 at t = 0; nu = .03; no trio correlations at t = 0.
At t = .4, .8, 1.2, 1.6, for A and for B:
1. <u'^2>;   2. its share in the band 1.5 <= k <= 10;   3. <v'(t) u'(0)> for one component (A: int of g(k,t,0) U(k,0); B: int of C(k,t,0)), same normalisation.
Beside A also Kaneda's step alone (B_w = 0) on this start.
Pass line, fixed now: converged to .02% in size, time and largest size; energy conserved by the exchange.
