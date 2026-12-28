# Average last: pairs inside each course of the larger motion (Theodrada, rival 3)
**JUDGED (Wiborgis, [report](../../judge/push_rivals_comparison.md), whose wordings bind): SOUND WITH LIMITS for one fixed set of courses; UNSOUND as "this route can't", which is a list of cases and not a proof. "At most a third" holds only at the first stirring.**
Status 28 Dec 16:58 UTC: handed in; nothing running; nothing closed or sealed opened. **HINT: one hand, screen-grade, unjudged.** Nothing fitted.

## Verdict
**This route can't give a final equation.** The course must be *given* while the smaller swirls are averaged, and the equations don't say
which member of a trio is the course, except when one is far larger. One level of courses (a chosen set) has some exact properties, but it
is quasilinear plus pairs for the rest, it can't push a course at random, and it is far too dear between walls. On the model flow with a
large wave it closes at most about a third of what pairs miss, and it starves an unstirred wave.

## 1. Equations
S: swirls taken as courses; P: passengers. V: one realisation of all of S. <.|V>: average over passengers given that course.

    du_k/dt = L_k u_k + A_k[V,V] + 2 A_k[V,u] - int_0^t eta_k(t,s) u_k(s) ds + f_k          (1) passengers
    eta_k = -4 sum A A G_p C_q ,    <f_k f_k^H> = 2 sum A A^* C_p C_q                       (2) trios with no course leg
    dV_d/dt = L_d V_d + A_d[V,V] + 2 A_d[V,<u|V>] + A_d[<u u|V>]                            (3) course
    exchange of trio t: its three legs inside one course, then averaged over courses.

L: exact linear motion with no slip. A: the true coupling. C, G: passengers' two-time averages and answers *inside course V*; C is a full
matrix in the waves, since a course that varies in space couples k to k - d. The course law is that of the solutions of (3), not assumed.
Each trio appears once: with a course leg exactly, in (1) and (3); without, in (2).

**No size-free version.** A ride of d links wave k to k - d: d must be held fixed and k, k - d averaged. So "everything outside the trio is
the course" fails, and each swirl is held for smaller ones and averaged for larger ones. Then:
- *All held:* nothing is averaged; the flow's own equation.
- *A set S held:* (1)-(3). S is a dividing size.
- *Nested, over a continuum of sizes:* each trio has one largest member, so is counted once, with no number. But "larger" is a ratio of 1
  (judged, `judge/splits_derivation.md`, statement 4). By argument: any choice of course agrees with pairs at second order, and they differ
  beyond it. Between walls "size" is a further choice. Each level needs its own inner average: a tree, as for form A of `followed-swirls`.
- *A smooth share s as course:* the other 1 - s is averaged and the ride's harm returns as (1-s)^2 k^2V^2. s is a free function.

## 2. Drain and energy
The judged clash needs one random factor on the whole coupling. Here the ride is the course itself, and the drain of d is the passengers'
*answer* to V in (3). No memory integral is shared: **the clash is escaped**, and course-passenger exchange keeps energy in every course,
trio by trio (identity). Passengers among themselves: pairs, which keep it too.
**Where it breaks:** pairs give each trio three groups of terms, one per swirl acted on. (1) and (3) hold the groups on the passengers and
d's drain. The group "p and q push d at random, and are drained through d's answer" is missing whole, because p and q were *given* V, so
they can't have made it. It closes in energy by itself, so energy still balances. But an unstirred course at rest is never fed, equal
energies aren't at rest, and the trio's first slope is short.
*Putting it back* as a pair term (noise 2 A A^* C_p C_q on d, drain G_d C_q on p, q) restores second order. Energy then closes on average if
the noise doesn't depend on the course; for a noise that does I have no proof. Not computed.

## 3. Demands

| Demand | (1)-(3) | with the third group |
|---|---|---|
| Uniform ride, any course | exact if the rider is in S (phases cancel in each product) | same |
| Slow finite ride, with strain | all orders in V | same |
| Like-sized trios | depends on the choice | same |
| First slope | d's drain exact; trio's exchange short | right |
| Weak exchange, foursomes' own losses | right for the course; elsewhere pairs, which don't meet it | same |
| Energy per trio | yes | on average; unproven as above |
| Unstirred or slaved course | **fails** | fed |
| Unstirred passengers | slaved to the course | same |
| Equal energies | **fails** | at weak exchange |
| Possible averages | **proof**, if a solution exists: u are real solutions of a linear equation with real noise, V a real course | likewise |
| Linear motion, no slip | exact | exact |
| Covariance | only for changes of basis that don't mix S and P | same |
| Swirls others can't change = mean flow (`between-nets`) | **by construction** | same |

## 4. Model flow (lines at the foot, written first)
S, U: size 4 of `many-waves`. d: the wave (0, 1/2), the longest wave in the net. Exact draws by my own program (U without
d: -0.700, on record -0.698). Pairs by Amalswind's program. The form is computed by copies: passengers M times with a random sign for every
wave-and-copy trio with no course leg, the true coupling with d. **A** keeps only same-wave pair averages; **B** also those between k and
k +- d, as (2) asks. Copies are biased by up to 3%, so compare with **pairs through the same copies**. Stress <uv> of the shell waves:

| | exact | pairs | pairs, copies | form A | form B |
|---|---|---|---|---|---|
| S, no d | -0.800 | -0.877 | -0.865 (M4) | = pairs | = pairs |
| S with d, M4, 5-6 sign draws | -1.43 | -1.577 | -1.587 ±.009 | -1.580 ±.013 | -1.573 ±.018 |
| S with d, M6, 2-6 draws | | | -1.600 ±.006 | -1.564 ±.010 | -1.545 ±.011 |
| U with d, M6, 1 draw | -1.391 | -1.543 | -1.549 | -1.531 | -1.494 |
| S, d stirred 4x, M4, 1 draw | -2.351 | -2.559 | -2.575 | -2.572 | -2.650 |
| same, M6 | | | -2.632 | -2.498 | -2.475 |

- With d the form is at best a third nearer than pairs (B, M6: 0.055 of 0.17), no clear gain at M4, nothing settled at the stronger
  stirring. Not converged in M. Its miss stays near +8%.
- Against my expectation, d didn't enlarge pairs' relative miss (10% with and without). The passengers damp d about as fast as they live
  (energy 2.1; unfed by them it would be 16), so this is not a test of a very slow ride.
- Wave energy: exact 2.07, pairs 2.36, A 1.58, B 1.42: underfed (section 2).
- **Unstirred d:** wave energy exact 0.217, pairs 0.239, form 0.121, 0.063, 0.040 at M = 2, 4, 6: it goes to nothing.
- d pushed by one copy instead of the mean (noise, no matching drain): stress -1.82, energy 52 against 38. Wrong.
- Half step: B, M4: -1.569 against -1.565. Exact: -1.449 ±.027 against -1.419 ±.013.

**Splits without d** (course = waves shorter than c; M4; all shown, none picked):

| c | 0 (pairs) | 1.05 | 1.3 | 1.45 | 1.7 | 1.9 | all (exact) |
|---|---|---|---|---|---|---|---|
| S | -0.865 | -0.843 | -0.791 | -0.878 | -0.649 | -0.858 | -0.800 |
| U | -0.781 | -0.727 | -0.651 | -0.693 | -0.372 | -0.695 | -0.700 |

At M = 8 (S) c = 1.3 gives -0.675 and c = 1.7 -0.482: still falling. **The split is a dial,** and the missing push starves the courses.

**Found on the way:** copies coupled by one random tensor shared by all waves sit at -0.95 to -1.02 (M up to 16) against pairs -0.877. With
separate signs they give pairs. Don't read shared-tensor copies at small M as pairs.

## 5. Cost at Re_tau 180 (counts; line 30 core hours; a full simulation 21, 1.3e6 waves per component, `few-and-rest`)
- Pairs inside one course: C between all waves the course couples, order 1e12 numbers per stored time. Out.
- Pairs sampled by copies: random couplings forbid fast transforms; a step costs as wave pairs, about 1e12 against 1e8. Out.
- Courses to average: in a steady flow one long course, as long as a simulation.
- Closed form of the average: only for a uniform course, or one white in time (Kraichnan); neither comes from the solution. A strained
  course with memory has none, as its matrices don't commute in time.

## 6. Against the record, and choices
`followed-swirls` A at many copies **is** one level of this form; its judged fault (push back on the large swirl 1/n) is the missing group.
B there drops the carrying by the largest; this keeps it and drops another group. `riding-pairs` W is second order in the disturbers; this is
all orders in the course. `few-and-rest` A is quasilinear; here passengers keep their exchange by pairs. `large-exact` form 1 (dead) added
slices in the other order. Theory book road (d) wants averages of a real process: this is one. The "can't" above binds courses held fixed,
not trio memories or marked fluid. In print, from memory, unchecked: generalised quasilinear models with a second-order closure. No novelty claimed.

| Choice | Forced by |
|---|---|
| which swirls are courses | nothing. **Gap**, bars the form |
| size between walls; ties | nothing. **Gap** |
| third group kept | equal energies |
| keep averages between k and k - d | (2) has no reason to drop them |
| start with passengers unrelated to the course | nothing. **Gap** |
| copies, step, run length | numerical |
| test wave, its stirring and loss | made up before the runs; the 4x case added after the first results |

**Not checked:** a second hand; walls; the form with the third group; a much slower wave; convergence in M; the work in print.

## Lines, written before any run
Model flow as above, plus d with loss .05 and stirring .8. Read stress and energy of the 20 shell waves. Expected: with d pairs miss more
than without; the form misses less than pairs; some miss stays. If the form is no nearer than pairs with d in, the route has nothing to show
even in its best case. Without d, run every split and pick none.

## Lab book entry
### Average last (Theodrada, 28 December 2026)
**Question.** Can the small swirls be solved by pairs inside each course of the larger motion, and averaged over courses afterwards?
**Reasoning.** Given a course V, passengers obey du = L u + A[V,V] + 2A[V,u] + pair terms; V obeys its equation with <uu|V>. The drain is
the passengers' answer to V, so it shares no memory integral with the ride. But "given" needs a rule for who is the course, and passengers
can't push at random a course they were given.
**Outcome.** No size-free form. One level: possible averages by proof, ride exact, unstirred course never fed, equal energies not at rest,
cost out of reach. Model flow: at most a third of pairs' 10% miss.
**Label.** HINT, one hand, screen-grade, unjudged.
**What broke.** "Averaging last needs no dividing size." "Booking the ride right removes most of the miss with a large wave in."
**What it taught.** (1) Following the large swirl escapes the ride-drain clash, but following is a role no equation hands out. (2) The
passengers' random push on what is given must stay a pair term. (3) Copies with one shared random tensor approach pairs very slowly.
