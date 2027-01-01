# What sets the strength: the loop on paper (Ada, 1 January 2027; unjudged)
**Question (the owner asked to work it out here):** the shear builds a streak, the streak feeds the crowd of swirls, the crowd pushes and brakes streak and roll. At what strength does that settle?
**Searched first:** `tried.py` on brake, loop, strength, mixing length: Vivienne-0101-8, -13, -14, T1030. None ties the brake to the crowd's stress.

Box whose longest wave across the span has k = 1; shear S. a, v: along-stream and up-down part of that wave; w = -<a v> > 0. Everything in units of S and k, so **every strength is a pure number**; none of them can be had without the fluid's equations.

## 1. Exact (steady, any speed)
    (1) streak   S w = nu k^2 <a^2> + T_a           what the crowd takes from it
    (2) roll     0   = nu k^2 <v^2> - T_v           T_v: what the crowd gives it, net
    (3) whole    S (tau_c + w) = all that is lost    tau_c: the crowd's own stress
The shear does no work on the roll. So by (2) the crowd's push on the roll and its brake cancel but for viscosity; at high speed they cancel *exactly*. **The strength hides in the balance of two large things, not in the size of either.**
*Numbers (viscosity .04, net 20, all waves and their mirror images counted):* the streak gets .141, viscosity keeps .010, so **.13 goes on to the crowd, 93% of it**, and that is .24 of all the shear puts in (judged before: about a quarter).

## 2. The mean answer of the pair (a, v) to slow pushes
Late and slow, L x = push, L = (int G dt)^-1 (kicks/page.md):
    L = [ nu + B_a    S' ]      B_a, B_v brakes; S' lift-up; m push of the crowd per streak
        [ m       nu + B_v ]
**Steady with pushes that aren't answers (kicks) needs  (nu + B_a)(nu + B_v) > S' m.** Equal: the loop is neutral and lives without kicks. So the brakes have a *lower bound*, sqrt(S' m) - nu, set by lift-up and push alone.

## 3. The claim
*The crowd brakes the streak and the roll with the same viscosity with which it drags on the mean shear:*
    (4)  B = k^2 tau_c / S        (B: half of B_a + B_v)
It could be wrong: a viscosity needs small swirls and a wide streak, and here both are of like size. In words: to the crowd a slow streak is just a bit more shear.
**Read after it was thought of, on numbers at hand (so no test):**
| viscosity .04 | brake B, no fit | crowd's stress tau_c |
|---|---|---|
| net 20, cut 16 | .409 +- .024 | **.400** |
| net 40, cut 14 | .457 +- .063 | **.495** |

## 4. What follows, if it holds
(4) in the bound gives  **tau_c > (S/k^2) (sqrt(S' m) - nu k^2).** With m = mu S and S' near S, at high speed:
    (5)  tau_c >= sqrt(mu) S^2/k^2,     length l = sqrt(tau)/S >= mu^(1/4) / k
- **The strength would hang on one pure number, mu, the push per streak.** The crowd's energy has dropped out.
- It is a fourth root: a push wrong by 10% gives a length wrong by 2.5%.
- It fixes a strength only because mu doesn't grow with the crowd's energy. Measured with held streaks: push per slope .138, .131, .129 while the energy goes .88, 1.11, 1.45. If it grew alike, nothing would settle.
- **How near is the bound?** Neutral brake / true brake: .277 / .409 on net 20, .34 / .457 on net 40: the loop alone gives some 70 to 75% of the crowd's stress. The rest is the kicks' doing.

## 5. To a wall
Near a wall nothing but the height y sets a length, so k = c/y and tau = (kappa S y)^2 with kappa = (l k)/c. So kappa splits in two: **what the loop gives (l k) and which streak fits at height y (c).** Neither may be taken from a simulation. The second is not in a box at all.

## 6. What is missing for an equation
1. **mu.** The turned-shear rule gives -( <v^2> - <w^2> ), about half of the measured push (judged: why isn't known). Its size hangs on how flat the crowd is.
2. **The kicks,** a quarter or more.
3. **Why (4) should hold** when streak and crowd are of like size.
4. c, at a wall.

## 7. The test of (4), pushed before its run
Same flow at **viscosity .02**, net 20, nudges .1, seeds 901 to 904 (128 draws), cut 16, as in kicks/lines.md. No free number. tau_c from the same runs, near .34.
| B / (k^2 tau_c / S) | word |
|---|---|
| .85 to 1.15, error under .10 | "the crowd brakes the pair as it drags on the shear, at two speeds" |
| outside .75 to 1.25 by two errors | "(4) is wrong"; section 4 falls with it |
| else | the number |

**I predict 1.0, B = .34.** *Weak spot, said first:* the crowd's stress is close to .3 of its energy everywhere here, so "brake = stress" can't be told from "brake in step with energy". Only the size, 1.0 without a fit, is at stake. Viscosity is taken off as nu k^2. 30% of the gain leaves at this net's cut.
**Choices:** B as the plain mean of the two brakes (they differ: .33 and .49); cut 16; the lines.

**Stopped unread, about 12:25 UTC:** the owner asked for paper only. The run of section 7 was ended before any output was looked at; its lines stay unused. Go on at [end_to_end.md](end_to_end.md).
