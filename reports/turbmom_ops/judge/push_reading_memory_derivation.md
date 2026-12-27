# JUDGE REPORT, mode DERIVATION: `push/reading-memory/page.md` at 1e3fa087 (Adelgund, 27 December 2026)

**VERDICT: SOUND WITH LIMITS as a hint; not ready to freeze or program.** The leftover, way 2's rate and the bound on M are right. Two statements the page lacks decide what may be built: **C = G R holds for the nudged answer only**, and **Kaneda's theory uses the nudged answer**. So way 2 can't simply take G's place. One formula hint (rates with Q) is incomplete.

## Rulings
**1. Section 1: SOUND; its use in (3) is INCOMPLETE [decides].**
- *Right by hand:* leftover P(eta'.grad)V; "exactly 0" (the fields f(y,z) e_x have no divergence and (a.grad)a = 0; all three waves need k_x = 0); V_y = half the growth of d<eta_y²>/dy; one shared volume-keeping shift leaves the trio's product unchanged, and only the un-nudged path is shared. The mean flow doesn't end the leftover, since the three phases cancel.
- *(3):* at its lowest order every leg is linear, so either answer is right and this order can't choose. At the next order the legs differ. By hand: the leg that was pushed is the change met on the shared path (un-nudged); the other two are two-time averages C.
- *C = G R:* for a Gaussian start at s, C(t,s) = <d u(X(t))/d u(s)> R exactly, and that derivative moves the path. So G is the **nudged** answer. On un-nudged paths C = G R + P Z R (second order). Test on a frozen Gaussian field (`toy.py`):

| Age | C/R | nudged | un-nudged |
|---|---|---|---|
| 1 | .401 ± .004 | .405 ± .002 | **.434** ± .001 |
| 1.5 | .131 ± .004 | .136 ± .003 | **.196** ± .001 |

- *Consequence:* un-nudged answers in all three legs and in C is wrong at the first order where it matters. Un-nudged for the pushed leg only is right at that order and still ends the time integral, but the three terms no longer share one T: energy per trio stays, equal sharing isn't guaranteed. Way 1 has the same duty: its G gives C with the new height's mean taken off, not the C that (4) needs.

**2. Way 2: rate RIGHT, two hands.** Derived myself; own program (`wall.py`, `t1.py`), real particles not nudged: miss 5e-7 to 5e-6 in four flows, k_x = 0 and no main flow included.
- *Carrying:* free as (q/k)², also at finite strength. Wander² = 3.7, q/k = .2 to .025: loss .037, .010, .0027, .0007; at fixed places .79. The same with shear 2 (`boxslow.py`).
- *Dying:* the paths keep volume, so the reading's energy is never above the mean energy of the change at places. It dies if the change dies **in every draw**. The mean over particles can keep what the *mean* at places has lost; that is why carrying is free. In a single draw the change needn't die: it grew to 4 times the linear one at eps .5. "Gone by construction" holds for the leftover only.

**3. Kaneda: the NUDGED answer. The judged ruling stands [decides].**
- *Definition:* our record has G = P<delta v(t|s)>, v = u(a(x,t|s),t) (`DERIV_LRA_T.md`, section 1). The 2003 paper (open copy read, its (9) and (10)) calls G the response of the particle velocity v(x,t';t): path shift included.
- *By hand,* round, no viscosity, curvature at birth, x = q/k: nudged int (1-m²)² x²/(1+x²+2xm) dm, exactly the kernel that gives 1.72. Un-nudged takes off int (1-m²)(x²+xm)xm/(1+x²+2xm) dm: 3/4 of it for slow partners, equal at x = 1, 5/4 for fast ones; 1.083 of it summed over a -5/3 range (`hand.py`; agrees with the page's `box.log`). It also needs v1's history, which Kaneda's has not.
- *So:* the box form is Kaneda's plus the viscous term, as ruled. **Way 1 keeps this; way 2 is not Kaneda's theory.** I didn't solve way 2's constant.

**4. Way 1: rate RIGHT, two hands** (7e-7 to 7e-6). F cancels as said. The weak point is real and fairly named: Z tends to (eta'.grad)V only once partners have forgotten; with full answers unlike in Z and N a leftover returns.

**5. Way 3: the bound is RIGHT for M, not for the reading [limits].** <(eta.grad)²> is minus a square, and c.grad only moves things about: div c = 0 follows for any C whose two sides are free of divergence, and c_y = 0. So M never enlarges energy, walls included, with full answers too.
- It acts on g + g2 + S, which has no bound.
- **With Q the bound is lost:** Q can enlarge energy, up to 1.8 times in my nets and slowly rising (`qnorm.py`); P can't. The page pairs way 3 with Q.
- *The miss at eps .5:* no verdict either way. The run keeps 5 waves and 10 modes, one partner of *fixed* strength. Replayed: 2.02 / 2.09; with 11 waves 1.96 / 2.10; at eps .2 .74 / .48 for .80 / .47. An answer of **zero** misses by only 1.79 there. My converged runs, own start, age 6 (`late_24_14.log`, `late_18_8.log`, agree within 2%):

| eps .5 | nothing | way 2 | way 3 | answer zero |
|---|---|---|---|---|
| fixed strength | 1.72 | 7.1 | 1.43 | 1.44 |
| Gaussian strength, as in an average | 1.18 | 6.9 | .84 | 1.04 |

So way 3 is bounded and somewhat better than nothing, not accurate.

**6. Late age: RIGHT, two troubles.** The leftover comes from eta', D from eta; way 1 or 2 cures the first only.
- *By hand:* along the stream <eta_x²> = U'²<vv>t⁴/4, or (2/3)U'²<vv>T t³ once partners forget (T their memory time). Second order ends at k_x²<eta_x²> about 1, so at age about (k_x²U'²<vv>T)^(-1/3).
- *Partners' fading* turns age⁴ into age³ and doesn't end it. *The cap* bounds the size, not the duration: an answer that stays constant is allowed. The swirl's own fading ends it only if it comes first; near a wall nothing small says so, and long streaks (small k_x) are the easy case.
- *Hopeless for any reading on paths?* Not shown. It holds for a cut series where wander passes 1 within the memory. The true average is bounded, and M is a bounded form equal at second order.
- With full answers in the **rate** form, "D: only as fast as age^3-4 times g" isn't shown.

**7. Q: claims HOLD, three losses missing.** Kept: linear motion, C (any fixed linear map does; nudged answer), energy per trio.
- *Rates incomplete [decides for Q]:* for the judged reading and way 1 a second term is needed, (Q-P)<(v1.grad)u>. Without it the rate misses by 2 to 7%, with it by 5e-7 to 7e-6. Way 2 is right as described, its v1 term keeping P.
- *Pressure:* P removes gradients, which do no work on fields that keep no slip. Q of a gradient isn't zero, so mean pressure enters the reading; these extra terms are that.
- *Energy:* Q can enlarge it (point 5), and the cap is measured in energy.

**Smaller.** `plateau.log`'s last line sums to .095 over three legs, not 1e-8; the page doesn't say so. "Both fade": at nu 1/40, k_x = 0, 63 is left at age 20 (linear .2).

## Corrections in exact words
- Section 1, add: "C = G R holds for the nudged answer only. On un-nudged paths C = G R + P Z R. In (3) only the pushed leg may be un-nudged; the other two are C."
- Way 2, first lines: "when v is gone in every draw, so is the reading".
- Way 2, (d): "Kaneda's answer is the nudged one, so way 2 isn't his theory. Losses at birth, round flow: 3/4 of his for slow partners, 5/4 for fast ones."
- Way 3: "M can't enlarge energy, at any age, with no number. The reading M[g + g2 + S] has no such bound, and with Q in place of P the bound is lost."
- Way 3's table: "At eps .5 the runs keep too few waves and one fixed strength; an answer of zero misses less (1.79)."
- Q: "a term (Q-P)<(u.grad)v1> stays, and for the judged reading and way 1 also (Q-P)<(v1.grad)u>."

## May be said (widest)
"Between walls the judged answer keeps a part that doesn't fade, because the nudge moves its path to another height. Taking off the mean of the new height, or reading the change on un-nudged paths, removes it at second order at no cost for slow carrying; both rates are exact at that order, two hands. The first keeps the box form, which is Kaneda's plus a viscous term. The second is another quantity: it fits the pushed leg of a trio, not the two-time average. Neither cures the growth of D."

## May not be said
That way 2 replaces G everywhere; that the constant changes to a stated value; that the memory ends, with full answers or the cap; that way 3 is accurate, failed, or bounded as a whole; that second order is hopeless on every path reading; anything about real walls.

## The one test that separates way 1 from way 2 (stated, not chosen)
Round box, no main flow, no walls, few waves, Gaussian start, partners far from the swirl's size (q/k about 1/4 and 4): the exact three-swirl average by many draws, at the first order where the answers differ, against (3) with the pushed leg nudged or un-nudged and C the same in both. The two losses differ by about a quarter there. Minutes, not timed.

## Not checked
Full answers or the cap inside any way; way 4, beyond "a uniform speed drops out" (right by hand); way 3 as a rate; costs; way 2's constant and S t³; `walls.py` and `slow.log` (read, not replayed); the 1981 paper itself; novelty. That the pushed leg is un-nudged is by hand only. I briefly ran four processes instead of three and stopped one. One public paper copy beside the 2003 one was fetched and deleted. No closed file opened, nothing refused, repository unchanged.

---
**Changed by a later ruling (Ermelind, `judge/push_pushed_leg_ruling.md`, 27 December 2026), entered by the coordinator; the report above stays as it was written:**
- In place of "In (3) only the pushed leg may be un-nudged; the other two are C": "In (3) the choice of legs is a convention at the order kept. C = G R with the nudged answer holds for two-time averages; it doesn't settle a trio's legs."
- In place of "un-nudged answers in all three legs and in C is wrong": "un-nudged answers in C are wrong; in the three legs they are another closure."
- "Un-nudged for the pushed leg only is allowed at that order; it loses equal sharing unless the three memories agree."
- "The one test that separates way 1 from way 2": withdrawn, that average can't name the leg.
- In place of "It fits the pushed leg of a trio, not the two-time average": "it isn't the two-time average; in a trio it is one allowed choice."
