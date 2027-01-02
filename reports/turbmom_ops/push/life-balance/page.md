# Does a swirl's break-even over its life set the slope of the mean flow? (Ada, 2 January 2027; paper only)
**JUDGED (Ermintraud, 2 January 2027, [report](../../judge/push_life_balance_derivation.md)): SOUND WITH LIMITS, as a negative.** Stands: break-even alone fits every slope, so the claim is dropped on line (b). Withdrawn or narrowed:
- Section 1 "any way of doing so": energy is quadratic, cross terms stay. The sum over the whole crowd is right. "No information" means: not enough by itself; it ties the slope to the dissipation.
- Section 3, the reason: wrong. With a fixed viscous loss the strength drops out too, and a shear is fixed. What is missing is the crowd's **clock**, how fast a crowd of given energy brakes. That the gain is linear belongs to the model; a swirl strong enough to end its own gain by turning carries a clock of its own. This page overlooked it.
- Section 4: in the model only the combination c r^(3/2) m^(-1/2) is missing, in the fluid more than two numbers. That pairs or Kaneda's theory supply them in this layer is not shown. Not "only" by swirls acting on each other.
- The second line of "what would kill this page" would not: a gap in m removes no slope.
- Added by the judge: in the model -<uv> is at most .228 of the energy, at every slope. Cuthburg's page was ruled unsound as worded, its formulas holding.
**Claim put to the test (could be wrong).** In the layer where only height y and wall stress count (speed u_tau), a typical swirl gains from the shear over its life as much as it loses. This balance alone fixes the slope, so kappa in U' = u_tau/(kappa y).
**Stop lines, told to the owner on 2 January before this page:** the claim is dropped (a) if what a swirl passes on can only be had by guessing a number, or (b) if the balance fits any slope at all.
**Already known when this was written:** the one-brake model and its table r(m) ([Cuthburg](../five/cuthburg/page.md), section 2, judged with limits). So this page is an argument, not a blind forecast. Ledger lines found: T0432, T0429 (life put in by hand), T0362, T0320 (neutrality at an instant; slopes too high), T0820.

## 1. Exact: summed over all lives, break-even is the energy budget
Write the fluctuation as a sum of swirls born at different times (any way of doing so). For each, energy at birth + gain from the shear = lost to viscosity + handed to others, over its life. Add all swirls born per unit time in the layer. What one hands over another receives, since the
nonlinear term only moves energy about. Left over: production = dissipation + what is carried across heights. In this layer production is u_tau^2 U' = u_tau^3/(kappa y).
So the sum says: dissipation (with transport) = u_tau^3/(kappa y). It holds for **every** kappa; the dissipation simply follows. The exact statement carries no information on the slope.

## 2. In the smallest closed model it fits any slope
Assumptions of the model (none forced): even shear S; all energy braked at one rate beta = c sqrt(E)/y; births of one fixed shape; the share 1-m of what the brake takes is born again; stress -<uv> = u_tau^2. With e(x), g(x) = e'(x) the energy and stress of one birth after shear x, r = S/beta:
    break-even over the life:   1 + int_0^inf e^{-x/r} g(x) dx = 1/(1-m)          (1)
    energy and stress:          u_tau^2/E = m/r                                   (2)
    slope:                      1/kappa = S y/u_tau = c r sqrt(E)/u_tau = c r^{3/2} m^{-1/2}          (3)
(1) is the break-even. It knows only r, shear times life, never the life itself. Take **any** kappa > 0 and any m in (0,1): (1) gives r(m) > 0 (one root for round births), and c = m^{1/2} r^{-3/2}/kappa is positive and solves (3). So for every slope there is a whole curve of pairs (c, m).
**Line (b) is met for break-even alone: it fits any slope.**

## 3. Why, in one sentence
The gain is linear in the swirl, so its strength drops out of the balance, and with it the only speed that could turn "shear times life" into a slope in units of u_tau/y.
This is the same gap as in the judged page on the drag asked backwards (the logarithm of the size knows the shapes, not the strength).

## 4. What is missing, named
Two pure numbers, both properties of swirls acting on swirls:
- **c**: how fast a crowd of strength sqrt(E), of sizes tied to y, brakes one of its own;
- **m**: the share of what is braked that runs down to viscosity and is not born again. (Energy conservation ties m to the dissipation: m = dissipation / brake loss. That is (2) again, not a second condition.)
Putting in either is line (a). They can come from the equations only through a theory of the swirls' action on each other. The pair theory and Kaneda's supply both with no number. In the scale-free layer each then becomes a problem for one unknown, kappa: lambda(1/kappa) = 1 (Cuthburg, section 3). Existence and uniqueness of its answer are not shown.

## 5. What this does and doesn't say
- It drops "break-even alone sets the slope". It doesn't drop life-long balance as one of two equations.
- It doesn't say that c and m can't be had, or that kappa isn't fixed by the fluid's equations.
- Neutrality with a fixed loss by viscosity (Malkus) is a different statement: there the loss isn't tied to the crowd. Our ledger has its slopes as too high (T0362, T0320).
**Choices:** the model's, listed above. Section 1 needs none of them, only steady statistics and a layer with constant stress.
**What would kill this page:** a second exact relation between c, m and r that doesn't need the swirls' action on each other; a birth shape for which (1) has no root for a whole range of m, leaving only some slopes.
**Not checked:** published work (Townsend's equilibrium layer is near; from memory).
