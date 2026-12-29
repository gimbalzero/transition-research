# Equations for an independent program: Kaneda's Lagrangian renormalized approximation (LRA), round decaying turbulence
Source: Yoshida, Ishihara & Kaneda (2003), Phys. Fluids 15, 2385, equations (14) to (25) with the mean shear S = 0, typed from the page.

Q_ij(k,t,s): velocity correlation spectrum tensor, normalised so that <u_i(x,t) u_j(x,t)> = int d3k Q_ij(k,t,t). G_ij(k,t,s): response tensor.

    (14)  (d/dt + 2 nu k²) Q_ij(k,t,t) = D_ij(k,t)
    (16)  (d/dt + nu k²) G_ij(k,t,s) = J_ij(k,t,s),      (17) G_ij(k,s,s) = P_ij(k)
    (18)  D_ij(k,t) = H_ij(k,t) + H_ji(-k,t)
    (19)  H_ij(k,t) = SUM int_{t0}^t ds' [ - P_iab(k) P_cde(p) G_ac(p,t,s') Q_bd(q,t,s') Q_je(-k,t,s')
                                           + (1/2) P_iab(k) P_ecd(k) G_je(-k,t,s') Q_ac(p,t,s') Q_bd(q,t,s') ]
    (23)  J_ij(k,t,s) = - c SUM int_s^t ds' P_ib(-k) k_a (p_b p_c p_l / p²) Q_ca(-q,t,s') G_lj(k,t,s)
    (25)  Q_ij(k,t,s) = G_ia(k,t,s) Q_aj(k,s,s)      for t >= s

P_ij(k) = delta_ij - k_i k_j / k²,  P_imn(k) = k_m P_in(k) + k_n P_im(k),  SUM = int d3p d3q delta(k - p - q).
**c = 1 is what is printed. Do everything for c = 1 and for c = 2.**

Round state without helicity: Q_ij(k,t,t) = Q(k,t) P_ij(k), G_ij(k,t,s) = g(k,t,s) P_ij(k).

## Start and conditions
t0 = 0, no trio correlations at the start (as (19) has it). E(k) below is the spectrum of the SUM over the three components: int E dk = <u_i u_i>.

    E(k,0) = 32 (2/pi)^(1/2) u0² k_p^-5 k^4 exp[-2 (k/k_p)²],   u0 = 1, k_p = 4.75,   nu = .01187

## Wanted
At t = .2, .4, .6, .86, for c = 1 and c = 2:
1. <u_i u_i> (three components summed; at t = 0 it must come out as 3.0)
2. enstrophy <w_i w_i> = int k² E dk
3. the two-time average <v_i(t) u_i(0)> = int d3k Q_ii(k,t,0)
Known answers to check yourself: energy is conserved by D (integral over k of k² D_ii vanishes); equal sharing Q(k) = const with nu = 0 is steady when cut at one largest wave number; without D, viscous decay.
Converge to 1%: two resolutions each in wave number, in time and in the largest wave number (60 or more).
