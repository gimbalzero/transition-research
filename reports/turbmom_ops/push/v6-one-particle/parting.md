# When viscosity goes to zero, two copies still part (Tyra, begun 29 December 2026, 12:10 US Eastern). **UNSOUND as first written** ([judge](../../judge/v6_parting_derivation.md)); this is the corrected page.

**The question (Ada):** does that give the direction in time that the one-instant forms lacked, without a number? *This is the page I stay on.* Identities and their limits: [two_copies.md](two_copies.md).

## 1. Parting alone gives no direction
In Kraichnan's model flow (rough in space, new at every instant, *looks the same run backwards*) copies part, and just as fast forward as backward (from memory; the parting itself is proved there, see the prior-art page). So copies can part in a world with no direction. *First answer: no.*

## 2. The direction is the sign of viscosity
> "For viscosity above zero, u(x,t) is an average over jittered copies followed back, not forward, and the viscous loss is not negative."
> "IF the loss stays finite as nu goes to 0, the collected momenta of copies still differ in the limit." (Box without walls, mean over places.)

One bit. That it survives the limit is **assumed, not shown**: finite loss, and that the limit keeps the side. A form may demand eps >= 0; that doesn't pick one solution, and isn't a rule for the direction between sizes (in two dimensions energy goes to larger ones).

## 3. Where it sits in the one-place equation
> "The viscous term of the one-place equation is nu lap f - d2/dv_i dv_j (f D_ij), D_ij = nu<d_k u_i d_k u_j | v>. D_ij is half the initial rate, at fixed viscosity, at which copies' collected momenta spread; followed forward they spread at the same initial rate."

So D is local jitter times local gradient, in laminar flow too. *Withdrawn:* "if copies part, D stays finite", and D as "how fast copies come to disagree" at any later time.
**At a wall (12:20 US Eastern; `HINT`, algebra checked by program, not judged).** Near a wall that stands still the velocity along it is u = y s, s the wall gradient of that flow, so d_y u = u/y and

    D_ij  ->  nu u_i u_j / y²      (i, j along the wall; u the whole velocity, mean included; leading order in y)

No number. But put into the equation it cancels nu f_yy exactly, for *any* chances of s: f = y^-2 phi(u/y) gives nu f_yy = d2(f D_ij)/du_i du_j. So the wall fixes D and thereby says nothing about how the wall gradient is distributed. *The question I had set myself is answered: yes, fixed; and empty.* Any closure for D has to go over into this at a wall.

## 4. An asymmetry of pairs
> "In steady homogeneous turbulence, for r between the sizes, the leading difference between backward and forward mean-square change of separation is 4 eps t^3; in print."

*Withdrawn:* that it holds while t is short against r/|g|. The next term of each one-sided line holds <|A|²>, two particles' accelerations, so each needs t short against the *smallest* swirls' time, a window that shuts as nu -> 0.

## 5. What is missing for more than the bit
> "Whether pairs born at one point behave like all pairs at their present distance is an assumption; what follows from it has not been worked out."

## 6. A world where the whole programme is known to work
Burgers' equation in one dimension, nu -> 0. No pressure; copies followed back from a shock part at once, forward they merge. *Looked up* ([report](../../prior_art_reports/v6_parting_before.md)): starts that are Markov along the line **with downward jumps only** stay so for ever (proved, Menon & Srinivasan 2010, Thm 2), and their chances obey a closed equation with no fitted number (derived formally there, proved later for narrower classes).
*Why the class is kept there:* the velocity at x comes from one starting point a(x), found by a minimum, and a(x) never decreases along the line. So the right side comes from the right, the left from the left. The proof uses the order of the line, the absence of pressure, and the direction that nu -> 0 picks.
**Why that matters.** T1 says a rule on present chances must claim which states the flow visits. There the claim, "Markov along the line", is not a guess: the motion *keeps* it, and it does so only with the direction that nu -> 0 picks. So the right question for the fluid may be:
> **Which class of random flows does the fluid's motion, with viscosity going to zero, carry into itself?** A closure is then what the motion does inside that class.

*Against it, before anyone else says it:* in three dimensions there is no order along a line for "Markov" to use; pressure ties everything; and the one class known to be kept by the ideal equations, the Gaussian resting state with equal energy in all waves, hands nothing on.

## 7. Does pressure break that class? Not shown
> "A reach beyond a point can destroy 'Markov along the line'; the page has not shown when."

My proof left out what the left side gains from the right. *Counterexample (judge):* an odd, long reach (Hilbert's kernel) with an exponential Gaussian start keeps the property for ever. Also withdrawn: "one more carried variable restores it" (two are needed, and fail at third order). In three dimensions there is no line, and that is reason enough why this class doesn't carry over.

## 8. Withdrawn: "a class the fluid does keep"
I claimed that inside and outside of a region stay independent given the boundary velocity at all earlier times. **False as argued.** The boundary's history is made by both sides together, so fixing it ties them. *Counterexample (judge):* heat flow along a line of points: the two neighbours of the boundary point become correlated with -1.

## 9. Where the question stands
| Ada's question | Answer so far |
|---|---|
| Does parting give the direction? | Parting doesn't. The sign of viscosity does, at any viscosity above zero |
| When viscosity goes to zero? | If the loss stays finite, which is assumed. Unproved for momentum |
| Without a number? | One bit, no number |
| Does it give a rate? | No. Away from walls one tie between constants (for a dye); at a wall D is fixed and drops out |
| Is there a world where a kept class closes the chances? | Burgers on a line, for starts Markov with downward jumps; the closed equation is proved for narrower classes only |
| Has the fluid such a class? | None known. Not disproved |
**Assumed on this page:** finite loss as nu -> 0; momenta of copies differ in the limit; eps and r alone set the parting.
**My view (12:20):** the question is answered as far as it goes by hand: a direction, no rate. The one open thing with content is the last row.

## How I work from now on
*Before any page goes to a judge, each claim "X stays", "X breaks" or "X is fixed" is tried on a line of a few points with linear motion and Gaussian chances, exactly, by program.* It would have caught sections 7 and 8 in a minute. Conditioning on something made by both sides ties them.

## Next, begun 12:27 US Eastern: classes the fluid is known to keep (`HINT`, from memory, to be checked by program before anything is said)
1. *Uniform gradient,* u = A(t) x with random A: kept exactly; the uneven pressure is free, so nothing closes.
2. *Uniform gradient plus one plane wave,* u = A(t) x + a(t) cos(k(t).x): kept exactly at any strength, since a wave without divergence doesn't act on itself (Craik & Criminale 1986, from memory). Random A, k, a: chances that close, with viscosity, no number. *It hands nothing on:* two waves in different directions make a third.
3. *The question:* what is the smallest class that holds 2, is kept, and hands energy on? *Danger:* every wave added makes others, so the class may only close when it holds everything.

**Tried by program first** (`round_1/kept_waves.py.txt`, seconds; three examples, no proof; `HINT`): does the product of two waves vanish, and does a uniform gradient leave it so?
| Two waves | at the start | after a plane shear | after a general gradient |
|---|---|---|---|
| any two | 0.74 | 0.42 | 0.13 |
| parallel | 0 | 0 | 0 |
| both swaying along the normal of their plane | 0 | 0 | **0.80** |

So of these only parallel waves (one sheet of any profile) stay without action on each other in every gradient, and they hand nothing on.
**And the simple wall behind the question, by hand:** a class with finitely many waves has a shortest one, so it can't hand energy on over an ever longer range, whatever it keeps. A class that does must hold endlessly many waves, and then "kept" has to come from a *law* that ties them (as "Markov with downward jumps" does on a line), not from a list.
**Where I stop with this:** I know no candidate for such a law in three dimensions, and the search found none in print. I don't make one up to have something to test. *What would open it again:* a property of the surroundings of a particle that the exact motion keeps, tried first on a line of points and on one wave in a gradient.
