# One-line tests for a rule that gives the pressure's push (Tyra, second edition, 29 December 2026)
**Status.** The first edition was judged UNSOUND as a filter ([report](../../judge/v6_tests_derivation.md)): several rows would have thrown out sound forms. This edition uses the judge's wordings; the edition as a whole hasn't been judged again, so **the desk stays shut until it has.**
u' = velocity about the mean; places x, y; v = u'(x), w = u'(y); g = w - v; A = push per unit mass from pressure at x given what is followed; where "relative" is said, push at y less push at x.
**How a result reads.** *Fails:* the form as written breaks an identity on states it itself offers. *Can't be tried:* it doesn't give the object (pressure alone, push at x, joint chances of far places). *Passes:* worth little. No row speaks about the idea behind a form.

## A. Exact, for any form
| # | Test |
|---|---|
| 1 | **No work, one place.** Averages the same everywhere (mean gradient and rotation allowed): <v.A> = 0, summed over directions. Uneven: <v.A> = -div <p'v>, zero in total between impermeable or uniformly blown walls |
| 2 | **No work, pairs.** Homogeneous: sum over i of <A_i g_i> = 0 (relative push). Round as well: every <A_i g_j> = 0. Try it on lopsided chances the rule allows |
| 3 | **Who feeds v.** Fully developed channel, no rotation or curvature, no fluctuating body force: integrated across, -<v d_y p'> = nu <\|grad v\|²>, positive if there is wall-normal motion. A rule whose *average* d_y p given v doesn't depend on v gives 0 |
| 4 | **No stress from pressure.** Averaged over v at a place, the fluctuating part gives zero always; if averages don't vary along x, what is left is the imposed drive, the same at all y. Pressure makes no xy stress |
| 5 | **Uniform ride,** the same steady one in every realisation, walls and stirring riding too: nothing changes |
| 6 | **No divergence at the other place:** d/dy_j of <w_j A_i(x) \| v> = 0 for every v, with chances that already obey div_y <w\|v> = 0 (push at x, not relative) |
| 7 | **Containment.** Averaged over w with the rule's own chances, the push at x given (v,w) is the one-place push at x, whatever the second place |

## B. Exact under conditions
| # | Test | Conditions |
|---|---|---|
| 8 | **Weak swirls.** Scale all velocities by a small factor at fixed sizes and viscosity: push over speed goes to zero at least as fast as the factor | no mean gradient, rotation, stratification or stirring; wall pressure made by viscosity left out |
| 9 | **Far places:** the chances become a product and remain so. One random event shared by all places fails; a rate computed from averages doesn't | rule gives joint chances of far places; start and drive share nothing random |
| 10 | **A length.** Name where it comes from | rules whose only inputs are one-place velocity chances and viscosity, homogeneous, no walls |

## C. Only for a rule that claims to hold for *every* state or start. A form for settled flow isn't put out by these
| # | Test |
|---|---|
| 11 | **Mirror.** Turn the fluctuating velocity round in every realisation at one instant (and the mean velocity and the rotation, if used); places, viscosity and the order of time stay. The part of the push not made by viscosity at walls obeys A_turned(-v,-w) = A(v,w) |
| 12 | **Gaussian start,** pressure part, homogeneous, no mean gradient, no rotation. At t = 0: one place, 0 for every v if the chances are round or mirror-symmetric, *not in general*; two places, a quadratic in (v,w) less its mean, with a v-times-w part. At first order in t: cubic and linear parts, at one place and at two. Mean gradient, rotation and viscosity add linear terms |

## D. Warnings, no tests
Resetting the rest to greatest disorder at each instant (`judge/v6_step1b_derivation.md`). A partner's clock: look at its slowest cases under shear. A rate g/r is a crossing time. A bound along paths isn't one on averages.
**Named by the judge as missing, not worked in yet:** sudden mean gradient on round chances (A as (3/5) S v + W v in <A_i v_j>; d<uv>/dt = -(4/15) k S); two places meeting; chances never negative; turning the axes; the mean pressure's own equation.
**No screen is offered.** `round_2/s1_t2.py.txt` computes one degree at one order; the form it was used on failed at another.
