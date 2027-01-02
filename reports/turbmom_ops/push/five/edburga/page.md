# Squares and one account, both: keep the possible stirrings, not a list of pictures (Edburga, 2 January 2027; one hand, UNJUDGED)

**JUDGED (Tibba, 2 January 2027, [report](../../../judge/push_five_squares_and_one_account_derivation.md)): UNSOUND as written; the form itself is sound.** Withdrawn: the table against pairs (the copied pairs program loses energy in its first half step; against converged pairs the form is nearer in 16, 8 and 5 of 24 nets at times 1, 2, 3, and medians at time 1 are about equal), the loss row, "the smallest set", and the general sentence of the claim (pairs are a list of pictures and have both). Stands: averages of a real random motion, energy kept, exact through g^4 for energies, two-time averages, kicks and answers (not for fourth averages). It fails as this form under a random ride and over long lossless times; a stirred, fed flow wasn't reached.
All numbers screen-grade (our own equations on made-up nets of three and seven waves; no flow).

## Claim (it could be wrong)
**A closure gets possible kicks and an exact energy account together when what it restricts is the random fields allowed to exist; restricting the list of pictures gives the account but not the squares.**
The smallest such set that is exact through g^4: every swirl is built from at most three independent draws.

**Not new in substance.** This is the Wiener-Hermite (polynomial chaos) expansion of the 1960s. Abstracts seen through a search (no paper read): Orszag & Bissonnette 1967 call truncated forms unsuitable at high Reynolds number; Canavan 1970's Lagrangian one conserves energy but doesn't relax. It is what my question leads to, and I report what it does on our nets.

## Smallest case by hand
Three filled swirls q, r, s and one empty m, reached by three paths of strengths X1, X2, X3. Each path is a vector; m's energy at first is the squared length of the sum, t^4/4 times
    X1^2 + X2^2 + X3^2 + 2 sum V_i.V_j X_i X_j.
Pairs: the three vectors at right angles. Flow: all three are one vector (the draw q r s), giving (X1+X2+X3)^2. Any angles give possible kicks; only "one vector" is exact. That vector is a product of **three** draws, so the smallest set holds degree three. Degree two gives m nothing at t^4.

**Why not with copies of swirls** (on record, not mine: T0988, T0960, T1011, `rings/inventor/card.md`). Any model made of tied copies has both squares and account, but weight one on the four-trio loop forces the copies apart into the flow itself. I re-derived the Cauchy-Schwarz step before finding these.

## Equation
dx_k/dt = P3 [ N_k(x,x) - nu_k x_k ],   x_k = sum over |a| <= 3 of c_ka(t) He_a(xi)/sqrt(a!)
xi: one Gaussian draw per wave filled at the start; P3: orthogonal projection on polynomials of degree <= 3; energy of wave k = sum_a c_ka^2.
It is one scalar: the action E int b.(da/dt - N(a,a)) with a, b confined to that space; b -> b + e(t) a is allowed there and gives the account.

## Demands
| brief's demand | status | why |
|---|---|---|
| (2) only possible kicks and energies | holds, by build | every average is an average over an actual random field |
| (3) swirls make no energy | holds, by build | E[x.P N(x,x)] = E[x.N(x,x)] = 0 |
| (1) exact through g^4, one trio too | holds | checked below |
| (4) turning of the axes | holds for a round start (argument, not run) | degree is unchanged by rotating draws |
| (4) common ride | **fails** | by hand below |
| (5) no number or border | **fails in two places** | degree 3 is an assumed end; the start instant is preferred |
| (6) payable in a real flow | **fails** | states per wave grow as the square of the number of waves |
| long times without loss | **fails** | below |

## Checked (lines in lines.md, written first; all five came out as written)
- One trio, error against quadrature truth: degree 2 grows as t^4, degree 3 as t^6, degree 5 as t^10. Second check: the empty wave's m^2/t^4 = .0624 (hand .0625; pairs 1.0625) and 2.248 (hand 2.25; pairs .75); degrees 1 and 2 give 0.
- 24 seven-wave nets, summed miss of seven energies against drawn copies:

| t | nearer than pairs, all | all-alive nets | medians: three draws, pairs, pairs + loop |
|---|---|---|---|
| 1 | 23 of 24 | 7 of 8 | .019, .143, .139 |
| 2 | 12 of 24 | 0 of 8 | .18, .17, .15 |
| 3 | 9 of 24 | 0 of 8 | .47, .18, .17 |
- One trio alone, miss (three draws, pairs): t .5: .001, .024; t 1: .039, .045; t 2: .33, .13; t 3: .42, .06.
- Loss without stirring (6 nets): loss 1, nearer than pairs at all three times in all six (about 3 times or more). Loss .3: nearer in 6 of 6 at t 1, 3 of 6 at t 2, 2 of 6 at t 3.
- All waves at equal energy (truth stays put): degree 3 drifts by up to .17 to .81 of a wave's energy by t 2; the total stays exact.
- Higher degree delays the failure but slowly: degree 7, three-draw nets, miss at t 3 still up to .56.
- Common ride, one wave, exact by hand: R = .908 cos(.742 tau) + .092 cos(2.334 tau) against exp(-tau^2/2): .61/.61 at tau 1, .08/.14 at 2, **-.48/.01 at 3**.

## Where squares and account part, for pictures
At g^4 the crossed terms 2 X_i X_j sit in the loop picture and the squares X_i^2 sit inside pairs' dressed line of one partner. To be one square they must be held at the same depth; a line C_p doesn't say which part of p came from which two swirls. This is a reading of where it breaks, **not a proof** that no set of pictures can do both; Kraichnan's solved-corner equation is still open (T1011's judge).

## Choices
| choice | forced by |
|---|---|
| Orthogonal projection | the energy account |
| Polynomials in Gaussian draws | Gaussian start; nothing in a fed flow |
| Degree 3 | lowest that is exact at g^4; **nothing forces stopping** |
| One draw per wave, at t = 0 | the start; **nothing in a steady flow** |

## What would kill it (as a closure)
It is already dead for long lossless times and for a ride, by the tests above. It would survive only as an exact-in-the-limit tool where loss outruns exchange; a fed, stirred net where it is no nearer than pairs would end that too.

## Not checked
Stirred steady state (draws become the stirring's white-noise history, kernels of three ages: written down, not computed); real corners; more than seven waves; turning; cost by timing; the papers. Pairs' step not halved to 2% (about .04 in one wave at t 3). Big waves answered in full: not taken up, the form doesn't last long enough. No helper (no Agent tool here), so the second check is my own.
