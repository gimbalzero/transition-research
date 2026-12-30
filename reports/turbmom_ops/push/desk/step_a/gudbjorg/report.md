DESK REPORT step a, case 2 (Gudbjorg)

## Word: CAN'T TELL
The answer turns on one thing the sheets don't settle: at the last average, is the larger swirl's strain INSIDE the earlier newcomer's memory
(U, hence its C, g and X) averaged over that swirl's course, and with what push beside it?
- Reading R, (6) as written (P', P'' are variations along r only): the miss is zero, all orders. Passes.
- Reading G, (1) as written (full second derivative d2r/dd dd, push term as (4) gives it): exchange and pair averages miss at order alpha^2 beta^2. Fails.
carried_form says "(1) is not needed beside (6): it is the same change written out". On this net (1) and (6) are not evidently the same.

## Net and exact flow
Real swirls a,b,c,d. Trio 1 (a;b,c), couplings (al_a,al_b,al_c), sum 0. Trio 2 (d;b,c), (be_d,be_b,be_c), sum 0. Losses n_a..n_d,
all energies F, stirring power 2nF, independent Gaussian start. da/dt=-n_a a+al_a bc+f, db/dt=-n_b b+al_b ac+be_b dc+f,
dc/dt=-n_c c+al_c ab+be_c db+f, dd/dt=-n_d d+be_d bc+f.
Exact: the quadratic drift has zero divergence (no swirl in its own term) and u.drift=0 (couplings sum to 0 per trio), so it leaves
exp(-|u|^2/2F) unchanged; each OU part does too. Hence for all t: energies F, pairs 0, <abc>=<dbc>=0. The row is sound.

## The form, order of entry b,c < a < d
P0: r = (bb,bc,cc), dr/dt = -(n r + r n) + 2nF; r=F.1. U0 = G(x)G.
Newcomer a (V = d's course): G(t,s) propagates du/dt = [-diag(n_b,n_c) + d(t) S] u, S=[[0,be_b],[be_c,0]]; r,U = G(x)G carry this strain.
  Mr+rM^T = (2al_b r_bc, al_b r_cc+al_c r_bb, 2al_c r_bc);  [rr+rr]B = al_a (2r_bb r_bc, r_bb r_cc+r_bc^2, 2r_bc r_cc)
  Sig = al_a [U(Mr+rM^T)]_bc;  N = al_a [U[rr+rr]B]_bc + al_a^2 r_bc(t) r_bc(s);  C, g from their Dyson equations
  (5): X_ij(t)=<a u_i u_j> = int U(Mr+rM^T) C ds + int {U[rr+rr]B + r_ij(t) al_a r_bc(s)} g ds;  X = X_bc;  T_a = al_a X
  P now: dr/dt = P0 + (2al_b X, al_b X_cc + al_c X_bb, 2al_c X): depends on past r, and on d through U, r.
Newcomer d (u = a,b,c): Sig_d = B_d U M_d r, N_d = B_d U[rr+rr]B_d, C_d, g_d; middle term X^d = int U M r C_d + int U[rr+rr]B_d g_d;
  last term 1/2 P'':<dr dr>, <dr dr> = nudge x nudge (C_d) + twice nudge x push-made excess (g_d).

## Reading R: algebra (zero at every order)
At r = F.1 the sum-zero rule gives [rr+rr]B = -F (Mr+rM^T) for any newcomer. So N = -F Sig, and the Dyson equations give C = F g, any U.
Hence X = 0 for a; and for d: X^d = 0. In <dr dr> put k = U M r; excess = -F k:
  <dr(s1) dr(s2)> = int int k(s1,x) k(s2,y) [C_d(x,y) - F g_d(x,y) - F g_d(y,x)] = 0   (U causal, as the table defines it).
So <dr>=0 and the averaged exchange, X[r_bar] + 1/2 X'':<dr dr>, is 0. Unequal losses don't enter. But note what is averaged: the average
of X[r;d] here never differentiates d inside U. It is not the average over d of the X that the form gives for a given course d.

## Reading G: algebra (not zero)
Average the form's own X[d] (exact for each given d at order al^2) with (1): 1/2 C_d full second derivative, plus g_d <d(..)/dd B_d>.
(4) defines the push term through U acting on pairs only. Everything through r then cancels as above. Left: derivatives of U inside X.
Let Y = F(Mr+rM^T)+[rr+rr]B. At r=F.1, Y=0, so d2U/dd dd (acting on Y) gives nothing; the mixed term dU/dd x dY/dd survives:
  dr_bc(s) = -be_d F int_0^s e^{-m(s-y)} d(y) dy  (m=n_b+n_c);  dY_bb = -2F al_c dr_bc,  dY_cc = -2F al_b dr_bc
  X = int ds e^{-n_a(t-s)} [G1_bc e^{-n_c(t-s)} dY_cc + G1_cb e^{-n_b(t-s)} dY_bb],  G1_bc = be_b int_s^t e^{-n_b(t-x)} d(x) e^{-n_c(x-s)} dx
With <d(x)d(y)> = F e^{-n_d|x-y|}, late times, lowest order:
  <abc> = 2F^3 be_d /[(m+n_d)(n_a+m)] * [ al_b be_b/(n_a+n_d+2n_c) + al_c be_c/(n_a+n_d+2n_b) ]
Order al*be^2 (T_a: al^2 be^2), the lowest not zero by build. Generically nonzero, for unequal AND equal losses (exact: 0).
Pairs then leave F: r_bb-F = al_b <abc>/n_b, r_cc-F = al_c <abc>/n_c, r_aa-F = al_a <abc>/n_a (balance; aa not run), order al^2 be^2.
Trio 2's <dbc> stays 0 at this order in this order of entry.

## Third reading N (stated nowhere; shows where the difference sits)
As G, but the push also acts inside U ("excess treated like a nudge" there too): push = nudge x (-F g_d) everywhere, miss 0.

## Numbers
F=1, al=eps(1,.4,-1.4), be=eps(-1.2,.5,.7), n_a,b,c,d=(.7,1,1.9,.5). form.py marches the form from t=0 (T=5), C and g with the brake,
second derivatives by finite differences over the whole course of d, push term computed separately. Steps .1/.05/.025, first-order
scheme, extrapolated twice. R is zero by algebra, so its residue measures the numerical error.
| eps | <abc> G, dt .1 / .05 / .025 | G extrapolated | formula | R extrap. | N extrap. |
|-----|-----------------------------|----------------|---------|-----------|-----------|
| .4  | 2.85e-4 / 1.360e-3 / 1.971e-3 | 2.631e-3 | 3.341e-3 | -4.7e-6 | -3.7e-6 |
| .2  | 3.4e-6 / 1.843e-4 / 2.848e-4  | 3.921e-4 | 4.18e-4  | -6.0e-7 | -4.6e-7 |
| .1  | -                             | 5.13e-5  | 5.22e-5  | -7.3e-8 | -5.6e-8 |
| .05 | -                             | 6.49e-6  | 6.53e-6  | -8.2e-9 | -6.1e-9 |
G/eps^3 = .0411, .0490, .0513, .0519 -> .0522 (formula). R at dt .025 before extrapolation is -5.6e-4 (eps .4), halving with dt.
Miss/numerical error (last extrapolation change 7e-6 at eps .2) is above 50.
| pairs, G extrap. | r_bb-F | r_cc-F | R residue (bb, cc) |
|---|---|---|---|
| eps .4 | 4.17e-4 | -7.82e-4 | -5e-6, -6e-6 |
| eps .2 | 3.02e-5 | -5.90e-5 | -1.2e-6, -1.1e-6 |
/eps^4 at .2: .019, -.037; balance with the formula: .021, -.0385.

## Exact flow beside it (same net; 1.6e6 draws, t=5, steps .05 and .025, split OU / RK4; draws.py)
| eps | <abc> | <dbc> | largest |energy-F| |
|-----|-------|-------|--------------------|
| .4 (dt .025) | -3.3e-4 +- 7.7e-4 | 1.0e-4 +- 6.0e-4 | 2.5e-3 +- 1.2e-3 |
| .2 (dt .025) | -2.7e-4 +- 5.9e-4 | 9e-5 +- 5.0e-4   | 2.4e-3 +- 1.0e-3 |
| 1.0 (dt .025)| 1.1e-4 +- 9.5e-4  | 7.7e-4 +- 5.6e-4 | 2.0e-3 +- 1.6e-3 |
All consistent with zero (same seeds across eps). The draws are too coarse to see a miss of G's size at eps .4 (about 3 sigma); the exact
zero rests on the invariance argument above, the draws only check it.

## Second order of entry (b,c < d < a: the two trios exchange roles)
R: zero by the same proof. G: <dbc>/eps^3 = -.0406 (eps .2), -.0428 (eps .1), formula -.0435; R residue -4e-5, N -8e-5.
The relabelling is the only other clean order on four swirls: any order with b or c as a second newcomer makes the larger swirl couple the
newcomer to a small one through V, which the step (S, M, L_a) does not say how to treat.

## Tries to break the G miss
- Brake and push of d left out? No; both in. (Nudge alone gives <abc>/eps^3 = .14 at eps .4 and .19 at eps .2: a different number.)
- Brake of a in C, g: in the program; only changes higher order. <B><B> in N: in. Unequal energies for one course: only the average is used.
- Real amplitudes used. The sum-zero identity behind the cancellations holds with conjugates too; the complex case was not run.
- Wrong reading? This is where it rests: the sentence "(1) ... is the same change written out" against "P', P'' the first and second
  variation of P along r(t)", and what d r(t)/da means when the earlier newcomer's memory holds the later one's course. Symbols: P, P'' in (6);
  d2r/da da and <d(uu)/da B> in (1); "the same averaged over V" for X.
  For R: the table and "(1) is not needed beside (6)" name (6) as the computation. For G: (1) is the page's step, its derivative of r(t)
  takes in all d-dependence, and "X ... V given; then averaged over V" asks for the average of X[d]. I do not choose.

## Not checked
No second hand. Complex waves; nets of more than four swirls (R's proof covers any net where each step is defined); orders with
newcomer-small ties; orders beyond alpha^2 beta^2 under G (program is second order in d by construction); r_aa under G; the two-time
<dr dr> if someone read the push-made excess as acting backwards in time (U is defined forward only); stationary late-time march
beyond T=5 (T=7 spot check: G/eps^3 .0518 at eps .05).
