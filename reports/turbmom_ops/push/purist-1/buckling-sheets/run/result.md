# Mean flow and small swirls together: growth of a ripple (blind solve)

Settled swirls (a = v = 0): energy **1.244694**, -<u'v'> **0.244694**.

| K | sigma | sigma/K | decaying partner |
|---|---|---|---|
| .05 | 0.0249163 | 0.498326 | -0.02664 |
| .1 | 0.0482226 | 0.482226 | -0.05515 |
| .2 | 0.0904205 | 0.452103 | -0.11830 |
| .4 | 0.159505 | 0.398764 | -0.27245 |

K -> 0: sigma/K = **0.515197** (= sqrt(0.265428)), slope **-0.34552**. All sigma real.

**Way 1** (`lin`): linearised swirl equations for exp(sigma t), one RK4 sweep in age, det of the 2x2 mean-flow system = 0.
For K -> 0: sigma/K = sqrt(-C21(0)), slope (C11 + C22 - C21'(0))/2, with delta<uw> = C11 a_z + C12 v_z, delta<vw> = C21 a_z + C22 v_z.
**Way 2** (`march`): nonlinear time march of a, v and swirl cohorts at 4 z points from settled swirls, a = eps cos Kz, v = 0;
two-exponential fit from t = 16 and t = 24 to 40 (both agree to 1e-7 or better for the growing rate: start has died away).
After step extrapolation it agrees with way 1 to 1e-7 or so. Own code, same equations and similar direction grid.

**Errors.** Way 1: age step .1 -> .05 moves values by under 1e-6 (the .05 values are better than that); ages 30 -> 40 and
directions 32 -> 48 move nothing at 1e-9. Way 2: dt .1 -> .05 moves sigma by up to 3.3e-6; directions 16 -> 24 by 8e-8;
z points 4 -> 6 by nothing; eps 1e-6 -> 1e-3 by -5e-8, 1e-2 by -5e-6. A cubic through the four way-2 values gives 0.515186 and slope -0.3451.

**Checks by hand.** At small age the stress response is -(4/15) x age (diagonal), cross terms vanish. C11(0) = <u'v'> settled,
as rotating the shear about x requires. Argument count: exactly two zeros with Re sigma > -0.3 for each K (the pair above; the root positions printed in `rootcount.txt` are crude, the count is what matters).

**Chosen:** u'u' isotropic in the plane normal to k; v(0) = 0. **Equations:** no disagreement found (pressure balances <w'w'> in z).
**Not checked:** zeros with Re sigma <= -0.3 or outside the box Re < 1.5, |Im| < 3; K above .4; whether scale separation holds.
