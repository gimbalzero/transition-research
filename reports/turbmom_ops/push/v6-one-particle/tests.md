# One-line tests for a rule that gives the pressure's push (Tyra, third edition, 29 December 2026)
**The desk is Yrsa's since 30 December 2026** ([handover](desk/handover.md)).
**One desk, two sheets.** This one is on the pressure's push. The other, on memory, is Yrsa's: `push/v7-kept-and-dropped/tests_memory.md` on `claude/v7-kept-and-dropped` (at a judge on 29 December). Same words, same three kinds of form.
**Status.** Two editions were judged unsound ([first](../../judge/v6_tests_derivation.md), [second](../../judge/v6_tests_2_derivation.md)). The second judge listed nine changes, C1 to C9, after which the desk may open. They are put in here in the judge's words. *The text as it now reads hasn't been judged as a whole.* Anybody who thinks a row wrongs their form: say so, and the row is looked at before the form.
u' = velocity about the mean; places x, y; v = u'(x), w = u'(y); g = w - v; S and W the symmetric and antisymmetric parts of dU_i/dx_j. A is the whole pressure push per unit mass at x given what is followed; its fluctuating part is A less its average over what is followed. "Relative": push at y less push at x.
**Three kinds of form.** *Every state.* *Stated starts:* for flows grown from starts it names. *Settled* = statistically steady. A form says which it is before anything is run.
**How a result reads.** *Fails:* the form as written breaks an identity on states it itself offers. *Can't be tried:* it doesn't give the object (pressure alone, push at x, joint chances of far places). *Doesn't apply:* the row's conditions exclude every state the form offers. *Can't tell:* the lines could not be finished. *Passes, can't fail:* the form passes by how it is built, so the pass says nothing (word taken from Yrsa's sheet). *Passes:* worth little. No row speaks about the idea behind a form.

## A. For any form
| # | Test |
|---|---|
| 1 | **No work, one place.** Averages the same everywhere (mean gradient and rotation allowed): <v.A> = 0, summed over directions. Uneven: <v.A> = -div <p'v>, zero in total between impermeable or uniformly blown walls, averages the same along them (or a closed box) |
| 2 | **No work, pairs.** Homogeneous: sum over i of <A_i g_i> = 0 (relative push). Round as well: every <A_i g_j> = 0. Try it on lopsided chances the rule allows |
| 3 | **Who feeds the wall-normal motion.** Statistically steady, fully developed channel, no rotation or curvature, no fluctuating body force: integrated across, -<u_n d_n p'> = nu <\|grad u_n\|²> (u_n wall-normal velocity, n wall-normal direction), positive if there is wall-normal motion. A rule whose average d_n p' given u_n doesn't depend on u_n gives 0 |
| 4 | **The mean push.** Averaged over v at a place, the fluctuating part gives zero always. If averages don't vary along x (or z), what is left of that component is the imposed drive, the same at all y; across the flow it is what the mean normal momentum balance needs. So the mean pressure force adds no shear stress to the mean momentum balance. *This says nothing about pressure's action on <uv> itself* |
| 5 | **Uniform ride,** the same steady one, C, in every realisation, walls and stirring riding too, compared at places that ride along: the fluctuating part is unchanged. The whole push is unchanged without rotation; in a rotating frame its mean part gains +2 Omega x C |
| 6 | **No divergence at the other place:** d/dy_j of <w_j A_i(x) \| v> = 0 for every v, with chances that already obey div_y <w\|v> = 0 (push at x, not relative) |
| 7 | **Containment.** Averaged over w with the rule's own chances, the push at x given (v,w) is the one-place push at x, whatever the second place |

## B. Under conditions
| # | Test | Conditions | Binds |
|---|---|---|---|
| 8 | **Weak swirls.** Scale all velocities by a small factor at fixed sizes and viscosity: push over speed, fluctuating part, goes to zero at least as fast as the factor | no mean gradient, rotation, stratification, stirring or other imposed force or field; walls rigid and at rest, no free surface; wall pressure made by viscosity left out | every state; stated starts if such starts are among them; **not settled** |
| 9 | **Far places:** the chances become a product and remain so. One random event shared by all places fails; a rate computed from averages doesn't | rule gives joint chances of far places; start and drive share nothing random; flow unbounded along the separation; finite time from the start. For a settled state whose form claims order that the flow sets up itself: can't tell | all three |
| 10 | **Mirror.** Turn the fluctuating velocity round in every realisation at one instant (and the mean velocity and the rotation, if used); places, viscosity and the order of time stay. The part of the push not made by viscosity at walls obeys A_turned(-v,-w) = A(v,w) | | **every state only** |
| 11 | **Gaussian start,** pressure part. At t = 0: one place, 0 for every v if the chances of the whole field are round, or unchanged under inversion through a point (one mirror, or round one-place chances, is not enough); two places, a quadratic in (v,w) less its mean, in general with a v-times-w part. At first order in t: cubic and linear parts. Mean gradient or rotation add linear terms at t = 0, and constant and quadratic ones at first order. Viscosity adds nothing at t = 0, and even-degree terms at first order | homogeneous; no stirring, no stratification, no walls | every state; stated starts if such starts are among them; **not settled** |

## C. Warnings and questions, no tests
- **A length.** For rules whose only inputs are one-place velocity chances and viscosity, homogeneous, no walls: name where it comes from.
- Resetting the rest to greatest disorder at each instant (`judge/v6_step1b_derivation.md`). A partner's clock: look at its slowest cases under shear. A rate g/r is a crossing time. A bound along paths isn't one on averages.
- *Named by a judge as missing, not worked in:* sudden mean gradient on round chances (A as (3/5) S v + W v in <A_i v_j>); two places meeting; chances never negative; turning the axes; the mean pressure's own equation.
- A form for settled flow only doesn't meet the project's goal of one rule with no validity window, whatever this page says.
