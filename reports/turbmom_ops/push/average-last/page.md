# Average last: pairs inside each course of the larger motion (Theodrada, rival 3)
Status 28 Dec 16:15 UTC: equations and paper checks written; model-flow runs going; expected end 18:00; nothing sealed or closed opened.
**HINT: one hand, screen-grade, unjudged.** Nothing fitted or measured. No scored flow.

## Verdict
**This route can't give a final equation as posed.** A course has to be *given* when the smaller swirls are averaged. A trio has three
members and the equations don't say which of them is the course, except when one is far larger. Any rule at finite size ratio is a choice.
One level of courses (a chosen set) is a sound object with some exact properties, but it is quasilinear plus pairs for the rest, its cost is
far over the line, and it gets the course swirl's own random push wrong.

## 1. The equations
u_m: swirl m. L: exact linear motion on the mean, no slip. A_{m,a,b}: the true coupling. S: the set of swirls taken as courses, P the rest.
V: the course, one realisation of all swirls in S. <.|V>: average over the passengers given that course.

    passengers   du_k/dt = L_k u_k + sum[ A_{k,S,S} V V + 2 A_{k,S,p} V u_p ]                      (1)  exact, linear in u
                           - int_0^t eta_k(t,s) u_k(s) ds + f_k                                     (2)  pairs, trios with no course leg
    pair terms   eta_k(t,s) = -4 sum A A G_p C_q ,   <f_k f_k^H> = 2 sum A A^* C_p C_q              C, G taken *inside the course* V
    course       dV_d/dt = L_d V_d + sum[ A_{d,S,S} V V + 2 A_{d,S,p} V <u_p|V> + A_{d,p,q} <u_p u_q|V> ]     (3)
    course law   the law of the solutions of (3). Not assumed.
    momentum     exchange of trio t = its average over courses: all three legs inside one course, then averaged.

Each trio appears once: with a course leg it is in (1) and (3), exactly; without, in (2). C is a full matrix in the waves, since a course
that varies in space couples wave k to k - d.

**No size-free version.** To ride on d, the swirl d must be held fixed while k and q = k - d are averaged. Every swirl is d to smaller ones,
so every swirl must be held fixed at some level. Three readings:
- *All held fixed:* nothing is averaged. That is the flow's own equation.
- *A set S held fixed:* (1)-(3). S is a dividing size.
- *Nested, each swirl given all larger ones,* over a continuum of sizes. Then each trio has one largest member almost surely and is
  counted once, with no number. But "larger" still is a ratio of 1 (judged, `splits_derivation.md` 4): at ratio near 1 nothing singles out
  the course, and the two readings of a like-sized trio differ beyond second order in the couplings (both agree with pairs at second order).
  Between walls "size" is also a choice (wave along the wall, or three-dimensional). And every level needs its own inner average over the
  levels below given those above: a tree, as judged for form A of `followed-swirls`.
- A smooth share s of the course, in place of 0 or 1: the rest of the coupling, 1 - s, is averaged and the ride's harm returns as (1-s)^2 k^2V^2.
  s must reach 1 as d/k -> 0 and nothing fixes it between: a free function.

**So the one choice that can't be removed is: who in a trio is the course.**

## 2. The drain, and energy
The judged clash (`push_riding_pairs_derivation.md`) needs one random factor on the whole coupling. Here there is none: the ride is the
course itself, followed; the drain of d is the passengers' *answer* to V inside (3). No memory integral is shared. **The clash is escaped.**
- *Course and passengers:* (1) and (3) exchange energy exactly, trio by trio, in every course (an identity: the coupling is the true one).
- *Passengers among themselves:* pairs, which keep energy trio by trio.
- **Where it breaks:** <u_p u_q|V> in (3) is the passengers' *mean* push. Their random push on d is gone: passengers were given V, so they
  can't have made it. In trio (d,p,q) pairs have three groups of terms, one for each swirl being acted on. (1) gives the two on p and q,
  (3) gives d's drain, and the group "p and q push d at random, and p, q are drained through d's answer" is missing whole. It closes
  in energy by itself, so energy still balances without it. But then:
  - a course swirl nobody stirs, at rest, stays at rest, although in the exact flow lasting pushers feed it (test in section 4);
  - equal energies are not a resting state: d is drained and not fed;
  - the trio's first slope is short by that group.
- Putting the group back as a pair term inside the course (noise F_d with <F F^H> = 2 A A^* C_p C_q, and a drain G_d C_q on p and q) restores
  second order and equal energies at weak exchange. Its energy closes on average only when the noise's size doesn't depend on the course;
  for a course-dependent noise I have no proof. I have not computed this form.

## 3. Demands

| Demand | One level (1)-(3) | With the third group put back |
|---|---|---|
| Uniform ride, any time course | exact, if the rider is in S; the passengers' C, G carry phases that cancel in each product | same, if its C, G are taken inside the course |
| Slow ride of finite size, with strain | exact to all orders in V, birth included | same |
| Trios of like size | treatment depends on the choice | same |
| First slope | d's drain exact; the trio's exchange short | right |
| Weak exchange, each foursome's own losses | right for what the course does; pairs' for the rest, which don't meet the judged demand | same |
| Energy per trio | yes | on average; unproven for course-dependent noise |
| Slaved course, unstirred course | **fails**: never fed from rest | fed |
| Unstirred passengers | slaved to the course, no spread from it | same |
| Equal energies | **fails** | holds at weak exchange; not shown beyond |
| Possible averages | **proof**: passengers are real solutions of a linear equation with memory, V a real course, so every average of products is one of a real process (given that a solution exists) | proof likewise: F's size is an average of outer products |
| Linear motion, no slip between walls | exact | exact |
| Covariance under a change of basis | only for changes that don't mix S and P | same |
| A swirl others can't change counted as mean flow (`between-nets`) | **met by construction**: that is (1) | same |

## 5. Cost between walls, Re_tau 180 (counts; line 30 core hours)
Waves per velocity component in a full simulation: 1.3e6 (`few-and-rest`, which puts that simulation at 21 core hours).
- *Pairs inside one course* need C between all pairs of waves the course couples: for a course varying along and across the stream,
  all of them: of order 1e12 complex numbers per stored time, times the memory. Out by many powers of ten.
- *Pairs sampled instead* (copies with random couplings, as in section 4): the couplings can't use fast transforms, so one step costs as
  wave pairs, about 1e12 against about 1e8 for the simulation. Out.
- *Courses to average:* in a steady flow one long course serves as the time average; no extra count, but it lasts as long as a simulation.
- *Closed form of the average over courses:* yes for a uniform course (the phases cancel) and for a course white in time (Kraichnan's
  case). Neither comes from the solution. For a strained course with memory there is none: the matrices at different times don't commute.

## 6. How it differs from what is on record
- `followed-swirls` form A: at one level this **is** form A at many copies ("pair equations given the path of V"), with its choices S and size
  step; its judged fault (the push back on the large swirl is 1/n) is the missing group of section 2.
- `followed-swirls` form B drops the carrying by the largest and keeps the rest; this keeps the carrying exactly and drops another group.
- `riding-pairs` W: second order in the course, averaged; here all orders, averaged last.
- `few-and-rest` A (rest linear about q): quasilinear; here the passengers keep their own exchange by pairs.
- `large-exact` form 1: slices added in order of size; dead. Nested reading of section 1 orders the other way round.
- In print, from memory and not checked: generalised quasilinear models with a second-order closure for the small scales. No novelty claimed.

## 7. Choices
| Choice | Forced by |
|---|---|
| which swirls are courses (S, or "the larger") | nothing. **Gap**: bars the form |
| how size is measured between walls; ties | nothing. **Gap** |
| third group kept or dropped | equal energies ask for it |
| pairs inside a course: keep averages between waves k and k - d | pairs keep all pair averages; so keep |
| course pushed by the passengers' mean | follows from "given the course" |
| start: passengers as strangers, independent of the course | nothing. **Gap** (shared with every closure here) |
| number of copies, step, run length | numerical |
