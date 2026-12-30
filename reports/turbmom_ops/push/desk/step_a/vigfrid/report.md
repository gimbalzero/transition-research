DESK REPORT step a, case 2 second working, check 5a (Vigfrid)

## Words
| Row | Word | Could it have failed? |
|---|---|---|
| Case 2, form as answers.md states it, orders b,c<a<d and b,c<d<a | **passes** | Exchange of the earlier newcomer and pair averages: yes, on how the push term is taken (dropping d's strain inside U from it fails). With the answers' wording fixed, the zero follows from the form's build at equal energies. Exchange of the later trio: no, zero by build |
| 5a, carrier given from outside | **passes** | No. By build |
| 5a, carrier longer than the trio, taken in as newcomer, second order | **passes** | No, once X is averaged as one whole (answers 1) |
| 5a, carrier shorter than the trio, taken in as a swirl of the net | **can't tell** (not settled by the declaration; counts against completeness) | |

The case 2 pass is at equal energies only, where claim (4) is exact. It does not test the value the maker listed as unforced away from there.
Orders where b or c is a later newcomer: not settled (below).

## Case 2: setup
da=-n_a a+A_a bc+f, db=-n_b b+A_b ac+D_b dc+f, dc=-n_c c+A_c ab+D_c db+f, dd=-n_d d+D_d bc+f. ΣA=ΣD=0, all energies F, stirring 2nF.
**Exact flow** (row is sound): the coupling drift has zero divergence and u.drift=0, so exp(-|u|²/2F) stays stationary. All pairs and trios stay at F or 0.

## Case 2: the form (order b,c < a < d)
r=(r_bb,r_cc,r_bc) in a given course d. G(t,s): propagator of (b,c) with d's strain. M=[[0,A_b],[A_c,0]]. m=n_b+n_c.
To lowest order in A, g_a=e^{-n_a(t-s)}, C_a=F g_a, and (5) reads
 X_a(t)=∫g_a(t,s){[G Z(s) G^T]_bc + A_a r_bc(t) r_bc(s)}ds,  Z=F(Mr+rM^T)+A_a[rr+rr], so Z_bc=F(A_b r_cc+A_c r_bb)+A_a(r_bb r_cc+r_bc²),
 Z_bb=2r_bc(F A_b+A_a r_bb), Z_cc likewise. **Z=0 at r=F·1.** Pairs: r obeys P0 with d, plus A_b X_cc+A_c X_bb in r_bc and 2A X_a in the diagonals.
Averaging over d: (1), i.e. 1/2 C_d × (full second derivative in d) + g_d(s,s') × (mixed derivative: full in d, and a kick of r at s')
with kick in r_bc of size E=D_d F² (= [rr+rr]B_d). <B_d> term: zero at this order. C_d=F e^{-n_d|Δ|}, g_d=e^{-n_dΔ}.

**First order.** r_bc1(s)=∫resolvent(s,σ)·S(σ)dσ with source S=-F D_d d(σ) (+ E·kick). The resolvent is causal (it includes a's A² memory).
**Second order.** Every term of X_a, r_bb, r_cc, r_aa is one of two kinds.
 (i) source × strain: G1(t,s)×Z1(s), or 2D d r_bc1 driving r_bb2, r_cc2. The source time σ1 is always before the strain time σ2.
     First term of (1): <S(σ1) d(σ2)> = -F²D_d e^{-n_d(σ2-σ1)}. Second term: kick at σ1, d-nudge at σ2: E g_d(σ2,σ1)=+F²D_d e^{-n_d(σ2-σ1)}. Sum 0.
 (ii) source × source: r_bc1(s)², r_bc1(t) r_bc1(s). First term: <S S> = F³D_d² e^{-n_d|Δ|}. Second: kick either one, nudge the other:
     E(-F D_d)[g_d(Δ)θ(Δ)+g_d(-Δ)θ(-Δ)] = -F³D_d² e^{-n_d|Δ|}. Sum 0.
r_bc and other ties average to zero by parity. So **<X_a>=0 at order A D², and <r_bb>-F, <r_cc>-F, <r_aa>-F = 0 at order A²D², all t, any losses.**
**Watch on time order.** A kick at s' later than a's vertex s leaves Z(s) unchanged, while d still strains inside G(t,s). No term of the first
part of (1) has that order, so nothing is left over. (In the exact flow too: the kicked equilibrium at s' is Gaussian, with no triple.)
**Later trio.** X_d=<d u_b u_c> by (5) is built on r with no d in it, which stays F·1 exactly (X_a=0 there). So its Z_d=F²(ΣD)=0 and X_d=0 for any U. By build.
**Order d before a** (a larger): the net is symmetric under a<->d with A<->D, so the same proof. Numbers below.

## Numbers (case2.py, run2.py, run3.py; my own program)
The equations above as ODEs (the memory integral is one extra table), d piecewise linear on the nodes, d-average by exact second-order jets over
the eigenvectors of the weight matrix of (1). F=1; n_a,b,c,d=(2,1,.4,.7); A=e(-1,.4,.6); D=f(1,-.3,-.7). t=3.
"t1", "t2" = first and second term of (1). For r_bb, r_cc the part without a (A=0) is subtracted; it too sums to zero.
| order, e=f | quantity | t1 | t1+t2 at h=.04 / .02 / .01 | extrapolated |
|---|---|---|---|---|
| a then d, .2 | X_a | -3.241e-3 | -2.81e-5 / -1.41e-5 / -7.09e-6 | +1.1e-9 |
| | r_bb part | -3.006e-4 | -2.07e-6 / -1.04e-6 / -5.23e-7 | -1.1e-10 |
| | r_cc part | -9.807e-4 | -6.17e-6 / -3.10e-6 / -1.55e-6 | -8.3e-10 |
| | r_aa | +3.162e-4 | +2.72e-6 / +1.37e-6 / +6.88e-7 | -1.7e-10 |
| a then d, .1 | X_a | -4.146e-4 | -3.53e-6 / -1.78e-6 / -8.92e-7 | +1.3e-10 |
| | r_cc part | -6.224e-5 | -3.87e-7 / -1.95e-7 / -9.76e-8 | -5.2e-11 |
| | r_aa | +2.021e-5 | +1.71e-7 / +8.62e-8 / +4.32e-8 | -1.1e-11 |
| d then a, .2 | X_d(earlier) | +3.192e-3 | +4.36e-5 / +2.20e-5 / +1.11e-5 | +1.2e-9 |
| | r_cc part | -9.195e-4 | -1.08e-5 / -5.44e-6 / -2.73e-6 | -1.2e-9 |
| | r_dd | +7.980e-4 | +1.06e-5 / +5.34e-6 / +2.68e-6 | +7e-11 |
| d then a, .1 | X_d(earlier) | +4.130e-4 | +5.51e-6 / +2.78e-6 / +1.40e-6 | +1.6e-10 |
Halving e=f: X falls 7.8 (order A D²: 8), pair terms 15.7 (A²D²: 16). Sums halve with h; extrapolated |sum/t1| below 5e-6 (t=1 and 3).
So each term is far above the numerical error and their sum is zero.

## Step 2: against the first working (hash of first/report.md as given in lines.md)
**The answers state reading N**, which that report called "stated nowhere": (1) with the full d-derivative in both terms, the excess acting as
a nudge, and d acting inside U also in the push term. Same in what it computes. The one extra in answers 2, g_d dX/dd <B_d>, is zero at this order.
It is not R (answers 1 excludes X from averaged r) and not G (G's push term lets d act only through the pairs).
**My disagreement:** G is not "(1) as written". It takes the full derivative in the first term and only part of it in the second.
answers 2 writes < d(a u_b u_c)/dd(s) B_d(s') >, a derivative of the whole quantity. A reading "d/dd at fixed r, explicit d only" in the push term
would also miss (X_a(t=3)=-2.97e-3 at e=f=.2), but contradicts that line and answers 1; I don't count it.
**G's formula is right.** By my algebra: what G leaves is minus the part of the push term with d inside U,
 2F³D_d/((m+n_d)(n_a+m)) × [A_b D_b/(n_a+n_d+2n_c) + A_c D_c/(n_a+n_d+2n_b)]   (u=s-σ1 integral gives 1/(m+n_d); the other two the rest).
| check | G by my program | formula / first report |
|---|---|---|
| their net, coupling .02, t=16 | 4.1753e-7 | formula 4.1765e-7 |
| their net, .2, t=16 | 4.022e-4 | formula 4.176e-4 (higher orders) |
| their net, .2 / .4, t=5 | 4.022e-4 / 2.886e-3 | theirs 3.92e-4 / 2.63e-3 (theirs brakes C_a,g_a: higher order) |
| my set, .2, t=3 | -2.691e-4 | late time -2.771e-4 |
Their net, their N at t=5: mine -2.7e-7 / -3.4e-8 (zero), as theirs. N's "miss 0" stands. (readings.py, late.py, cmpT5.py)
**Orders not settled.** Agreed with the first report: where b or c enters later (e.g. a, c, then b, then d), d's course ties the newcomer to a
smaller swirl. The step has no such term (da/dt has L_a a only besides B), and "newcomer free of the small ones" is then false. Not filled.

## Check 5a
**Given from outside** (a V to the end). The carrier only multiplies each leg at each place by exp(-ik∫V cos(dy+φ)). Waves 1+1-2=0, so the factors
cancel at every place in U, C_a, g_a together; the sea's equal-place energy is untouched (assumed: stirring homogeneous, which the check doesn't say).
(5) is exact at first order in the trio coupling for a given course. Memory ∫e^{-3τ}dτ=1/3 for every V, d, course and order of the legs.
In waves (check5a.py), neighbours |n|<=N kept; d only labels the waves and drops out:
| N | 0 (one trio) | 2 | 5 | 10 | 20 and 30 |
|---|---|---|---|---|---|
| V=1 | .26569 | .33068 | .33330 | .33333 | .33333 |
| V=3 | .14969 | .28990 | .32461 | .33276 | .33333 |
N=0 reproduces the printed "must fail" values .266 and .150, so the numbers can see that fault.
**Taken in as newcomer q** (after the trio, so q longer than it). Its push: q B_q(u,u) = -u.(M_q q)u, and carrying alone is anti-Hermitian leg by
leg, so the right side is zero for every u: B_q=0. The declaration's energy identity settles this. Then Sig_q=N_q=0, the second term of (1) is
zero, and the first is 1/2 C_q × second derivative of X[q], which is 1/3 for every course q: zero. Numbers: for random time courses, waves 6, 12,
20: product/e^{-3t}=1.00000000, |second derivative| below 2e-11. So 1/3 to second order; q's own loss and stirring (not given) don't enter.
(6) as printed is not used (answers 3).
**What the declaration doesn't settle.**
(a) "Any length d": for d shorter than the trio, order by size puts q before the legs. The legs' neighbour waves then have different sizes, are tied
to each other through q, and each enters as a newcomer to its neighbour. The step doesn't say how the product of three such legs is then built
(their averages over q must not be taken apart: that gives the "must fail" kind). I did not fill it. Counts against completeness.
(b) Also for a longer q: the declaration calls a "one swirl". Here a carried leg is a whole ladder of waves. I took the leg as one field with C_a
a full table over its waves. If the waves are separate swirls ordered by size, V ties the newcomer to smaller ones, which the step doesn't cover.

## What each word rests on
Case 2: the algebra above and the ODE program, both of the same reading (answers 1, 2), plus the first tester's separate program of N.
5a: exactness of linear motion in a given course, the energy identity, and the wave sums.

## Not checked
Second-order terms in a's own braking of C_a, g_a are third order and left out of my program. No runs at finite coupling count beyond second order.
No draws of the exact flow (the invariance argument is exact). Complex amplitudes in case 2. Nets beyond four swirls. Orders with b or c later.
5a with strain, with stirring not homogeneous, or as a short newcomer. Claim (4) away from equal energies: this row can't see it.
