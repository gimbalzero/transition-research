# Route 7: a trio's memory from <u xi> (Ludgard, 28 December 2026)
**JUDGED (Berthild, [report](../../judge/push_rival_displacement_derivation.md), whose wordings bind): SOUND WITH LIMITS. The form is out by the line fixed before, also with three readings of the printed rate. That the displacement itself is cleared, or at fault, isn't shown.**
**HINT, one hand, unjudged, PROVISIONAL.** Derivation and lines were pushed before any program ran (e363010); lines are quoted from there.

**In five lines**
1. The displacement can be carried through shear, viscosity and walls so that linear motion stays exact and shear isn't counted twice. Uniform ride costs nothing, exactly.
2. **By the brief's line this form is out:** stress 2.16, 2.35, 2.35 times the exact one in S, U, U unstirred (pairs 1.08, 1.12, 1.11).
3. **A number is left over.** "No adjustable constant" rests on a chosen age shape; another shape changes the memory by up to 1.7 and the stress by 1.6.
4. Swirls that are only fed by others get a false memory, however weak the exchange.
5. Even with the exact flow's own R, F and losses put in, the trios hand over only .58 to .60 of the exact exchange. So losses added leg by leg, at one rate for all ages, are the likeliest fault, not the displacement.

## 1. Exact
xi: time integral of the swirl velocity along the path arriving at x at t. D = d/dt + (U+u).grad:

    D xi = u,      F_k = <u_k xi_k^H> = int_0^t <u(x,t) v(x',t|s)> ds         v(x',t|s): velocity at s of what is at x' at t
    dR/dt = L R + R L^H + Q + W + W^H           W from X = <u u u>
    dF/dt = L F + F Lc^H + R J^H + N_F          N_F from Y = <u u xi>;  Lc: carrying by U;  J: u among all vector fields

**Shear twice?** Yes, if R/F is taken as the rate, as in print (Bos and Bertoglio, arXiv:1301.5519, (70)): F already holds viscosity, lift, pressure. So I take the exchange's part only:

    eta_k = -N_F J (F J)^-1                                                                        (1)

It vanishes where swirls don't act on swirls, for any U, wall and time course.

## 2. Closure
    dX/dt = sum over legs (L-eta) X + 2[A_1 R_2 R_3 + cyclic]                                         (2)
    dY/dt = (L-eta)_1 Y + (L-eta)_2 Y + Lc_3 Y + X J^T + 2[A_1 R_2 F_3 + A_2 R_1 F_3] + Z_3[R_1 F_2 + R_2 F_1]   (3)

A: coupling; Z: carrying of xi by u. X J^T is exact; the printed box form lacks it (its (37)).

| Choice | Forced by |
|---|---|
| a. Averages of four split into pairs | nothing |
| b. One loss rate at every age (print: exponential) | **nothing** |
| c. Legs lose independently, rates add (leg by leg) | **nothing** |
| d. Answer to a push fades like the average (print: fluctuation-dissipation) | **nothing; wrong for fed swirls** |
| e. Divergence-free part of xi in (1) | a square matrix is needed; not this one |
| f. Representative: label at arrival, fixed axes; any D c = u + Bc keeps linear motion | **nothing** |
| g. Displacement leg loses nothing | exact for ink alone on its path; in a trio nothing |
| h. All ages weigh alike in F | the word "displacement" |

**Left over.** With c(eta_1+eta_2+eta_3), energy, ride, linear motion and first slope hold for every c > 0. A bell-shaped memory with the same F gives three equal legs c = 1/sqrt3 instead of 1. I don't fill it in.

**Memory kept:** linear motion, present trios. **Given up:** shape over age, what legs share; nothing forces either.

## 3. Demands, on paper
| | |
|---|---|
| Energy per trio; linear motion; no slip | exact |
| Uniform ride, any time course | exact: pushes of a k = 0 wave are -i k.<VV>(R-R) = 0 |
| Slow ride of wave d | harm (d/k)², by counting, if loss and gain in N_F cancel; strain to second order; not run |
| First slope | exact from a Gaussian start |
| Possible averages | hope only; (1) can also divide by zero |
| Weak exchange | exact for stirred swirls, **fails for fed ones** |
| Slaved swirl | **fails without bound** |

**Fed swirls.** p, q with decays adding to mu feed k (decay l). Exactly F/R = 1/l + 1/mu: k remembers because its feeders do. Then eta = -l²/(l+mu), of order one at any strength.
**The repair breaks the ride.** Keep in (1) only what holds k's own F_k: fed swirls are right, but for a slow wave d the loss k²V² is no longer cancelled by the gain from k-d. At d = 0 it is, at d -> 0 not. *One F per wave either rides or knows feeding, not both.* An argument, not a theorem.

## 4. Kill test (size 4, c = 1, Gaussian start, t = 200)
| | S | U .00005 | U unstirred |
|---|---|---|---|
| Stress over exact, ride 0, 1, 4 | 2.156, same, same | 2.354, same, same | 2.346, same, same |
| Pairs without ride | 1.083 | 1.116 | 1.114 |
| Lowest energy over largest, any time | +.22 | +.21 | +.21 |
| *c = 1/sqrt3, for the size of the gap only* | 1.358 | – | 1.430 |

- **Out by one line of three:** stress. No energy goes negative; the ride moves nothing in the digits kept.
- Settled within .1%; half step the same in six digits. In S and U unstirred a start with ten times the energy ends within .1%.
- **Streak** (waves (4,16)), -<uv> at V² = 0, 16: exact .807 ± .005, 1.435 ± .007; this form 1.726, 2.443; pairs .884, 1.793. Worse than pairs in both.
- My guess was a miss of 5 to 20%: wrong by far.

**Controls**
- Exchange sums to zero (1e-16). Weak net, all stirred: X equals the linear solve in five digits.
- Pushes in (2), (3) against Gaussian draws: slope 1.001, 1.000, miss at the noise. N_F from a Gaussian start tends to the draws' as t -> 0 (.93 and 1.05 at t = .2 without and with loss).
- Fed wave, coupling 1e-3: the exact F asks for eta down to -.51 against an own loss of .33, and (1) to (3) **run away**. Slaved (own loss 5.3): energy 6.7 times the exact. Worse than my hand estimate.
- *Must fail:* the ride counted as forgetting. At V = 1 the step was too coarse and it blew up; at V = .25 it adds 39% (S), 36% (U unstirred). Changed after the failure.

**What broke (diagnosis only; simulation numbers enter no form).** Energy-weighted loss: exact flow 1.31 (S), 1.17 (U); this form 1.59, 1.50 at its own, higher energy. With exact R, F, eta held fixed, exchange is .58, .60 of the exact one and N_F .69, .71; with eta alone held, stress is still 1.77, 1.80 times too large. Pairs also use split (a) and miss by about 10%, so (a) is not the main fault; b, c and d are left, not separated. The exact flow on these waves was drawn anew with its displacement: stress .801, .704 (committed .810, .698).

## 5. Walls
Nothing changes in form; weak motions make F J nearly singular. Smallest swirls and wall layers are mostly fed: the failing kind. *Cost by counts, unrun:* additive rates turn trios into age integrals of single legs, about 20 pair sums a turn, x .12 to .61 h x 30 turns = **72 to 366 core hours at Re_tau 180; line 30.** With X, Y stored: 3.5e13 numbers.

## 6. Not checked
A second hand; the slow finite ride by a run; other waves or viscosities; turning axes; b against c against d; f by a run; other settled states beyond two starts.
**Files:** `rd.py` (closure), `run.py`, `jobs.txt`, `t1`, `t2`, `c1`, `c2`, `ex1` (exact with displacement), `diag`, `pr`, `last.sh`, all .txt, beside `many-waves`' `build`, `mw`, `pairs`, `exact`, `ex.c`, `pk.c`. Logs: `cells`, `controls`, `short_time`, `streak_ride_diagnosis`.

---
## Lab book entry
### A trio's memory from velocity with displacement (Ludgard, 28 December 2026)
**Question.** Can <u xi> give three swirls their memory, in shear, without a number?
**Reasoning.** F = <u xi> is the time integral of the average read on paths. Its own balance splits into linear motion and exchange; eta = -N_F F^-1 keeps linear motion exact and a uniform ride harmless. Rates of three legs add.
**Outcome.** HINT. Ride exact, energies positive, stress 2.2 to 2.4 times too large in a small model flow: out by the line fixed before.
**What broke.** "Three legs forget independently, at one rate for all ages, and the answer fades like the average." Which of the three is open.
**What it taught.** (1) No constant in print means a chosen age shape. (2) An average's memory isn't an answer's memory: fed swirls borrow their feeders'. (3) Riding rightly isn't enough: pairs, which don't ride, are far nearer without ride.
