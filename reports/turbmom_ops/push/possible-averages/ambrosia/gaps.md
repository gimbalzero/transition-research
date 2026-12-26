# Gaps between the card's form and the committed beds, and how each was filled. WRITTEN BEFORE ANY COMPUTATION
Ambrosia, 2026-12-26, commit f52eb3d. Read: AGENTS, brief, lines, card, the three card scripts, v2_equation_5/7, judge pages of 7, lopsided memory, Solvei's weak-shear pages, Annika's program.

G1 Strength of the noise. The card writes w_s with the "true coupling" and dW_s, and N_aa without a factor. Fifth form (parent) fixes the strength by a condition: where the
   memory is a number the averages are the classical closure, i.e. d<|a|^2>/dt gain = 2 theta |B|^2 R_b R_c. The card's own N_aa read with true couplings and int_0^inf ds gives HALF of that.
   Filled: noise variance 2 ds (equal to s running over both signs). The consequence of the literal reading is computed in A14. Reported as an entry point.
G2 Swirls. Every wave k is stored with its mirror -k, R_-k = conj R_k; trio k+p+q=0 with its mirror. du_a* = dF/da of a trilinear F; real noise, one for the trio.
G3 Bed S has no carrying. "c carries a and b": three antisymmetric pieces X_c(a,b), push t_a = X_c - X_b, t_b = X_a - X_c, t_c = X_b - X_a. For given t with t_a+t_b+t_c = 0 the X are fixed
   only up to one common tensor Y. Filled: the symmetric choice X_c = (t_a - t_b)/3 and turns. In fluid beds the true pieces. So W1 on S tests "one operator leg, two numbers", not carrying.
G4 Bed S has no pressure, so no h_s. Filled: h_a(s) = int_0^s dr sum over trios and stirrers c of <C^H C>, C = the coupling that hands a, stirred by A_r u_c, to the third swirl b. It is >= 0,
   grows with s, uses only A_r with r < s, linear in R, quadratic in M: the same structure as the seventh form. Strength 1 because then A^2 loses at age^2 what the third swirl gains (energy, exact at short age).
   V = the mirror part of -L at S = 0, i.e. d times unit. The lopsided straining S stays out of the memory, as the card says.
G5 Beds B and W use the seventh form's own h_s: h_k(s) = 1/2 sum_p int_0^s <C[A_r a_p]^H C[A_r a_p]>, C[a]v = grad Q(2 d_i a_j d_j v_i), Neumann Q; V = Stokes operator.
G6 Bed W for W1: the formula of section 5 (operator A_c on the carrier, g = [tr A^H A/tr 1]^1/2 for the carried, trace over the shapes of the plan wave). The vorticity weighting is only sketched
   in the card ([A]) and is not used. The mean flow is held (the lines). Shapes: 3 Stokes modes and 3 wall-normal vorticity modes per plan wave.
G7 Labels s: Gauss or trapezoid points with positive weights on a grid in log s. Any such grid is itself a process of the card's kind, so D0 and D2 are not touched by it; settling is checked where a number is quoted.
G8 A12. Bed B's waves are discrete; k - q for a swirl 30 times larger is no bed wave. Filled: the watched band is a smooth lopsided R(k) = P(1/3 + sh)P k^(-11/3) type spectrum (the card's kind of state) on a
   shell quadrature 0.5 <= |k| <= 2.5; h_s is computed from that R by quadrature with the form's own formula, at k, at k-q and for the large swirl itself; the large swirls are several directions +-q with energy
   equal to the watched band's. Effect = N_k(with) - N_k(without), split into the direct trios (k, k-q, q) and the change of like-sized trios through h. Reported over |N_k| of like-sized trios and over k V R_k.
   Second way: for q -> 0 the direct effect must be -(1/2) theta-weighted [X,[X,R]] with X = A_k^H A_k; computed separately.
   In addition bed B itself with a swirl at wave zero (A11), where no filling is needed.
G9 A11: the drawn velocity V enters as pair average V^2/3 times unit at wave zero, trio (k,-k,0). C[a] of a uniform a is 0 and C on a uniform v is 0, so wave zero neither fades nor makes fade.
G10 A3: A is computed from the copies' own sampled averages (as "through R" for a finite M), label grid the same 6 points in process and pair equation. Real noise by random signs (weak scheme of order 1), Heun. On bed S.
G11 Fail control of A1/A2 ("closure without damping of trios"): the settled rule with linear memory only (A1), and the pair-plus-trio equations with linear motion only (A2).
G12 Hold control "random copies" (two times): it has no one-time state for A1/A2. Replaced by the plain white-coupling process (A = number e^{-ds}), which is possible by construction and one-time. Weaker control; said so in the report.
G13 A5/A6 compare with fixed-place exact motion on S; on bed B the memory is a path memory, so A6 uses form (2) of the judged page there. The memory A^2 of the form is an assumption and not the response of its own process: both are printed.
G14 A16: first order in S, round state at R_lambda 285, Kolmogorov units, S t_eta = 0.0319, T = 2/0.0319, window k eta = (4..16) x 4.30e-3, mean over 13 points (archive's reading). One-time equation: present R in source, loss and memory at every moment;
   no straining in the trio. "Stopped": the round state is followed with its own present-state equation (memory recomputed each step). Controls: 1c-type settled (0.408/0.035), seventh form kept 0.178/0.206 (archive, Solvei, "OWN changed").
   KNOWN TO ME BEFORE: that archive value of W0 with stirring kept.
G15 A17: count only, W1 and W0 between walls, from the formula.
KNOWN OR EXPECTED BEFORE COMPUTING (said openly): the card's own numbers for made-up memories; by reading, tr(1) over the shapes of a plan wave grows without end between walls while tr A^H A stays finite for s > 0
   (viscosity), so I expect g to depend on the number of shapes. This is tested under A13 (numerics must settle within 1%).
