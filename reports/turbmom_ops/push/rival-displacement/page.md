# Route 7: a trio's memory from <u xi> (Ludgard, 28 December 2026)
**HINT, one hand, unjudged. Sections 1 to 6 were pushed before any program ran (e363010). Runs under way: settled stress 2.2 to 2.35 times the exact one in S, U, U unstirred without ride, so out by line 4 unless a check finds a program error.**

## 1. The displacement, and what is exact
Marked fluid: xi(x,t) = time integral of the swirl velocity along the path that arrives at x at t. With D = d/dt + (U+u).grad:

    D xi = u,   xi = 0 at the start and at a no-slip wall
    F_k = <u_k xi_k^H> = int_0^t <u(x,t) v(x',t|s)> ds        v(x',t|s): velocity at s of what is at x' at t

So F is the time integral of the average read on paths. **Exact,** with shear, walls, viscosity. With Lc = carrying by U only and J = the inclusion of u among all three-component fields:

    dR/dt = L R + R L^H + Q + W + W^H                         W_k = f A_k X^*    (X = <u u u>)
    dF/dt = L F + F Lc^H + R J^H + N_F                        N_F from Y = <u u xi>

**Does the shear count twice?** It would if R F^-1 were the rate, as printed for the box (Bos and Bertoglio, arXiv:1301.5519, their (70)): L's viscosity, lift and pressure are already inside F. Take the loss from the *exchange's* part of F's own balance instead:

    eta_k = - N_F J (F J)^-1                                  (1)

Then eta = 0 wherever swirls don't act on swirls, for any U, viscosity, wall and any time course. Linear motion stays exact. The mean's own displacement of fluid (xi_y U') isn't in xi; carrying by U sits once, in L and Lc.

## 2. The closure
    dX/dt = sum over 3 legs (L - eta) X + 2 [A_1 R_2 R_3 + cyclic]                                   (2)
    dY/dt = (L-eta)_1 Y + (L-eta)_2 Y + Lc_3 Y + X J^T + 2 [A_1 R_2 F_3 + A_2 R_1 F_3] + Z_3 [R_1 F_2 + R_2 F_1]   (3)

Z: carrying of xi by u. (1) to (3) with the two exact lines are closed; no two-time average is kept, X and Y are carried. The last leg of (3) has no loss: ink keeps its value on a particle. The printed box form leaves out what a trio's push on u later does to xi (its (37)); here that is X J^T, exact.

| Assumed, in words that could be wrong | Forced by |
|---|---|
| a. Averages of four split into pairs | nothing (the start is Gaussian) |
| b. A swirl loses at one rate, whatever the age of what it remembers (age shape) | **nothing** |
| c. Three legs lose independently, so rates add (leg by leg) | **nothing** |
| d. The answer to a push fades like the average | **nothing; wrong for fed swirls, section 4** |
| e. Only the divergence-free part of xi measures memory (J in (1)) | needed for a square matrix; not forced |
| f. xi read in fixed axes; any D c = u + B c would also keep linear motion | **nothing** |
| g. All ages weigh alike in F | the word "displacement" only |

## 3. A number is left over
Put c(eta_1 + eta_2 + eta_3) in (2) and (3). Energy, uniform ride, linear motion, first slope, covariance hold **for every c > 0**. c = 1 is b and c together, not a consequence. Size of the gap: the same F with a bell-shaped memory exp(-pi eta² a²/4) gives three equal legs the time 1/(sqrt3 eta), not 1/(3 eta): **c = .58 instead of 1.** So "no adjustable constant" is true of the published form only because its age shape is chosen. By my brief I stop there: c is not filled in. The test below runs c = 1 as worded, and c = 1/sqrt3 only to show how much the choice weighs.

## 4. The demands, on paper
| Demand | |
|---|---|
| Energy trio by trio | exact: one X serves three legs |
| Uniform ride, any time course | exact. As a wave at k = 0 its pushes are -i k.<VV>(R - R) = 0 in X, the same in Y |
| Slow ride of finite size, wave d | its harm needs the difference between k and k-d, twice: (d/k)², by counting; N_F holds loss *and* gain, and the two must cancel. Strain enters as trios with that wave, second order only |
| First slope | exact from a Gaussian start: eta grows as t |
| Linear motion, no slip | exact; -<uv> falls as y³ because the motions do |
| Covariance | uniform motion yes; turning axes: f breaks nothing in 1-D, untested |
| Possible averages | **hope only.** (2) begins as the plain trio equation, which went negative before; nothing bounds X by R. (1) also divides by F: if det(F J) passes zero, eta is infinite |
| Weak exchange | exact for swirls that are stirred. **Fails for swirls that are only fed** |
| Slaved swirl | **fails without bound** |
| Full memory | kept: linear motion, present trios. Given up: the shape over age (b), what legs share (c). Nothing forces either |

**The failure, by hand.** p, q stirred with decays adding to mu; k unstirred, decay l, weak coupling. Filtered noise gives F_k/R_k = 1/l + 1/mu exactly: k remembers because its *feeders* do. So (1) returns eta_k = -l²/(l+mu), a negative loss of order one, however weak the exchange. The trio's rate should be l + mu; (2) uses mu + l mu/(l+mu). Equal decays: X 12.5% too large. Slaved, l >> mu: too large by l/(2 mu), without bound. The smallest swirls and the wall layer are of this kind.

**The obvious repair breaks the ride.** Take in (1) only the part of N_F that holds k's own F_k (loss without gain). Then fed swirls are right again. But for a slow wave d the loss k -> k-d alone is k²V², and what cancelled it was the gain from k-d. At d = 0 the two are the same wave and cancel; at d -> 0 they don't. So with one F per wave: **total balance rides but mistakes feeding for memory; own loss knows feeding but not slow rides.** An argument, not a theorem.

## 5. Between walls
Same equations; u in divergence-free no-slip motions, xi in three no-slip components. Weak motions make F J nearly singular, so (1) is ill-conditioned there. *Cost, by counts, steady state:* rates that add let every trio be an age integral of single legs, so X and Y needn't be stored. About 2 pair sums for R, 12 for F at 1.5 each (three-component ink): 20, against the 3 of `routes-left`. 20 x .12 to .61 h x 30 turns = **72 to 366 core hours at Re_tau 180; line 30.** Marched with X and Y stored: 3.5e13 numbers, out.

## 6. First kill test: my lines, before any program
Size 4, cells S, U (.00005), U unstirred, c = 1, marched from a Gaussian start to t = 200, step .02.
1. *Controls:* exchange sums to 0 within 1e-10; couplings x 1e-3 with all swirls stirred: X equals the linear trio solve within .1%; ride entered as real k = 0 waves, V = 0, 1, 4 times the rms.
2. *Hand result of section 4:* same weak net, one wave unstirred: X on its trios must miss the linear solve by more than 1%. If not, section 4 is wrong.
3. *Must fail:* the ride counted as forgetting (k²V²/|eta| added) must move the stress by over 10%.
4. **Out** (brief): an energy below -1e-6 of the largest, at any time; stress moves over 1% with the ride; stress miss above the pairs' (S .083, U .116, unstirred .114) in two of three cells.
5. *No settled state* (stress still changing by over 1% between t = 150 and 200), or eta infinite: "no answer", counted as a miss in that cell. Half step must agree within 1%.
6. *Streak* (cell R, waves (4,16), V² = 0 and 16): reported beside fresh draws; no line, as the brief sets none.
7. *My guess:* stress miss of either sign, 5 to 20%; two in three that it is out.
Exact stresses are known to me: S -.8104, U -.6977. Nothing is adjusted to them.
