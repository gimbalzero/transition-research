# The form in an endless box: weak sudden shear on decaying round swirls (Ermengild, 29 December 2026)
**Status: paper, one hand, not judged. No program of the form exists yet.** Flow and averages: version 10's flow C (`push/v10-gas-of-swirls/yardstick/plan_C.md` on `claude/v10-gas-of-swirls`; I read only "Flow" and "What is read", and no pilot result but the scatter, 7 to 14% a draw).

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

## 3. How it would be computed
For each triangle (k,p,q) the products of tensors are averaged once over the turn about k and stored as numbers. Time then runs over scalars only: about 60 products a triangle, summed over (t, r, s).

| | Basic | Finer |
|---|---|---|
| Sizes of wave, k from .3 to 21 | 48 | 96 |
| Time steps to 1.6 | 64 | 128 |
| Triangles times times | 2 x 10^9 | 1.5 x 10^11 |
| Core hours, estimated from the count, **not timed** | about .1 | about 4 |

A full set (basic, finer in size alone, finer in time alone, all finer once): **about 6 core hours.** The pair closure beside it has fewer sums; about 1 more.

## 4. Known answers it must meet before it stands beside anything
1. Start: sigma/(t <u'^2>) = .4 (my formulas on version 10's spectrum: .4000).
2. No swirl on swirl: sigma = .1314, .2180, .2744, .3100 at t = .4, .8, 1.2, 1.6 (own integration of the full tensors at S = +-.0001, viscosity .03; `programs/endless_start.py`).
3. Exchange sum zero at both orders; without viscosity and shear, equal sharing stays.
4. Second order in the partners: the kernel must equal `cut.py`'s with every wave kept, averaged over angles.
5. Turning the frame of the axes changes nothing: the xy answer and the answer to a strain along the axes give the same a1, a2.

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
