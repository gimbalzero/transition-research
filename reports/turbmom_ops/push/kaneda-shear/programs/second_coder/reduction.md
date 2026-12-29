Reduction (Birger). Q_ij=Q P_ij, G_ij=g P_ij, E=8 pi k^2 Q. x,y,z = cosines of the triangle angles opposite k,p,q.
NS check: (dt+nu k^2)u_i(k) = -(i/2) P_iab(k) sum u_a(p)u_b(q) reproduces the signs and factors 1, 1/2 of (19).
(a) P_iab(k)P_cde(p)P_ac(p)P_bd(q)P_ie(k) = 2 k^2 b,   P_iab(k)P_icd(k)P_ac(p)P_bd(q) = 4 k^2 (b_kpq+b_kqp)/2,  b=(p/k)(xy+z^3)
(b) (dt+2 nu k^2)Q(k) = H_ii = 2k^2 sum_{p+q=k} b int0^t ds g(k)g(p)g(q)[t,s] Q(q,s)[Q(p,s)-Q(k,s)]        (D_ii = 2 H_ii = dt Q_ii)
(c) sum = int 2 pi p q/k dp dq; k^2 b = kp(xy+z^3) is symmetric k<->p, so for any test function f(k)
    int f k^2 dQ/dt|transfer dk = 2 pi int int int k^2 p^2 q (xy+z^3) (f(k)-f(p)) J dk dp dq,  J = int ds ggg Q_q(Q_p-Q_k)
(d) (23): k_a P_ac(q) p_c = k^2(1-mu^2); azimuth mean of p_perp_i p_perp_j = (q^2(1-mu^2)/2) P_ij(k); hence
    dt g = -(nu k^2 + eta) g,  eta(k,t,s) = c pi k^2 int dq q^4 I(k,q) int_s^t g(q,t,s')Q(q,s') ds',
    I(k,q) = int_-1^1 (1-mu^2)^2/(k^2+q^2-2kq mu) dmu          (mu = cos(k,q))
(e) <v(t).u(0)> = int E(k,0) g(k,t,0) dk
(f) Check of c from the momentum equation (small-scale limit q<<k, uniform gradient A, perturbation in particle labels):
    d(P dv)/dt = -grad dp; label-space projection removes everything except the displacement of the gradient operator,
    and dp carries 2 A u' (both velocities in the pressure source). eta = (4/15) <w.w> tau, i.e. c = 2. Keeping finite q the
    same steps give (23) with prefactor 2: d_t dv_i = -2 P_ib p_b k_a p_c p_l/p^2 int Q_ca ds' dv_l.
