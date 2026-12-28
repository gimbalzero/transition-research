# The rungs for swirls that do exchange energy (Gerlind, 28 December 2026)
Read at 384e4adf, with the rulings on trio memory and disturbers. **HINT: one hand, screen-grade, made-up nets, unjudged.** No scored flow, no measured number, nothing fitted.

## In six lines
1. The exact ladder is written for any L, any R, changing R. Besides up one, down one and down three, **R's own balance ties each rung to the one two below.** Stirring drops out.
2. Dropping what lies above keeps energy, every other polynomial law up to degree M, and the uniform ride. Nothing keeps R possible.
3. About the flow's own R the answer settles only while no swirl has much less than half the energy of the strongest. Beyond that, more rungs make it worse. Walls are far beyond that.
4. About a Gaussian with **equal** energies there is no tie three down, and dropping rungs settled on every damped, stirred net tried. Price: many rungs.
5. Form B's guess, moved up, doesn't settle faster than dropping, and at strong exchange it often has no answer. **B's good numbers at rung three look like errors that cancel.**
6. Between walls rung 4 is out of reach. The ladder is a yardstick for small nets, not an equation for a channel.

## 1. The exact ladder
du/dt = L u + n(u) + stirring (white, strength 2Q), n_i = V_ijk u_j u_k, div n = 0, u.n = 0. H_m(u;R) is the Hermite product of m swirls about the Gaussian with the flow's own R, C_m = <H_m>. So C_0 = 1, C_1 = C_2 = 0, C_3 = the trios T.

    dC_m/dt = sum over legs i of  L C_m                                own rung: L, shear, viscosity
              + V C_{m+1}               leg i replaced by j,k           up one
              + 2 V R C_{m-1}           j,k in, one of them paired off  down one
              + V R R C_{m-3}           both paired off                 down three
              - sum over pairs of legs (W + W^H) C_{m-2}                down two, from R's own balance   (1)
    dR/dt = L R + R L^H + 2Q + W + W^H,     W = V C_3                                                    (2)

- Rung 2 of (1) gives 0 = 0: that *is* (2). Rung 3 is driven by V R R = R3 b, the usual gain less loss.
- *Check* (`tensor.py`): (1) holds as an identity to rounding for rungs 2 to 6, with random non-symmetric L, correlated R and changing R. In `march.log`, from strangers, with changing R, it agrees with a second frame to about 1e-5 at 14 rungs.
- *Numbering:* rung m holds unordered groups of m swirls, repeats allowed; along the wall only those whose waves sum to zero.

**Weights.** With exchange, swirl-on-swirl isn't a pure turning of the C's. What is left over is multiplication by beta = u.R^-1 n, a cubic without a sign. It grows as m^1.5, loss only as m.

**Equal energies as the reference.** Replace R by theta (one energy for all). Then u.n = 0 makes beta vanish:

    same as (1) with R -> theta, no down three, C_2 = R - theta followed, two down: (L + L^H) theta + 2Q   (3)

Swirl-on-swirl is now an exact turning at every cut.

**Kept at every cut M, by (1) or (3) with dropping**

| quantity | kept? |
|---|---|
| energy, trio by trio; other quadratic laws | yes, M >= 3 (one T serves all three legs) |
| polynomial laws up to degree M (energy squared, ...) | yes; 1e-14 at M = 4 |
| uniform ride | yes: each group's waves sum to zero |
| T's time derivatives from strangers | first wrong one: 3rd, 5th, 5th, 7th, 9th, 9th for M = 3 to 8, by hand |
| slaved swirl, pushers held | exact: (1) from M = 3, (3) from M = 4, by hand |
| large slow ride | only as far as neighbouring groups are kept together; not tested |

## 2. Three ways to close
**D, drop.** *What groups of more than M swirls share beyond chance is left out.* At M = 3 this is the old quasi-normal closure with outside losses only.

**B_M, the guess moved up.** *A disturbance lasts as long as the group that raised it.* Let X_ab be the coupling of rung a to rung b in (1), Theta_m rung m's response with lower rungs held:

    C_{M+1} = X_{M+1,M} Theta_M C_M + X_{M+1,M-1} Theta_{M-1} C_{M-1} + X_{M+1,M-2} Theta_{M-2} C_{M-2}    (4)

It needs no map between spaces of different size: X does that. With M = 3 it is form B. Its order is forced: with X on the left, laws of degree M survive (4e-15); with Theta on the left they break (8, same units). The ratio 1 is still a guess.

**E, drop about equal energies,** (3), the reference that swirl-on-swirl itself leaves alone.

| | D | B_M | E |
|---|---|---|---|
| chosen | M, own R as reference | M, ratio 1, three separate clocks | M, theta |
| forced? | reference: only habit | ratio, clocks: **gap** | both numerical limits, if it settles |
| equations for R | nonlinear | nonlinear, twice | **one linear system** |
| R possible | no guarantee | no guarantee | no guarantee |
| wrong without showing | **yes** | yes, or no answer | M and theta show it |

**Why E should settle (a sketch, not a proof).** For uncorrelated losses and stirring, let F_k be swirl k's energy when alone. Loss controls the C's if 0 < F_k < 2 theta. Then the cut solutions stay bounded and their limit solves the exact equation. *Gap:* I assumed that the exact equation has only one such solution. It doesn't cover unstirred swirls or feeding by U.

**Why D shouldn't.** An expansion about a Gaussian has finite weight only if the true density falls off faster than the square root of that Gaussian. Rare strong events share energy among swirls. So a weak swirl's tail is set by strong ones, and fails once its energy is below about half theirs. *This is an argument;* the runs below fit it.

**With feeding by U** at fixed U, rare events should fall off only like exp(-|u|), and then no Gaussian reference would do. Argued, not shown.

## 3. Demonstration (a hint, not the test)
Reference: E at 48, 18, 12 rungs for 3, 5, 6 swirls. Its R moves by under 4e-4 up to c = 1, and by up to 2% at c = 4 (six swirls, theta changed), so differences of 1 or 2% there mean nothing. Random draws agree within 1% in R and 4% in the larger T, about their own noise. R is solved for in each row. Miss of |T| in %, at exchange strength c = 1 / 2 / 4, losses about 1:

| net | way | M = 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|
| trio | D | +22/+41/+43 | -1/-9/-19 | +2/+7/+12 | -2/-7/-13 | 0/-2/-7 |
| | B_M | -1/+2/+9 | +3/+4/+4 | -3/-7/-7 | +1/+4/+7 | |
| | E | +40/+45/+42 | -17/-28/-37 | +8/+15/+18 | -4/-11/-18 | -1/-5/-10 |
| five swirls | D | +25/+36/+34 | -4/-16/-27 | +3/+8/+13 | -2/-6/-12 | 0/-2/-5 |
| | B_M | -4/-2/+3 | +2/+3/none | -2/-3/-2 | +1/+2/none | |
| | E | +34/+40/+35 | -14/-26/-36 | +6/+12/+16 | -3/-9/-16 | -1/-3/-7 |
| six swirls | D | +29/+39/+39 | -9/-21/-32 | +3/+10/+20 | -1/-6/-13 | 0/-1/-5 |
| | B_M | -4/-2/+3 | +1/+2/none | 0/0/+1 | not run | |
| | E | +22/+38/+39 | -3/-17/-29 | +1/+9/+20 | -1/-5/-12 | 0/-2/-5 |

- **Odd-even swing:** too much at odd M, too little at even M, in nearly all rows up to 6.
- Energies are nearer than T: worst swirl of the five 13% off at M = 3, 2% at M = 8 (D, c = 4).
- A second trio, with one weakly fed swirl, is in `d3.log`: D and E settle there too, B_M has no answer at M = 4 and 6 for c = 4.

**How many rungs?** E, first trio, to 1% in T: about 8, 12, 20, 28, 40 for c = 1, 2, 4, 8, 16. That is roughly c^0.6, for one trio.

**Where D stops.** Fed (1.5, F, F), true R given, solves refined (`wide2.log`):

| c, F | least over largest energy | miss of T at M = 8, 20, 36, 60 | size of the C's, M = 8 to 60 |
|---|---|---|---|
| 2, .5 | .50 | -1e-2, -3e-4, -2e-6, 3e-6 | .30 to .32 |
| 1, .5 | .40 | 7e-4, -7e-7, -4e-8, -3e-10 | .24 to 1.4 |
| 1, .3 | .25 | 3e-3, -3e-4, -2e-3, -8e-4 | .45 to 1e8 |
| 2, .15 | .20 | -3, -.2, -.4, +.4 | 9 to 2e7 |

In the second row T still settles while the C's begin to grow. With more unequal energies D closes in at first, then sticks or gets worse: a series with a best rung, not a numerical limit.
*Wrong without showing:* fed (1.5, .05, .05), c = 2, M = 8, D gives energies (1.53, .03, .04). The reference is (1.32, .16, .12), itself moving by 4% in T. All are positive and the total is right.
There E needs about 30 to 45 rungs for 1% already at c = 1.

## 4. Size
All groups: binomial(n+m-1, m). "Only sums to zero" divides by about the number of waves, whatever the rung.

| n | rung 3 | 4 | 6 | 8 |
|---|---|---|---|---|
| 28 | 1e2 | 1e3 | 4e4 | 8e5 |
| 276 | 1e4 | 9e5 | 2e9 | 3e12 |
| channel, Re_tau 180, 96 heights a leg | 3e10 | 3e14 | 2e22 | |
| same, 20 shapes a leg | 3e8 | 6e11 | 2e18 | |

**Plainly: no form with rung 4 is affordable between walls.**

*What the ladder is good for:* (a) exact answers with an error that can be seen, for nets up to about 28 swirls at weak exchange; (b) testing what rung 3 must be told: settled, C_4 = (joint response of rungs 4 and up) x (what C_3 drives in rungs 4, 5 and 6) is exact, so any proposed rule can be held against it, group by group. 

## 5. Cheapest decisive test
**E and D on 10 to 12 swirls with real waves, unequal stirring, for somebody else.**
*Fix first:* nets, losses, stirring; two feedings, one with least over largest energy above .6, one below .2; c as share of memory left; M = 3 to 8; two thetas, both above half the largest F; draws' error under .5%; quantities: each T and each energy, never one sum. "Settled" = two neighbouring rungs, one odd and one even, agree within a line set beforehand.
*Kills the idea of a numerical limit:* E doesn't settle, or settles off the draws. *Kills my account of D:* it settles at the second feeding, C's bounded. *Clears B:* B_M's misses shrink from M = 3 to 6. Unstirred feeding by U comes second and is likelier to fail.

## 6. Known failures, and whether they apply
- **Quasi-normal (cut after rung 3):** negative energies ([Ogura 1963](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/consequence-of-the-zerofourthcumulant-approximation-in-the-decay-of-isotropic-turbulence/6C57B58EEEA3420DDB9C1B056417255B), search summary). D at M = 3 is this.
- **Wiener-Hermite, 1960s and 70s.** They expand the *velocity* in a Gaussian field. [Orszag & Bissonnette 1967](https://scilit.com/publications/4109b827b6db594ed20de0837e405ef8) (search summary): cut closures lose equal sharing of energy and fail a three-mode model. [Crow & Canavan 1970](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/relationship-between-a-wienerhermite-expansion-and-an-energy-cascade/8295DCAF32F8F1C17A115B7BC310100D) (abstract, by a reading tool): the cascade is a climb through the terms, so few terms hand down too little. *First failure:* not here. We expand the *density*; equal sharing is an exact solution at every cut, by (1) and (3). *Second:* **likely the same.** The rungs needed grow with exchange over loss, and a cascade makes that ratio large.
- I found no theorem on convergence for flows with exchange. The square-root condition is from memory (Cramer).

## 7. Weakest points
(1) At most six swirls, and settled up to 48 rungs only for three. (2) No real waves, shear, walls or unstirred swirls in any solve. (3) "Half the energy" is an argument plus four rows. (4) B_M's three clocks are my choice above M = 3. (5) Nothing stops E from giving an impossible R at low M; none occurred.
**PARKED:** a reference between own and equal energies: no reason yet for any.
**Ours, searched** (*Hermite, Liouville, Fokker, equipartition, quasi-normal, Galerkin*): `rings/inventor/card.md` C1 is rungs 3 and 4 with the fifth order dropped, near D at M = 4. No reference with equal energies found.
**Not checked:** novelty; time cost; the count of rungs beyond one trio. Nothing refused, no closed file opened, repository untouched.
**Files:** `ladder.py` (all solvers), `tensor`, `demo` (`d3.log`, `d5.log`), `more` (`laws`, `march`, `wide`, `need`), `wide2`, `last`, `draws`, `check`, `size` (.py, .log).

---
## Lab book entry
### Rungs with energy exchange (Gerlind, 28 December 2026)
**Question.** If fours, fives and more are followed, does the closing guess stop mattering when energy is exchanged?
**Reasoning.** With C_m = <H_m(u;R)>: up one (V), down one (2VR), down two (-(W+W^H), from dR/dt), down three (VRR), L on each leg. The exchange leaves the factor beta = u.R^-1 n, without a sign, growing as m^1.5 against loss m. About equal energies beta = 0.
**Outcome.** Equations checked as identities. Dropping settles about equal energies on the damped, stirred nets tried, with an odd-even swing. About the flow's own R it settles only while energies differ by less than about two; beyond that it has a best rung and then gets worse. B's guess moved up doesn't improve on B at rung 3.
**Label.** HINT, one hand, unjudged.
**What broke.** "Close higher up about the flow's own R, and M is only a numerical limit." "Form B is good because its sentence is good": the same sentence one to three rungs higher is no better.
**What it taught.** (1) The reference Gaussian is a choice that decides whether there is a limit at all. (2) Exchange ties rungs two and three down. (3) No rung-4 form fits between walls; the ladder is a yardstick.
