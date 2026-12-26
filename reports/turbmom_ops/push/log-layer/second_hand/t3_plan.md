# T3 plan (written before computing)
1. One basis in x=py for every wave: v and wall-normal vorticity, rational Jacobi in xi=x/(x+3), energy-orthonormal, N each (N=16, 24, 32).
2. Self-similarity: G_p, A_p, h_p are those of |k|=1 at age p*tau (G with a phase). So h_1(t, sigma) is wanted at ages up to p*tau: a fixed point
   in sigma, not one forward march. A is marched to sigma_max (A spent there), then h is rebuilt, until it stops moving.
3. Partners: polar quadrature about p=0 and p=k; h as sigma_a g sigma_b* with g by its Green function on log panels in y.
   A R A^H enters through its eigenvectors. h_1 at 5 directions in [0, pi/2] (cos/sin series in 2t), plus directly at t=0.1, 0.8, 1.5.
4. G march at the three t with that h; cap at every step by a convex solve for M (nearest W' with W'W'^H <= R). Two steps sizes and extrapolation.
5. Cost (estimate, unmeasured): one h matrix 3 to 10 s; about 16 ages x 8 directions x 5 sweeps = 1 to 2 h on 2 cores per resolution; cap minutes.
6. Delivered first: G R G^H (with and without cap) at tau=0.5, 1, 2, <f,h f>, cap share, step error. Y afterwards if asked: roughly 10 x the h cost.
