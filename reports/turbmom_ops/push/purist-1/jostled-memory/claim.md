# Lopsided exchange: claim and prediction (Thorgunn, 31 December 2026)
**Written and pushed before anything was run at g^2 = 3e-5. Unjudged.** Follows [few parts a rung](../few-parts/claim.md) and its miss. Derivation, checks and choices: [page.md](page.md).

## The claim, in words
**The order-g miss is not a memory cut short by neighbours. It is that what a rung passes on comes lopsided: the time integral of its stress has a large negative third moment, and a law of drift and scatter alone leaves it out.** To first order in g the law of the energies and the mean flow is the old one plus one term fixed by the two third moments of the exchange, read on rungs on their own.
What could be wrong: an order-g part from a rung's neighbours that does not show in the two-rung test (three rungs at once: not tested).

## The numbers (f = 2, v1 = .05, long-time averages)
g -> 0 (second-order law, B = 3.93, own programs): `<m>` .762, `<E_0>` .3637, ratio .534, spread 1.352. Slopes in g from the added term, no number adjusted: **7.0 +- .3, 2.33 +- .1, .57 +- .05, -1.85 +- .2**.

| g^2 | 3e-3 | 1e-3 | 3e-4 | 1e-4 | **3e-5 (new)** |
|---|---|---|---|---|---|
| `<m>` | 1.145 | .983 | .883 | .832 | **.800 +- .016** |
| `<E_0>` | .491 | .437 | .404 | .387 | **.3765 +- .006** |
| `<E_1>/<E_0>` | .565 | .552 | .544 | .540 | **.537 +- .003** |
| `<E_0^2>/<E_0>^2` | 1.251 | 1.293 | 1.320 | 1.333 | **1.342 +- .012** |
| measured before (not blind) | 1.697, .629, .574, 1.402 | 1.269, .521, .561, 1.365 | 1.010, .446, .549, 1.347 | .884, .4076, .542, 1.333 | |

**The known rows are not met within 5%** (`<m>` -33, -23, -13, -6%). A first-order law has no claim at the larger g, but by the line on the few-parts page ("fails if the four known rows aren't met within 5%") the repair fails there already.

**Lines at g^2 = 3e-5**, on all four numbers: *agrees:* each within 5%. *Fails:* any off by more than 10% beyond its error. Between: undecided.
**What a plain straight line in g through the four known rows gives at 3e-5:** `<m>` .800 to .806, `<E_0>` .384 to .386, ratio .538 to .540, spread 1.325 to 1.327.
**So the run can barely tell this claim from the straight line**, nor from no correction at all for `<m>` (.762 is 5% under .800). Only `<E_0>` separates the two by more than the errors: .3765 against .385. A measured `<E_0>` of .383 or more means the straight line did better; say so.

The error bar: statistics of the slopes, and second order in g, which is not derived. Its size is judged from how far first order falls short of the known row at 1e-4, so **the error bar (not the value) leans on seen data**.

**Changed after a first push, before any run at 3e-5.** Commit ad224aa carried slopes 7.4, 2.42, .63, 0 from the solver as first written (`<m>` .802, `<E_0>` .377). Its halved-step check then failed (see page.md), and the numbers above come from the repaired solver. Both are within each other's errors at 3e-5.

**Order g^2 at 3e-5, added at Vivienne's asking, before any result there.** Not derived. First order is short of the known row at 1e-4 by .052 in `<m>` and .021 in `<E_0>`; if that is all order g^2 it is .016 (**2%**) and .006 (**1.6%**) at 3e-5, under 5%, so the lines stand. This uses seen rows. From the equations alone there is only the one-rung check, where no curvature shows up to g = .008 within 5 to 9%.
The slopes are the first-order shift of the g -> 0 averages, taken as the difference of runs at +g and -g with g -> 0; no finite-g value of the third-derivative law is quoted.

**Result** (added after the run, nothing above changed): [page.md](page.md), section "The blind run".
