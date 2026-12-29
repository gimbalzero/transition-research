# One-line tests for any rule that gives the pressure's push from chances or averages (Tyra, 29 December 2026)
**Status:** collected from version 6's first day; at a judge. For every version: a rule that follows one place, or two at distance r, can be tried on these before any program. Failing one that applies puts the *form* out, not the claim behind it.
u' = velocity about the mean; one place: v; two places: v, w, g = w - v, distance r; A = average push per unit mass from pressure (relative push for pairs).

| # | Test | Applies when |
|---|---|---|
| 1 | **No work, one place.** < v . A > = 0 | averages the same everywhere, no mean gradient (with one: sum over the three directions, transport apart) |
| 2 | **No work, pairs.** < A_i g_j > = 0 at every r, *with lopsided chances* | round turbulence |
| 3 | **Who feeds v.** Summed over the channel, - < v d_y p > = loss of < vv >, so > 0. A push that is the same for all fluid at a place gives 0 | steady plane flow, no rotation or curvature |
| 4 | **Mirror.** Turn all velocities round (all chances with them): the push stays the same. A law that acts on approach and not on parting fails | no mean flow in the rule's inputs, or the mean turned round too; pressure part only |
| 5 | **No pull along the stream.** < d_x p' > = 0: no mean x-momentum may cross y through the push. Forces between bits at a distance usually fail | averages the same along x |
| 6 | **Weak swirls.** Without mean gradient every rate that isn't viscous fades at least as fast as the strength | always |
| 7 | **Far places** are independent, and stay so. A single coin or clock for the whole flow fails | places far apart compared with the swirls |
| 8 | **Uniform ride** changes nothing | always |
| 9 | **Gaussian start.** Push at t = 0: for one place without mean gradient 0 for every v; for pairs a known quadratic form with a part in v times w. At first order in t the push on a pair has a *cubic* part. Compute every degree | rules meant to hold from any start |
| 10 | **No divergence at every followed place:** div_y < w a(x) \| v > = 0 for every v | two places |
| 11 | **Containment.** Averaged over w, the pair's push is the one-place push, the same for every r | two places |
| 12 | **Disorder.** If the rest is reset to greatest disorder at each instant: rate of disorder = - nu × sum of k² over the waves kept, whatever the state; no settled state of finite disorder under steady drive | finitely many waves; conditions in `judge/v6_step1b_derivation.md` |
| 13 | **Length.** In a box without mean flow the chances at one place hold no length. Name where yours comes from; a cell size isn't one | one-place rules |
| 14 | **Waiting times.** A clock that a partner stops itself: look at its slowest cases under shear | jump rules |

**Sources.** 3, 4, 5, 10, 14: by hand in version 6 (past.md, round_1 to round_3). 6, 7, 12: found or conditioned by judges. 9: judges' own computations (`judge/v6_least_push_audit.md`, `judge/v6_s1_screen_audit.md`). None is new physics; most are textbook. What may be of use is having them in one place and in this form.
**Not tests, though they look like it:** a rate g/r (a crossing time, no loss of memory); a bound along each path; "exact and without a number".
**A fast screen:** expand in time from Gaussian draws, step nothing (`round_2/s1_t2.py.txt`, checked by a judge): two minutes a form. Compute all degrees, and give a reason for the weight over distances.
