# The share of one trio in the path-read memory kernel (Walburgis)
Read so far: push/candidate/page.md, its ruling, push/next-form/page.md, the box audit. NOT opened: push/wall-averages/, any program.
Time stamp of part 1: Sun Dec 27 19:20:29 UTC 2026

## 1.1 Setting
Partner field u = u_q e^{iqx} + u_-q e^{-iqx}, u_-q = u_q^*, averages over u only through C_q(r,r') = <u_q(r) u_q(r')^H>.
D0 = d_t + U.grad;  Dv a = D0 a - a_y U' e_x (shifts; solved by J).  Zeroth order: D0 g = Λg, D0 u = Λu.
Shifts: Dv eta_±q = u_±q, Dv eta' = g.
Cut equations, one leg only (k+q=m kept, k-q dropped):

    D0 w1 = Λ w1 - P[u_q, g]           (wave m; = v1 of the page)
    d_t w2 = L w2 - P <[u_-q, w1]>     (wave k)

Useful: D0 (a.grad)b = (Dv a).grad b + (a.grad) D0 b;   D0 a_i a'_j d_i d_j b = ... - a_y a'_y U'' d_x b.

## 1.2 What "read on nudged paths" can mean
The full reading adds X to w2: X = S + Z + D, with fields moved along paths. In a cut set nothing is carried along
paths any more: products are missing, so no particle keeps anything. The reading is then a DEFINITION, a second-order
change of variable A = g + w2 + P X_m. Every X_m that starts from zero has an exact rate:

    dA/dt = L A + B[X_m] + P { bare(X_m) - <[u_-q, w1]> - <(eta_-q.grad) P[u_q,g]> },

bare = what D0 gives when it hits a shift (not a last field). What is forced by the leg: the terms holding w1,
    S_m = <(eta_-q.grad) w1>,      Za_m = <(a.grad) u_-q>,  Dv a = w1.
Their bare parts cancel <[u_-q,w1]>. All other terms ("kinematic": only u, u, g) hold no w1. The paths make
them for both signs at once, and nothing in the cut equations says which half goes with the leg.
So the reading is NOT unique; three natural ones:

**P, pressure only.** Ask that no bare product is left except inside a pressure (that is what makes (5)-(8) what they are).
Needed: bare(kinematic) = <(eta_-q.grad)[u_q,g]> + something that is the nudge's shift of a mean force. Solved by

    Zb_m = <(b.grad) u_q> + <eta'_i eta_-q,j d_i d_j u_q>,   Dv b = (eta_-q.grad) g + (eta'.grad) u_-q + eta'_y eta_-q,y U'' e_x
    D_m  = E_ij d_i d_j g + (d_m.grad) g,   Dv E = <eta_-q (x) u_q>,   Dv d_m = <(eta_-q.grad) u_q> + E_yy U'' e_x
    h_m g = - P <(eta_-q.grad)(1-P)[u_q,g]>,      F_m = <(u_-q.grad) u_q>
    dA/dt = L A - h_m g + B[S_m + Za_m + Zb_m + D_m] + P (eta'.grad) F_m

    B[X] = P X^ - P U.grad X - L P X;  last fields: w1 in S_m, u_-q in Za_m, u_q in Zb_m, g in D_m.
Proof: bare(Zb) = (eta_-q.grad g).grad u_q + ((eta'.grad)u_-q).grad u_q + g_i eta_-q,j d_ij u_q + eta'_i u_-q,j d_ij u_q
= (eta_-q.grad)(g.grad)u_q + (eta'.grad)(u_-q.grad)u_q;  bare(D_m) = (eta_-q.grad)(u_q.grad) g.  U'' cancels in both. QED.
In words: D is ordered in time (E holds eta_-q made before the u_q that it meets), and in Zb the LAST partner is u_q,
the one of the leg, while in Za it is u_-q. In terms of C_q: eta_-q(r) = int J u_q(r')^* so every average is C_q(r,r') or C_q^*.

**W, by wave.** Keep the page's eta'1 whole at wave m: Z = <(eta'1_m.grad)u_-q> + <eta' eta_q dd u_-q>, i.e. Zb with q -> -q.
Its exact rate needs an EXTRA bare term  P{ (eta_q.grad)(g.grad)u_-q - (eta_-q.grad)(g.grad)u_q } + matching F.
W without that term isn't the rate of any of these readings.

**R, real paths.** Kinematic terms of both signs, w1 of one. Exact rate = P's + B[Zb+D of -q] + F_-q
+ P<(eta_q.grad)[u_-q,g]>, a bare term without pressure.

Also possible: half of the two-signed D (and half F) for each leg: differs from D_m by its odd part, needs a bare term too.

## 1.3 Unique?
- Any X'_m = X_m + O with O odd under q -> -q gives the same sum over both signs. So the judged kernel fixes the even part only.
- The choices differ AT second order: O ~ age² like S, Z, D; its bare term ~ age like h. Not a higher-order matter.
- With "no bare product left" the share is unique among all combinations of these terms: bare(O) = 0 for every history of u and g
  means O itself, its integral along paths, is zero.
- So: P is the one share with the printed form (5)-(8); others are exact only with an added bare term. That is a choice of form, not
  a law. In physics the cut flow has no paths; P is the reading in which the leg's advective products are all removed.

## 1.4 Uniform gradient, no walls
E_ij k_i k_j is a number per wave: D_m drops, for each share. q.u_±q = 0: F_m, d_m.k and the last part of Zb drop. Left of Zb:
    P: -int <u_q(t) k.eta_-q(r)> q.g(r) dr = - c_q(r,t) q^T,       W: + c_q(r,t)^* q^T.
Opposite SIGN, also for real C. The sum over both signs is the same: c_-q = -... c_q^* and q odd. The page [NF] (7) prints + c^* q^T = W,
without a bare term. So on a set where k-q is cut, [NF] (7) as printed isn't P's share, and as W's it lacks
2 Re c_q(t,t) q^T g. PREDICTION (before looking): if the box program sums over the q with k+q inside and uses (7), its Z is off at the
rim of the net, h and S are right; the error is B acting on it: zero without gradient and viscosity, first order in S and nu.

## 1.5 Predictions for my check
P: miss at difference level for one leg; W and R without bare term: miss of order one; P(q)+P(-q) = judged.
Uniform slip: q -> 0: w2, S, D = -1/4, 1/2, -1/4 of (k c t)²: P sums to zero leg by leg; R leaves -1/4 of it.
Energy: any share; T is one number for three legs. No slip: every term of X_m has eta_-q, a, b, E or d_m in front, all zero at the wall:
X_m vanishes there, P X_m slips, as judged.

Part 2 opened design.md section 2, one2.py, wc.py at Sun Dec 27 19:20:49 UTC 2026, after the hash 652ef3eada88 of the text above.

## 2.1 What the design has, against mine
| Term | design.md section 2 | mine (P) | |
|---|---|---|---|
| S | leg's own (one2.py), not written out | S_m | same |
| D: T_ij, d | int <eta*_i u_j>; <(eta*.grad)u> + U'' T_yy e_x | E, d_m | same |
| h | leg's own (one2.py) | h_m | same |
| Z, first part | a from v1 + (eta'.grad)u, on u* | a from v1 only | differs |
| Z, second part | b from (eta*.grad)g + U'' part, on u | b also holds (eta'.grad)u* | differs |
| Z, last part | <eta'_i eta*_j d_i d_j u> | same | same |
| F | eta'_i <u*_j d_i d_j u + (d_i u_j) d_j u*> | (eta'.grad)<(u*.grad)u> | differs |

Theirs = mine + O, O = <(c.grad)u*> - <(c~.grad)u>, Dv c = (eta'.grad)u, Dv c~ = (eta'.grad)u*. bare(O) = eta'_i <(d_i u_j)d_j u* - (d_i u*_j)d_j u>,
exactly the difference of the two F's. So theirs is exact too.

**Correction to 1.3 (my own text above).** "Unique among all combinations" is wrong as written. I had asked that the rest be the nudge's shift of
a mean force; my F_m is (eta'.grad) of the leg's own mean force, theirs isn't a gradient of one force. If only "bare terms may be a pressure or
eta' times a partner average" is asked, both pass, and so does any mixture P + lambda O. If F must be (eta'.grad) of the force that the leg's
products make, only P is left. O is odd in q, of second order, and zero in a uniform gradient (q.u = 0). D, S, h are the same in both.

## 2.2 Box
[NF] (7) for one q is W, as predicted: Z's first term must read - c_q(r,t) q^T for a leg whose partner (k,-q) is cut (real or complex C).
Equal rule for real C: sum the printed term only over q with BOTH k+q and k-q inside; where only k+q is inside, turn its sign.
"Real averages hide it" (design) holds for D and F, not for Z.

## 2.3 What came out
All four predictions of 1.5 held (trio_wall.log, trio_box.log). Not foreseen: K as a second exact share (2.1).
