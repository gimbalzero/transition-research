# The term pairs leave out, on the pair solution (Herrad, rival 2, 28 December 2026)
**JUDGED (Wiborgis, [report](../../judge/push_rivals_comparison.md), whose wordings bind): SOUND WITH LIMITS; complete and right, size 4 repeated by a second route; no candidate as it stands. That the flow has no answer at full weight isn't shown: followed to .92 its stress sits at the pairs' value.**

**Status:** finished, 28 December, 17:00 UTC. Size 10 dropped (Ada). Odd: the first correction has the wrong sign for the gap, and the self-consistent solve didn't finish on the flow.

## Answer
- Complete and counted. It is the known one-crossing ("vertex") correction; our record held it on small nets as "inner vertices bare" (`push/three-swirl-answer`).
- **It does not supply the gap.** At size 4 it moves the flow's stress away from exact, and the sign-scrambled twins' the other way.
- It does remove most of the harm of a uniform slow ride (order V² cancels).
- In my reading this route can't pass as a final equation; a judge decides. More below.

## 1. The set
Lines: C(a), the two-time average; G(a), the answer. Corners: the coupling, one answered leg each. The pair closure is the memory's loss S = M G C M and the feeding D = ½ M C C M.
The next order: **four corners x, y, z, w, every two joined by a line except x–y** (the outer legs). Each of y, z, w (for S), or z, w (for D, where x and y are both answered outside), has its answered leg on one of its lines: that line is G from it to the neighbour; every other line is C. No closed loop of answers.

| | answered leg of | weight |
|---|---|---|
| S | y→z, z→x, w→x / w→y / w→z; y→z, z→w, w→x | 1 each (4 placings) |
| D | z→x, w→x and z→y, w→y | ½ each |
| D | z→x, w→y; z→x, w→z; z→y, w→z | 1 each |

(z, w are unnamed; `diag.py.txt`.) Each corner carries M; times of z, w and y are integrated over.

**Why this is all.** With Gaussian feeding and start, the self-energies are all two-line-irreducible graphs in full lines. With three-leg corners there is one with two corners (pairs) and one with four (the four corners all joined, one line cut). The other four-corner graph has doubled lines: it is a line inside a pair term, already there.

**Energy, trio by trio (proof).** Feed the observed wave k with these: W = ∫(D G† + S C†). The graph is then: a corner x whose three lines are all unanswered toward it, and a triangle y, z, w. Every placing of answers in the triangle and on its three lines occurs exactly once, so what multiplies x's coupling is one number T for the trio, whichever of its three legs was "observed". The three couplings add to zero, so the exchange does.
- The placings fall into four shapes of the answer tree into x (1, 3, 6, 6 members). Each shape keeps energy by itself (the lone star: D with z→x, w→x). So **energy alone does not force every member; the counting does.** Leaving out any other one breaks energy (`drop.log.txt`).
- It holds only if every line, outer and inner, is the same function.

## 2. Counting
Made-up net of four swirls and four trios, unlike losses and feeding; exchange at fourth order in the coupling (`ex.py.txt`, `count.log.txt`).
1. **All Wick contractions against the exact moment equations:** agree to 2·10⁻¹⁶. Only two graph shapes occur: the four-joined one (768 contractions) and the doubled-line one (864).
2. **My placings against the four-joined part:** agree to 9·10⁻¹⁷, all four swirls. Leaving out any one placing shows at 10⁻².
3. **The grid program** (`kern.c.txt`) goes to the same numbers as step² (`t_g2.py.txt`).
4. **Real waves** (complex, three swirls) equal the same net in real swirls to 10⁻¹³ (`map.log.txt`).
5. **A second, older program** (`ring.py`, frequency grid, other author) gives the same S and D: 10⁻⁴ at the finest step (`x.log.txt`).

The doubled-line part equals the pair terms with a dressed line: standard, and checked to 10⁻⁶ by the judge of the three-swirl page.

## 3. Exact demands
(a) = evaluated on the solved pairs; (b) = in the equations, solved together.

| Demand | (a) frozen and put back | (a) first order (linear response) | (b) |
|---|---|---|---|
| Energy trio by trio | **no** (old inner lines, new outer: second-order leak) | yes | yes (proof above) |
| First slope; second derivative of G at 0 | kept: the term's S starts at 0 | same | same |
| Possible averages | no proof | no proof; a first-order change can't be vouched for | no proof: feeding is not a square; the S flow iteration ran into negative energies |
| Equal energies | not tested | not tested | yes (one-temperature argument; net of six: off by 5·10⁻⁴, grid) |
| Uniform ride | not tested | order V² cancels; V⁴ doesn't | same at weak ride |
| Slow large carrier with strain | exact at fourth order in all couplings, carrier's included; nothing beyond | same | same |

**Uniform ride, one trio, coupling 0.5** (`ride.log.txt`; exact exchange doesn't depend on V):

| rms V | 0.25 | 0.5 | 1 | 2 |
|---|---|---|---|---|
| pairs | 0.970 | 0.900 | 0.744 | 0.539 |
| with the term, first order | 0.998 | 0.986 | 0.924 | 0.772 |
| with the term, solved | 0.998 | 0.989 | no solution found | no solution found |

**Frozen-and-put-back is not one answer:** followed in small weight steps, S4 flow goes to stress −0.985; a coarse step jumps to another solution at −0.844 (`scan.py.txt`). Dropped.

## 4. Size 4 (first correction; grid 0.2 and 0.1 extrapolated; trio energy left over 0.1%)
Stress (`lin_S.log.txt`, `lin_U.log.txt`). Exact from the committed draws.

| | exact | pairs | pairs + first correction | change of its size |
|---|---|---|---|---|
| S flow | −0.810 | −0.877 | −0.888 | +0.010 (wrong way) |
| S twin 1 | −0.825 | −0.877 | −0.862 | −0.016 |
| S twin 2 | −0.832 | −0.877 | −0.875 | −0.003 |
| U flow | −0.698 | −0.779 | −0.786 | +0.007 (wrong way) |
| U twin 1 | −0.713 | −0.779 | −0.761 | −0.018 |
| U twin 2 | −0.724 | −0.779 | −0.776 | −0.003 |

- The draws want flow minus twin to be smaller in size by 0.015 to 0.03; the term makes it larger by 0.01 to 0.025.
- **It does not vanish for the twin by itself:** random signs cancel four-different-trio rings only on average.
- Size: 3 to 9% of the pairs' S, 8 to 16% of their exchange. Energy: flow 16.12 → 16.30 (exact 14.99).
- On the coarse grid alone the flow's change is +0.005, not +0.010 (`lin_raw.log.txt`): grid error matters at this level.

**(b), solved together** (`solved_*.log.txt`; grid 0.2 plus the fixed grid correction; term's weight raised in steps, each step stopped at a change of 5·10⁻³):

| | weight 0.65 | full weight | pairs |
|---|---|---|---|
| S flow | −0.879 | **not finished** | −0.877 |
| S twin 1 | −0.867 | −0.861 | −0.877 |
| U flow | −0.778 | **not finished** | −0.779 |

At weight 0.8 the flow iterations run away (S into negative energies): my iteration failing, not a proof of no solution. The twin finishes and moves towards its exact −0.825. The flow hardly moves up to 0.65.

**What a cheaper form would have to imitate** (`split.log.txt`). Members split by what random trio signs do to them. *Squared:* every trio an even number of times (1296 of 8208; the same in flow and twins). *Ring:* the rest. Change in the size of the stress:

| | whole | squared | ring |
|---|---|---|---|
| S flow | +0.0104 | −0.0013 | +0.0116 |
| S twin 1 | −0.0156 | −0.0013 | −0.0143 |
| S twin 2 | −0.0025 | −0.0013 | −0.0012 |
| U flow | +0.0072 | −0.0024 | +0.0096 |
| U twin 1 | −0.0182 | −0.0024 | −0.0157 |
| U twin 2 | −0.0032 | −0.0024 | −0.0008 |

Rings carry it. Over random signs they average to zero; the flow's own (+0.012 S, +0.010 U) is no larger than one twin draw's, with the unwanted sign.

## 5. Is the series settling?
Small nets with exact answers (six swirls, four trios; `small.log.txt`; the older program; error in ln of the hand-down, twin/twin):

| net, memory left | pairs | (a) frozen | (b) solved |
|---|---|---|---|
| 9001, ½ | +0.079 / +0.083 | −0.016 / −0.024 | −0.038 / −0.070 |
| 9001, ⅓ | +0.104 / +0.105 | −0.062 / −0.046 | −0.093 / −0.136 |
| 9002, ½ | +0.116 / +0.250 | none / −0.289 | none |
| 9002, ⅓ | +0.145 / +0.264 | none | none |
| 9003, ½ | +0.037 / +0.078 | −0.066 / −0.070 | −0.132 / −0.149 |
| 9003, ⅓ | +0.021 / +0.115 | −0.027 / −0.056 | none / −0.379 |

It overshoots: exact through fourth order when weak, but here the correction is 1 to 2 times the pair error, and the higher orders (the dressed corner, much nearer in the older page) have the opposite sign. **The series is not settling term by term.** Next order on the flow: not computed.

## 6. Cost between walls (Re_tau 180)
Measured in the box: 64 ms per wave assignment at step 0.1 (8208 assignments, 525 s, one core). Between walls (counts): about 224 waves × 2.4 × 150² partners = 1·10⁷ assignments, each dearer by (64 heights)⁴ = 2·10⁷: **about 4·10⁹ core hours per evaluation; line 30.**
No cheap exact route found: the graph is not a chain of products, so no fast wave sum. Exponentials in age, low rank in height and sampled wave sums are refinable limits, but together I see only a few powers (a judgement, not computed).

## 7. Choices
| Choice | What forces it |
|---|---|
| This set of placings | the counting (section 2) |
| Feeding and start Gaussian | **not forced** |
| Stop after this order | **not forced**; section 5 says it is a bad place to stop |
| (a) or (b) | **not forced**; (b) is the only one with both energy and a system of equations |
| Which solution (frozen variant) | nothing: variant dropped |
| First order as linear response, weight ±0.05 to 0.1 | definition of first order; weights checked for symmetry |
| Age grid 0.2/0.1, last age 8 | numerical limits |
| U's stirring 5·10⁻⁵ | taken over from the many-waves test |

## 8. Verdict on the route
**In my reading this route can't (a judge decides):** on this flow at size 4 the term has the wrong sign for the gap, doesn't vanish for the twin, overshoots where exact answers exist, and between walls is about eight powers of ten over the line. It does partly repair a slow ride's harm.

Not said: nothing about dressed corners (rival 1's matter or a joined one), other shears, walls, or sizes beyond those run.

## Lab book entry (for the coordinator)
**12-28, is the next order after pairs what the gap is made of? (Herrad, rival 2)**
*Question.* Does the complete next order of the skeleton expansion, with nothing chosen, give the flow's extra miss over its sign-scrambled twins?
*Reasoning.* With three-leg corners the only new two-line-irreducible graph has four corners, all joined: S gets 4 placings, D 5. Feeding an outer line back gives x times a triangle, one number T per trio, and the three couplings add to zero, so energy is kept trio by trio if all lines are the same function. Exact through fourth order (contractions, moment equations, two programs).
*Outcome.* `COMPUTED`, one hand, not judged, screen-grade grids. At size 4 the first-order correction raises the flow's stress by 0.010 (S), 0.007 (U) and lowers the twins' by 0.003 to 0.018; the draws want the opposite. The ring members carry it; squared-sign members give −0.001 to −0.002. The self-consistent flow solves stopped unfinished at weight 0.65. A uniform ride's harm at order V² is removed. Between walls about 4·10⁹ core hours per evaluation.
*What broke.* "The gap is the first dropped term." Also "the term goes away for the twin by itself": repeated-trio members stay, and one draw's rings don't average out at this size.
*Taught.* At these strengths the series overshoots: on six-swirl nets the term is 1 to 2 times the pair error. A term frozen on old lines and put back keeps no energy and has more than one answer; only the linear response or the full solve may be quoted. In my reading the gap needs the dressed corner or a resummation, not one more order; not tested.
