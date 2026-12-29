# The form in an endless box: weak sudden shear on decaying round swirls (Ermengild, 29 December 2026)
**Status (29 December, evening): paper and program (`programs/endless.cpp`), one hand, not judged. All known answers met (section 4). The form has not been run on version 10's flow, and won't be before a judge has seen this page and the lines are pushed.** Flow and averages: version 10's flow C (`push/v10-gas-of-swirls/yardstick/plan_C.md` on `claude/v10-gas-of-swirls`; I read only "Flow" and "What is read", and no pilot result but the scatter, 7 to 14% a draw).

## 1. Why
Every net so far had an edge with 4 to 15% to say (page 3d). In an endless box all waves are there, k + q always exists, nothing leaves, and **the two readings A and B are one.** What is left between the form and exact draws is the form's own miss: Kaneda's step together with the gaps listed on the page, 2.2. In weak shear it is also the case where the older versions gave too little momentum.

## 2. What is solved
The page's equations (1) to (8), nothing added, at zeroth and first order in the shear S. Start at t = 0 with independent swirls, so every trio starts at zero and all memories run from 0.

**Zeroth order, round.** R_k = U(k,t) P, G_k(t,s) = g(k;t,s) P. That is Kaneda's theory with the viscous term. The flow's energy in one direction is <u'^2> = (2/3) int U d3k.

**First order.** What a weak uniform gradient can do to a round average is fixed by symmetry. With e the straining and w the turning part of A/S, k^ the direction of k, P across k:

    R1_k      = S { a1(k,t) P e P + a2(k,t) (k^ e k^) P }                                  two functions
    G1_k(t,s) = S P_k(t) { b1 P e P + b2 (k^ e k^) P + b3 P w P } P_k(s),   b(k;t,s)       three functions

k is the wave at the time of measuring; it was k + (t - s) A^T k at s. That shift is explicit and is expanded with the rest. No turning part in R1, since R is symmetric.

**The answer read:**

    sigma(t) = -<uv>/S = -4 pi int k² dk [ (7/30) a1 - (1/15) a2 ]            the bracket per k: sigma by size

from the round averages <P e P> = 7/15 e and <(k^ e k^) P> = -2/15 e.

**Start, exact:** a1' = -2U, a2' = k dU/dk, so sigma = (4/15 of int U d3k) t = **.4 S-free t <u'^2>**, as on version 10's page.

**Exchange.** One trio average for three legs, as on the page: T = int dr G x G x G sigma(R(r)). At first order each factor in turn takes its first-order part, and the waves their shift. Energy adds to zero trio by trio at both orders, before and after the angles are done.

**Which wave the functions belong to.** In the program each wave keeps its label k0 from t = 0 and moves, k(t) = k0 - t A^T k0. Trios stay trios (k0 = p0 + q0), so no derivative in k is needed. a1, a2, b1, b2, b3 are then functions of the label:

    R(t) = P(t)[ U + a1 e + a2 (k^0 e k^0) ]P(t),      G(t,s) = P(t)[ g + b1 e + b2 (k^0 e k^0) + b3 w ]P(s),       P(t) across k(t)
    a1' = -2 nu k² a1 - 2U + X1,       a2' = -2 nu k² a2 + 4 nu t k² U + X2                                          X from the exchange
    linear part of b1', b2', b3':  -g,  +2 nu t k² g,  -g                                                            and -nu k² b each
    sigma(t) = -int d3k0 [ (7/30) a1 - (1/15) a2 + (1/5) t U ]                                                       last term: P(t) turns with the wave

In the start of the answer: 7/15 - 1/5 = 4/15 of int U, which is .4 again. For sigma by size the label is turned into the wave at the time of reading as agreed in section 5.

**Products.** To first order every operator across k is z0 P + (z1 PeP + z2 (k^ e k^)P + z3 PwP), and products keep that form: first-order parts add, each times the other's zeroth. The turning of P(t) has no part across k at first order; it matters only where a zeroth-order piece points along k in between, and is kept there.

## 3. How it is computed
Every tensor is carried as its value and its first-order part under four test gradients seen from k: two strains across k (their mean is the average over the turn about k), one strain along k, one turn about k. These four give a1, a2, b1, b2, b3 with no angular algebra by hand. Sizes on an even grid; a triangle (k,q,m) lies on the grid with all three sides, weight one half where it is flat. Time: exact viscous factor and a step of second order; memories from t = 0.

**Cost, timed** (core hours to t = 1.6): 47 sizes, step .05: .01; step .025: .035; step .0125: .17; 94 sizes, step .05: .08; 94 sizes at .025 about .3, at .0125 about 1.4. **A full set: about 2 core hours,** a third of what I had counted.

## 4. Known answers
| | Result | Log |
|---|---|---|
| 1. Start: sigma/(t <u'^2>) = .4 | .4000 (formulas) | `endless_start.log` |
| 2. No swirl on swirl: .1314 .2180 .2744 .3100 | .13136 .21804 .27437 .30998; version 10's own program .1313 .2180 .2743 .3099 | `endless_known.log` |
| 3. Exchange sum zero; without viscosity equal sharing stays | 1e-15; to all digits | same |
| 4. Our own terms (scattered part, viscosity, waves moved by the shear): very weak start, one size of partner, against `cut.py`'s kernel with every wave kept, averaged over directions | miss 4e-5 of the size; without the scattered part .34 | `endless_second.log` (step in shear .02: 2 to 3e-4; .005: 4e-5) |
| 5. **From outside:** the published weak-shear equations of Yoshida, Ishihara & Kaneda (2003), Phys. Fluids 15, 2385, (14) to (24), typed from the page as full tensors with a random gradient and direction, against the program's rates with our extra terms off | averages 2e-10, memory 1e-10; part outside the two and three functions 2e-11 | `endless_outside.log` |

*On 5.* Their (45), (46) have the same two and three functions, up to naming: my a1 = 2 a_1, b1 = b_1 + b_2, b3 = b_1 - b_2, b2 = b_3 of theirs. The memory equation (23) agrees **only with a factor 2 that isn't on the printed page** (as printed: off by one half). Our record had found the same (`first_principles/lineD_theory/Q2_factor_of_two.md`); why is open. Equations against equations; no measurement used.

**Where ours differs from theirs:** (i) the scattered part S, Z; (ii) viscosity on the bent piece; (iii) *the shear moves the waves inside the memory.* Theirs has the shear in the linear terms and through the functions, but the waves k, p, q inside the integrals stay put. (iii) is of the same order in S as b1 to b3. All three follow from the page's (3) to (8), exact at second order in the partners.

## 5. Averages to compare, for version 10
| | From the form | From the draws |
|---|---|---|
| sigma(t) at .4, .8, 1.2, 1.6 | formula above | [F(+S) - F(-S)]/2S |
| sigma by size | bracket of k, with k **the wave at the time of reading** (moving wave, not its label at the start) | the same, summed over shells of width 1 |
| <u'^2>(t), E(k,t), no shear | U | as given |
| v now with v earlier, no shear | (2/3) int g(k;t,s) U(k,s) d3k, on bare fluid paths; C = G R is an assumption | on bare fluid paths, t = 1.6 |

*Box against endless:* the draws have only whole-number waves of a box of 2 pi. With the start's peak at k = 3 that matters for the largest swirls. The exact linear answer on both (item 2 and "without swirl on swirl" in the draws) gives its size, before any comparison.
**Two ways to run it:** (a) all by the form; (b) with the exact E(k,t) put in, so that only g and the first-order part are the form's own.

**Agreed with Hallveig, 29 December (no value of the draws given or read):**
- All four averages. Shells go by the wave at the time of reading. The draws' shells went by the label at the start and are converted: what crosses a border is t k E(k)/15 for each unit of S. By hand here too: dk = -t S k k^x k^y, R_xy = -U k^x k^y, mean of (k^x k^y)^2 = 1/15, E = 4 pi k² U.
- Linear motion, two separate programs: .1314 .2180 .2744 .3100 (mine, endless), .1313 .2180 .2743 .3099 (version 10, box of 4 pi).
- Changed in the flow: box 4 pi, shear 1e-5, 12 large draws.
- **(a), all by the form, decides. (b), exact E(k,t) put in, is diagnosis only.**
- *Order:* version 10 sends the draws' errors without values; I write the lines for section 7 and push the form's answer; only then are the draws' values named.

## 6. Choices
The same gaps as on the page, 2.2: C = G R at the earlier time, full answers in S and Z, no loss in B, three memories multiplied, trios at the start (here truly zero). **Gone: the reading at the edge.** New: none I see. Shells, steps and the largest wave are numerical and are refined.

## 7. What each outcome would make us do (to be made into lines with version 10, before any run)
- Form off by more than the draws' scatter and the box's effect: the miss is Kaneda's step with its gaps, in weak shear, without an edge. (b) then says whether the memory or the energy does it.
- Form no better than pairs: shear gains nothing from reading on paths in this flow.
- Form right: weak shear without a wall is in order; next the strong shear of page 3, also without an edge.
**Not decided:** settled flow, strong shear, walls.

## 8. What weak shear can't show
- **How strong shear changes the memory itself.** At first order the partners forget as they do without shear; the shear enters once. In the settled runs the trouble sat where it enters many times: at shear 1 the longest streak's cross-shear motion was drained too slowly (page 3b), and the miss in stress changed sign between shear 1/3 and 1 (3d). Nothing here can see that.
- Streaks: waves with no variation along the flow grow with S² and S⁴, which first order leaves out.
- Below-zero averages in shear, which showed only at stronger shear and on the way.
- A settled balance of gain and loss.

So a pass here is necessary for the form in shear, and by far not enough.

## 9. Our own work searched
Words: "weak shear", "first order in the shear", "two functions / three functions", "endless box, homogeneous shear with LRA"; in results, derivations, assumptions, theory book, push, judge, first_principles.
- `push/shear-exact/page.md` (judged with limits): the exact demand on a swirl's answer in weak shear at early age. (3) to (8) meet it (`push/next-form/page.md`, section 4), and this program is checked against the same kernel.
- `push/memory-derived/`, `push/memory-measured/`: weak shear in a stirred box, form 1c. Too little momentum there (theory book, blackboard); another form, with a cap, and partly measured. Not used here.
- `push/possible-averages/report.md`: weak shear "no decision", for a process without shear in the trio's memory.
- `first_principles/lineD_theory/`: the published equations read, and the factor 2.
- No earlier solve of (1) to (8) in weak shear without a net was found.
