# Marks for Roswitha's card (addendum to `marks.md`, which stays unchanged)
EXAMINER REPORT  mode=LINE  commit=37688e8. Lothar, 2026-12-26. Written after reading the card and its thin_check (program and output), before the tester computes anything. No program run; arithmetic on known numbers only.

**Not blind.** Form 1c settled: 0.408/0.035, ratio 0.09. The lead's arithmetic from published endless-range values: Kaneda 0.711/-0.108, ratio -0.15; the 2002 simulation 0.60/0.20, ratio 0.33. Mine, from the archive's reading of Kaneda at full strength (A, B = -0.105, -0.066): 0.56/-0.03, ratio -0.06. Form 1c at S t = 2: ratio 0.54. **So I knew that the lines in (c) would be crossed if these numbers stand.** Not opened: Astrid's page (other branch); whose (5) to (7) are isn't tested here.
**Words.** *Thin*: one partner q much longer than k. *Thin ratio* rho(s) = (-1-s)/(7+s), s the local slope of R_k. *Own ratio*: C2/C1 of the closure's own answer to a uniform gradient. *I* = the bracket in (6). *Full answer* = every term that closure has for a main flow: neighbours' feeding, the shear's action on T, lopsided stirrers, change of memory.
## (a) One fault or two
| Claim | Line |
|---|---|
| a1. "A rate that is the same in all directions can't change at first order in S" | Paper. **Holds if** the state is round when the shear starts, the rate is one number per size, and it depends smoothly on the gradient. Then no first-order term exists, for straining or turning. Kill: a scalar linear in a traceless gradient, built from a round state |
| a2. Its use: "strength leaves C1 and C2 untouched" | Stands **in the limit S to 0**, also for a rate that goes as the size of S: that enters -uv as S times size of S. At S = 0.5 such a rate may still show (`marks.md`, section 2). So "exact" needs the words "in the limit". A rate that differs from trio to trio with the direction of k isn't covered |
| a3. "No common factor turns both" | May be said of form 1c with one factor on all its fading (archive, screen-grade). Not of other closures or of a memory of another shape in age |
| a4. "Energy part longer, return part shorter" | A hint, unmarked. Nobody has varied the two apart |
| a5. **"Can't be told"** | By `marks.md` section 6 it needs two worked examples that fit all allowed facts, and the measurement that would separate them. The card has neither. **The word doesn't count as an answer; question 1 is recorded as "open", not "can't be told".** This kills nothing. The author may bring both in the one reply |

May be said now: "No answer. In weak shear, strength alone is excluded in the limit; in form 1c one common factor is excluded too."
## (b) The thin-trio step, (3) to (5)
**Status to be used: a leading-order relation under conditions, not an exact one.** Only (3) is exact, and only as q/k goes to 0.

| Condition | Breaks when |
|---|---|
| b1. q far below k, pair centred (k + q/2, k - q/2) | error is of order q/k: 20% at 0.1 by the card's own check. Partners within a factor 10 aren't covered |
| b2. The gradient is weak on the small swirls' clock, or Gaussian | strong rare gradients: terms of order a² and beyond |
| b3. Small swirls *answer* to a; nothing else links them | a common parent makes both a and lopsided small swirls. The card's symmetry argument excludes only the link through a scalar (energy supply), at equal times |
| b4. The answer is local in size | sizes near q don't feel a uniform gradient. If chi at k depends on them, chi isn't the answer to a uniform gradient |
| b5. R_q far above R_k | largest sizes, flat or rising spectrum: the push back counts |
| b6. a's own history, followed along the flow, is known | "the memory *is* chi" is true only if a outlasts chi. In a k^(-5/3) range the ratio of times is (k/q)^(2/3): 4.6, 22, 100 at q/k = 0.1, 0.01, 0.001. At finite q/k it is chi weighted with a's history |

**Compute** (minutes, own program): (3) on random waves at q/k = 0.1, 0.03, 0.01, 0.003. Pass: error falls in proportion to q/k within 20% and is under 3% at 0.01. Then (5) where all is solvable: a given slow Gaussian long swirl, small waves moving linearly. Pass: exact average minus (5) falls with q/k at fixed a, and as a² at fixed q/k, to under 5%. Must fail: a times age = 1; must hold: a frozen, tiny.
A miss of (3) kills section 2. A miss of (5) kills the form of the step. **The claim** falls only in real turbulence, or if (5) fails in a solvable case with b1 to b6 all met. No test here shows b3 or b4 for real turbulence: the page must say "not shown". "Weak shear is the thin-trio corner" may be said only with "if b1 to b6 hold". Closures are bound by it as a demand (counting demand), not as a fact.
## (c) "Memories that multiply contradict themselves"
**c1. The thin ratio, from triad sums.** Program 1 builds T_kpq of a round state from the closure's own triad formula (all three source terms, coupling written with three waves), contracts the long leg to a gradient, sums k over a shell and over directions. No uniform-gradient formula may enter. q/k = 0.1, 0.03, 0.01, 0.003; slopes -11/3 and -3; Kaneda's round memory and two made-up curves.
- Pass: extrapolated to q/k = 0, within 1% of 4/5 and of 1/2, the same for all curves. Kill of (7): off by more than 5% with grids agreeing within 1%. Between: no decision.
- Must fail: two rates, 1 and 3, for the two shapes (the card has 0.174). Form 1c without cap and Kaneda share their round memory, so c1 is one test, not two.

**c2. The partner.** 4/5 against the *settled* ratio is right **only in the limit** q/k to 0, where the long swirl stands still for the small ones. At finite q/k the right partner is the closure's **full answer weighted with the long swirl's history**: the integral of chi(tau) G_q(tau) against (2/9, 8/45)-shape times the integral of G_k² G_q. So program 2 gives chi(tau), the full answer to a brief weak gradient, once, and from it (i) the settled value, G_q = 1; (ii) the weighted value at q/k = 0.1, 0.03, 0.01, 0.003. **(ii) decides, (i) is its limit.** They must approach each other as q/k falls; if not, chi doesn't settle or isn't local: no decision. Answers at S t = 2 may not be used: they aren't settled (0.54 there). Compared at the **same k, with rho at the local slope there**: a slope off by 0.1 moves rho by 0.05. Closures: form 1c without cap, and Kaneda with its memory changed by shear, at both strengths the archive found (as printed; with the factor 2).
**c3. Controls, first.** Exchange off: both routes give rho within 1%. Program 2 returns form 1c's settled 0.408/0.035 on the bench within 0.02 each, and Kaneda's endless A, B as printed (-0.120 ± 0.002, 0.009 ± 0.014). Program 2 shares no code with `eighth.py` or program 1. A miss: no decision.
**c4. What may move the own ratio.** Range twice as long at either end; stirring at 1.5 times the size and 1.5 times the width; viscosity halved; grid and time step halved; S halved. Each may move it by at most 0.10, all together by at most 0.20. Read where it changes by less than 0.10 over a factor 4 in k. No such window on the bench (the archive's values are means over k = 4 to 16): the bench has no say and the endless range decides alone. Endless means sizes over a factor of at least 100 000: with 1000 the archive found B 15% off, which is about 0.07 in C2.

| Gap, abs(own ratio - rho), extrapolated to q/k = 0 | Word |
|---|---|
| at least 0.40 (half of 4/5) **and** at least 3 times the spread of c4, in the window, at every q/k up to 0.03, for that closure | "contradicts itself in the thin limit" |
| 0.10 to 0.40, and at least 3 times the spread | "misses the counting demand in the thin limit, by ..." |
| under 0.10, spread under 0.05 | "agrees": the card's section 3 is dead for that closure; its (6) and (7) stay |
| all else | no decision |

**Said beside it, always:** the gap in work: thin C1 = (7+s)/15 times I, in the units of the own C1; own over thin inside 0.8 to 1.25 or not. A ratio can be large only because C1 is small, and equal ratios with unequal work are a miss of the demand too.
**May be said of "every closure whose memories multiply":** (7) yes, if c1 passes. The contradiction only for the closures computed. **May not be said:** that this explains weak shear or the box; that it matters at like sizes (thin trios may carry little: print the share of the hand-down from q/k under 0.1); that 0.33 in the simulation speaks for or against, since its setting isn't settled and (7) is about closures. **Would it kill what works?** Kaneda's theory gives a good round state and would very likely get the first word. That is no refutation of it as an approximation: the word names a broken demand and no more.
## (d) Form S
Its fading isn't changed by a weak shear (assumption 3). So D(C1) = 0, and section 4 of `marks.md` gives **"length only" by construction, without computing**. It can't go to the judge as an answer to question 2, whatever its numbers. Worth computing, in this order, stopping at the first kill:
1. **Root of (16):** r1, g1 and M in the endless range, by triad sums and by a second route (time stepping (10), (11) with a given lambda until settled). Two routes within 2%. No positive lambda, with (1/9 - g1)/r1 below zero by 5 times its error: **FORM DEAD**. Within 5 errors of zero, or M nearly singular (its answer moves by more than 10% when the grid is halved): no decision.
2. **Sign of m** in the round state at all ages: m below -1e-8 of its largest value kills, as the author says.
3. **Ko** from (15): marks 3.1. Outside 1.28 to 1.96 kills. Check: C1 Ko = kappa²/9 within 1%.
4. **C2 two ways,** (13) against (14): apart by more than 0.16 (the width of the pass band) kills, by the author's own line, which I give its number here. Under 0.03: agree. Between: "demand C unmet".
5. **Not worth computing:** skewness, bench A and B, box, unless 3 passes and 4 agrees. The settled C1, C2 get no mark (2.4). The archive's "0.20 to 0.80" isn't a kill unless lambda is first translated into that number. A death here hits assumption 1 together with choices 1 to 3, not the claim of section 2.
## (e) "It closes at the memory of four"
**Not a "no" that counts:** no two explicit laws or motions, and the author says it isn't proved. Not for the judge as proved. Tests, on paper: the identity under (17); K_kp for k + p to 0 rederived as minus dX/dR; and the control of `marks.md` section 6: in the random-coupling model the pair equations do close, so the tester must name the step of the argument that doesn't apply there. If none can be named, the argument is wrong.
- **May be said:** "Written as (17), the loss for partners of like size needs the four-swirl average. On this route no way round was found."
- **May not be said:** "the law can't be derived"; "it closes there" without "on this route"; "the thin corner is known without a cut" without b1 to b6; that the missing part is only the lack of a function between two ends.

**Order:** a1, b(3), c1, c3, c2 and c4, then d1. The card's result is (c); (d) comes last and may be dropped if time is short, marked "not run". **Record:** searches about nine, not "five or six"; the card's section 8 needs that correction and no verdict depends on it.
