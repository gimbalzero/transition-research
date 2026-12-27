# Form 1c's exchange on a small made-up case: page for a second program (Aurelio, 2026-12-26)
> **Correction, 26 December (found by Benedetta):** in item 2 of form 1c the pressure wave is q = **k - p**, not k + p. The text below is left as it was used; see [second_code/README.md](second_code/README.md).

**No physics, no solve:** U and R are given and made up; the exchange N[R, U] is wanted. Complete in itself. No number of the first program is given here.

**Setting.** Plane channel, y from -1 to 1, no slip, nu = 1/20. Box lengths pi (x) and pi/2 (z): waves k = (2 m, 4 n), m, n = -1, 0, 1, without (0,0): 8 waves. Pairs whose sum isn't among the 8 do nothing.
u(x,y,z,t) = sum_k u_k(y,t) exp(i(kx x + kz z)), u_-k = conj u_k, div u = 0. Averages: <u_k(y) u_k(y')^H> = R_k(y,y'), a 3 x 3 kernel; different waves are uncorrelated. Products of operators mean integrals over y'.
**Given.** U(y) = 5 (1 - y^4). For each wave, K = sqrt(kx² + kz²),
R_k(y,y') = 2.0 sum_{j=0..3} 3^-j [ f_j f_j^H + g_j g_j^H ] / (1 + K²/8), with
  p_j = y^j (1-y²)²:  f_j = (i kx p_j', K² p_j, i kz p_j') / K²;       e_j = y^j (1-y²):  g_j = (-i kz e_j, 0, i kx e_j) / K.

**Operators.** L u = P[-i kx U u - U' v e_x] + nu P(d²/dy² - K²) u on solenoidal no-slip fields, P the projection on them (orthogonal in int u^H w dy). Products N_k = -P sum_{p+q=k} (u_p . grad) u_q.
**Form 1c, given R and U.** For age tau >= 0:
1. *Partners' motion* A_p: dA/dtau = -(1/2)(h_p(tau) + V_p) A, A(0) = 1; V_p = -nu P(d²/dy² - K_p²), both operators symmetric.
2. *Fading* h_k(tau) = P [ 2 sum_{p, all waves} D_ij D*_i'j' g_{k+p}(y,y') Q_p,jj'(y,y') ] P, sums over j, j'; row index i, column index i'; Q_p(tau) = int_0^tau A_p(r) R_p A_p(r)^H dr.
   g_q(y,y') is the inverse of -(d²/dy² - |q|²) with zero normal gradient at both walls (for q = 0: without its constant). D_ij = d_i d_j at y with wave q = k+p (d_x = i qx, d_z = i qz, d_y = d/dy), D*_i'j' its complex conjugate at y'.
   q = k + p isn't restricted to the 8 waves; p is.
3. *Memory* G_k: dG/dtau = (L_k - h_k(tau)) G, and at every moment G is replaced by M G. M: with S = G R G^H, the symmetric 0 < M <= 1 with M S M <= R that minimises tr(S M) + tr(R M^-1) (then M = 1 where S <= R already).
   Everything here lives on the range of R_k (8 fields): G(0) is the orthogonal projector on it, and after each step G is projected on it before M is found. Work with small steps in tau and let them go to zero.
4. *Exchange* Y_k = int_0^inf dtau [ F_k(tau) + S_k(tau) R_k ] G_k(tau)^H, N_k = Y_k + Y_k^H, with C_p(tau) = G_p(tau) R_p and
   F_k(tau) = <N_k(t) N_k(t - tau)^H> for independent Gaussian fields with <u_p(t) u_p(t - tau)^H> = C_p(tau);
   S_k(tau) v: the average of what N_k(t) becomes when u_k = v is added at t - tau: v and the fields push dN_p = -P[(v . grad) u_(p-k) + (u_(p-k) . grad) v] for every p, this has become G_p(tau) dN_p at t and meets u_(k-p):
   S_k v = < -P sum_p [ (G_p dN_p) . grad u_(k-p) + u_(k-p) . grad (G_p dN_p) ] >.
   F_k and S_k R_k act on all solenoidal no-slip fields (not only the range of R).

**Wanted,** each settled to 0.3% in steps, last age and heights:
- T_k = int tr N_k dy for the waves (m,n) = (1,0), (0,1), (1,1); and the sum of T over all 8 waves, which must vanish;
- B(y) = sum over 8 waves of the (x,y) part of N_k(y,y), at y = -0.9, -0.7, -0.5, -0.3, -0.1;
- *added 26 December, before any number was exchanged, because B at single heights settles slowly with the basis:* the moments of B, int y (1-y²)² B dy and int y³ (1-y²)² B dy, y from -1 to 1 (first written without (1-y²)²; those drift by 2 to 5% with the basis in the first program, because the projection's error sits at the walls);
- the trace of h_(1,1) at tau = 0.1, taken on the range of R_k;
- how many motions M cuts (eigenvalues below 1 - 1e-4) at tau = 0.1, 0.3, 1, and T_k without step M, as a separate result.
**Line, fixed now:** T_k and B(y) within 1% of the largest T_k, respectively the largest |B|, with M and without; the two moments within 1% of themselves. Where B at a height isn't settled to 1% in either program, the moments decide and it is said.

## How many digits the numbers with M hold (added 27 December, after a red replay on another processor)
**Seen.** With M, (64, 0.002, 1.07, 3.0), CI gave B 0.51927 where the log had 0.51923. Without M nothing moves in the fifth decimal.
**Cause.** M is found by an iterative solver (`few` in `src/turbmom/v2_bench_cap.py`) that stops once R - M S M is above minus 1e-9 of the largest motion and the price condition holds to the same line. Rounding, which differs between processors, sends it along another path to another point inside that line. Shown by `second_code/cap_line.py` (`logs/cap_line.log`), two sets of routines on one machine: the difference in B is 3e-4 with a line 100 times looser, 3e-5 with the line as it is, 4e-8 with one 100 times tighter, 2e-10 with one 10 000 times tighter. It isn't the threshold that calls for a cut (155 and 273 maps in every case, none uncertified), nor the range of R (its motion nearest the border 1e-6 stands at 1.6e-4).
**So** T and B with M hold to about 3e-5 on this net. They are printed with four decimals, of which the last can turn by one. The solver stays as it is: the runs on D and C and the bench use it. The 1% agreement with the second program doesn't feel it.
**D and C.** Nothing was run again for this. Their runs `border5` and `border7` move this line too, 10 times looser and 10 times tighter, since it is 1e-3 of the border; together with the border itself that changed no r or d by more than 0.001. The smallest margin of any word that is a miss is 0.008 (C, Q1, r), and that word rests on d; D's Q3 sits on its line and is undecided anyway.
