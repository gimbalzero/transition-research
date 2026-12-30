DESK REPORT step a after repair, case 2 with a tie (Hallfrid)

## Word
**Passes; could have failed. The pass rests on one sentence** (declaration section 3: a strong newcomer "enters as endlessly many weak,
independent, Gaussian pieces"). With one (1) for the whole of a, using its full C_a and g_a, the exchange <e b c> does not stay zero.
The part that turns that into a pass is a hand argument, not a program (section 4). A second reader should check it first.

## 0. Net and notation (real amplitudes)
Trio e: de+=al b c, db+=be e c, dc+=ga e b. Trio a: da+=P b c, db+=Q a c, dc+=R a b. Trio d: dd+=p a e, da+=q d e, de+=s d a. Each set sums to 0.
X1=<e b c>, X2=<a b c>, X3=<d a e>. N=n_b+n_c. g_x(t)=exp(-n_x t). h = g_e convolved with exp(-N t).
Numbers: losses a 1.3, e .9, b .7, c 1.7, d .6; (al,be,ga)=(1,-.3,-.7); (P,Q,R)=(.8,.5,-1.3); (q,s,p)=(.9,.4,-1.3); F=1.
Exact flow: the Gaussian with equal energies is invariant (sum of squares kept, divergence free), so X1=X2=X3=0 and every pair average stays.

## 1. By hand
**Orders.** Changing the sign of one swirl flips the couplings of its trios. So no pair average or exchange has a term with each of the
three trios' couplings exactly once. The first ring quantity is <a e> at (e)(a), without d; with d it is (e)(a)(d)^2.

**e enters.** g_e, C_e=F g_e, table of y=(e, bc) at d=0: <e(t) bc(s)> = +al F^2 h(t-s), <bc(t) e(s)> = -al F^2 h(t-s), t>s. Both equal the exact
first order. The page spells only the second; the first is the same claim with the other entry. (Using the second's formula for both would
turn d(t)-d(s) below into d(t)+d(s) and break the balance.)

**a enters, d's course given.** K=q d at e, K'=s d, m=(s d, -PF) on (e, bc). For t>s, tau=t-s:
  Sig = qs d(t)d(s) g_e - PF al h (q d(t)+s d(s)) - P^2 F exp(-N tau)
  N   = q^2 F d(t)d(s) g_e + qP al F^2 h (d(t)-d(s)) + P^2 F^2 exp(-N tau)
  N + F Sig = -p F d(s) [ q g_e d(t) - PF al h ].      So d given from outside (p=0) gives C_a=F g_a exactly.
(10) at d=0: <a e> = al P F^2 (int h g_a - int h g_a) = 0; X2 = P F^2 (-int e^{-N} g_a + int e^{-N} g_a) = 0, for any losses.

**Why <a e>, X2, X3 vanish.** Given d, Sig, N and (10) are those of a and e tied by d and coupled linearly to a Gaussian bath (the e, bc of e's
step) whose answer and two-time table obey equilibrium (answer x one-time table), also for the third kind of entry. At d=0 that is an
equilibrium; the tie terms conserve q+s+p=0. d's (1) with claim (4) is then second-order perturbation theory of an invariant Gaussian.
Lowest X3: -pF^2 int g_d g_a g_e (brake, from d<a e>/dd) + pF^2 int g_d g_a g_e (push) = 0.
This needs d's push to be carried by the linear response of the whole law (the nudge of <a e> also moves <abc>, <aa>, <ee>).

**X1, the earlier trio, when a enters** (next order claimed: (e) x (a's pair coupling)^2 x (d)^2 in the exchange).
(e)(a)^2 without d, and (e)(d)^2: zero, exact. The ring term (e)(a)^2(d)^2 depends on how a is taken in:
 W (one (1) for the whole of a, C_a and g_a from the a-step): ties enter X1 only to second order, although the repair says "ties kept whole".
 Pc (declared: weak pieces, each by (1)): M from one piece and the ties from another; this gives ties whole.

## 2. Program of the form
**<a e>, X2, X3** (march.py: (3),(8)-(10) marched from t=0 to 9, a taken whole, d's (1) to second order, d's push by the linear law written with
helper variables). lam multiplies all nine couplings. "parts" = the two terms of <a e> that must cancel.

| lam | dt | <a e> | X2 | X3 | parts of <a e> |
|---|---|---|---|---|---|
| 1 | .15 | -7.3e-4 | -3.2e-3 | 1.6e-3 | -.0600 / +.0593 |
| 1 | .075 | -1.9e-4 | -7.8e-4 | 4.0e-4 | -.0595 / +.0593 |
| 1 | .0375 | -4.7e-5 | -1.9e-4 | 9.9e-5 | -.0594 / +.0594 |
| .5 | .15 | -2.1e-4 | -1.2e-3 | 4.8e-4 | -.0059 / +.0057 |
| .5 | .075 | -5.4e-5 | -2.9e-4 | 1.2e-4 | -.00578 / +.00573 |
| .5 | .0375 | -1.4e-5 | -7.3e-5 | 2.9e-5 | -.00574 / +.00573 |

All fall as dt^2 to zero: no miss. Without d's push, <a e> would be left at -.059 (lam=1): the test can see a miss.

**X1, reading W** (linear algebra, exact in time; coefficient of al (a)^2 (d)^2; exact total 1e-17):
  miss = -0.0787 with d's push as the linear response; +0.0779 if X1 gets no push from the <a e> nudge (it has no <a e> among its arguments).
  At a's pair coupling x0.2, x0.1: miss = -3.18e-3, -7.90e-4 (ratio 4.0, as its square); Hermite cut 5 against 7 differs by 6e-5 of the miss.
  Controls: at (e)(d)^2 the form's first term equals the exact one to 1e-9.

## 3. Another order: b, c, a, e, d
This is the mirror image (a and e swap), allowed by "any order may be used" if the sizes in the row are not taken as fixing it.
<a e>, X3 and the trio now entering first: zero as above. The other trio at the ring order, reading W: miss -0.0244 (mirrored numbers).
Reading Pc: the argument of section 4 holds for any numbers, so it passes too. The order b,c,e,d,a was not tried.

## 4. X1 under the declared pieces
With pieces, each piece's own C and g are free, and the ring term is half of (piece j's (1) in the net dressed by piece i), both orderings.
Check: one more piece added to the exactly solved net gives 0.47525 = 2 x the exact ring coefficient 0.23762 (d constant), as it must.
Claim (4) drops something here: the dressed net is not Gaussian, and j's push then has chance excess beyond pairs (third cumulants x pairs,
and fourth ones). Given a slow d: exact X1 = 0.2376, form = 0.2195; the three dropped parts (push/action: P/M .0130, P/tie .0117, tie/M .0115)
all vanish for p=0, as they must. So **given d the form is not exact.** (The piece i's own error, with a_j given, has no d^2 part.)
**The average over d of what is dropped is zero** (algebra, not programmed): it is linear in the dressed net's departure from Gaussian.
 (a) push P, action M: the kernel has no d; the departure averaged over d with d's push is the true one, which is zero at equal energies.
 (b) the other two carry one d in the kernel, at s>=s'. E[d(s) dep(s')] = free part F int e^{-n_d(v+w)} h(w) dw + push p int e^{-n_d(v+w)} R(w) dw,
     v=s-s'; h = linear answer of the departure to d, R = to a nudge of <a e>. On the d=0 Gaussian, the tie operator applied to it is
     -p d a e/F times it, so F h + p R = 0 for every w. Hence zero.
So X1 = 0 at this order under Pc, with d's push included.

## 5. Unequal energies (numbers only; own stirring holds E_a 1.5, E_e .6, E_b 1.2, E_c .8, E_d 2)
Third order, the first where claim (4) or a listed choice acts. Coefficient of the named couplings. Terms cubic in one trio are left out.
All six are zero in both columns at equal energies. W and Pc do not differ at this order.

| exchange, couplings | exact | form | by |
|---|---|---|---|
| X1, (e)(a)^2 | +0.1585 | +0.1751 | (1); pairs-only nudge: +0.1872 |
| X1, (e)(d)^2 | -0.0701 | -0.0649 | (1), (1) |
| X2, (a)(e)^2 | +0.0204 | +0.0623 | (10); if the single e is nudged too: +0.0522 |
| X2, (a)(d)^2 | -0.1151 | -0.1278 | (10), (1) |
| X3, (d)(e)^2 | -0.0424 | -0.0412 | (10) for d; by the replaced (5): -0.0271 |
| X3, (d)(a)^2 | -0.0352 | -0.0348 | (10) for d; by the replaced (5): -0.0502 |

(10)'s first term, U^ m, moves singles and pairs only; at unequal energies the standing triples are also moved. (5) and (10) then differ.
Where two values are shown the pages' wording gives the first; no word is attached.

## What the word rests on
1. "One strong newcomer (chosen now). It enters as endlessly many weak ... pieces", applied to a when it changes e's trio. The next sentence
   ("a check to second order in each newcomer's coupling is allowed") does not license one (1) here: the term is fourth order in a's legs.
2. d's push uses the linear response of the law (answers 2, "dX/dr ... with the past of r changed from s' on"). With no response of a quantity
   that lacks <a e> among its arguments, sections 1-2 would not cancel.
3. Section 4's hand argument.

## Not checked
No program of the Pc average for X1. Under Pc, <a e>, X2, X3 rest on the same argument, not on a computation. Complex amplitudes. Later
times than 9; d other than slow in the given-d numbers of section 4. In section 5, X1 (e)(d)^2 and X2 (a)(d)^2 by one route only.
Files here: march.py (section 2), form_avg.py t2.py t5.py t6.py (reading W), pieces.py t3.py t4.py t9.py (pieces), t7.py t8.py (section 5).
