# The form in an endless box: weak sudden shear on decaying round swirls (Ermengild, 29 December 2026)
**Status (29 December, 22:30 UTC).** *Derivation judged, sound with limits* (Wiltrud, `judge/push_kaneda_endless_box_derivation.md`; its wordings bind; later changes are marked *[after the judge]*). *Flow C run and scored (8c):* no miss seen in total sigma, for the form and for pairs alike; **nothing earned over pairs.** Beside it, without a verdict: without shear the form's energy left is up to 11% too low, pairs within .6%. *Audited:* upheld with limits (`judge/push_kaneda_r5_flow_c_audit.md`). 8d (why) isn't judged.
**Correction of a false statement.** This page said the form had not been run on version 10's flow. It had: my first test of the program (about 19:25 UTC, dk .7, step .1, to t = .4) was on that start, with one sign wrong in the last term of sigma, and its <u'^2> and sigma were on my screen; timing runs on it went unread. No value of the draws has been seen.

## 1. Why
Every net so far had an edge with 4 to 15% to say (page 3d). In an endless box all waves are there, k + q always exists, nothing leaves, and **the two readings A and B are one** (in the limit of the program's largest and smallest wave). What is left between the form and exact draws is the form's own miss: Kaneda's step together with the gaps listed on the page, 2.2. In weak shear it is also the case where the older versions gave too little momentum.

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

**Start, exact** (functions of a wave held fixed; for the moving label see below): a1' = -2U, a2' = k dU/dk, so sigma = (4/15 of int U d3k) t = **.4 S-free t <u'^2>**, as on version 10's page.

**Exchange.** One trio average for three legs, as on the page: T = int dr G x G x G sigma(R(r)). At first order each factor in turn takes its first-order part, and the waves their shift. Energy adds to zero trio by trio at both orders, before and after the angles are done.

**Which wave the functions belong to.** In the program each wave keeps its label k0 from t = 0 and moves, k(t) = k0 - t A^T k0. Trios stay trios (k0 = p0 + q0), so no derivative in k is needed. a1, a2, b1, b2, b3 are then functions of the label:

    R(t) = P(t)[ U + a1 e + a2 (k^0 e k^0) ]P(t),      G(t,s) = P(t)[ g + b1 e + b2 (k^0 e k^0) + b3 w ]P(s),       P(t) across k(t)
    a1' = -2 nu k² a1 - 2U + X1,       a2' = -2 nu k² a2 + 4 nu t k² U + X2                                          X from the exchange
    linear part of b1', b2', b3':  -g,  +2 nu t k² g,  -g                                                            and -nu k² b each
    sigma(t) = -int d3k0 [ (7/30) a1 - (1/15) a2 + (1/5) t U ]                                                       last term: P(t) turns with the wave

*Two functions called a2 [after the judge]:* a2 of a fixed wave = a2 of the label + t k dU/dk. At t = 0 the label's a2' is zero.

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
| 3. Exchange sum zero; without viscosity equal sharing stays | 6e-16 of what is turned over, or less (made-up start); to all digits | same |
| 4. Our own terms (scattered part, viscosity, waves moved by the shear): very weak start, one size of partner, against `cut.py`'s kernel with every wave kept, averaged over directions | miss 4e-5 of the size; without the scattered part .34 | `endless_second.log` (step in shear .02: 2 to 3e-4; .005: 4e-5) |
| 5. **From outside:** the published weak-shear equations of Yoshida, Ishihara & Kaneda (2003), Phys. Fluids 15, 2385, (14) to (24), typed from the page as full tensors with a random gradient and direction, at viscosity 0, against the program's rates with our extra terms off and the waves still. Compared: (14), (16), (18) to (20) without the k-derivative in (20), (23), (24); not typed: (15), (21), (22) | averages 2e-10, memory 1e-10; part outside the two and three functions 2e-11 | `endless_outside.log` |

| 6. *[after the judge]* **All terms on**, against the judge's own full tensors at finite shear (`programs/judge_endless/full_tensors.py`) | 4e-10. A program with the waves held still in the exchange only, which passes 1 to 5, fails here by .78 | `endless_known.log` |
| 7. *[after the judge]* sigma by size, linear motion, t = .8, against own full tensors cut at the wave of reading | up to K = 1.5, 2.5, 3.5, 5.5: .02291 .12412 .21239 .22037; program at dk .125: .02299 .12416 .21233 .22036, the miss falling fourfold a halving | same |

All but 1 are rebuilt and rerun by `programs/endless_known.sh`. **Blind spot the judge found:** 1 to 5 don't see the shear moving the waves, nor viscosity, *in the exchange*; on made-up data such a program is 12% off in sigma at t = .8. Hence 6.

*On 5.* Their (45), (46) have the same two and three functions, up to naming: my a1 = 2 a_1, b1 = b_1 + b_2, b3 = b_1 - b_2, b2 = b_3, a2 = a_2 of theirs. The memory equation (23) agrees **only with a factor 2 that isn't on the printed page** (as printed: off by one half). Our record had found the same (`first_principles/lineD_theory/Q2_factor_of_two.md`); why is open. Equations against equations; no measurement used.

**Where ours differs from theirs:** (i) the scattered part S, Z; (ii) viscosity on the bent piece; (iv) *[after the judge]* viscosity at the moving wave in the linear part, + 2 nu t k² g in b2: theirs has nu k² at the fixed wave; (iii) *the shear moves the waves inside the memory,* and with them the projectors P(t) against P(s). Theirs has the shear in the linear terms and through the functions, but the waves k, p, q inside the integrals stay put. (iii) is of the same order in S as b1 to b3. All of them follow from the page's (3) to (8), exact at second order in the partners.

**The pair closure for this box** *[after the judge, not judged]*: `programs/endless_pairs.cpp`, Kraichnan's direct interaction with its own two-time averages, same engine for tensors, same sizes and steps. Checks (`logs/endless_pairs.log`): fed with C = G R its exchange equals the form's to 4e-16, though the two are typed in different formulas; its memory kernel and source, turning part included, equal full tensors in the P_iab form at finite shear to 6e-10; linear motion; energy only moves. Limit to be said beside it: read at fixed places, it counts being carried as forgetting.

## 5. Averages to compare, for version 10
| | From the form | From the draws |
|---|---|---|
| sigma(t) at .4, .8, 1.2, 1.6 | formula above | [F(+S) - F(-S)]/2S |
| sigma by size | *[after the judge]* sigma up to size K = sum over labels to K of -4 pi k² [7 a1/30 - a2/15 + t U/5] **+ t K E(K)/15**, with label functions; a shell is the difference between its borders, which lie on the grid (dk = .5, .25, .125). K is **the wave at the time of reading** (moving wave, not its label at the start) | the same, summed over shells of width 1 |
| <u'^2>(t), E(k,t), no shear | U | as given |
| v now with v earlier, no shear | (2/3) int g(k;t,s) U(k,s) d3k, on bare fluid paths; C = G R is an assumption. *[after the judge]* now written for all s, every .1 | on bare fluid paths, now t = 1.6, ages .4, .8, 1.2, 1.6. Shells: n - .5 <= k < n + .5 |

*Box against endless:* the draws have only whole-number waves of a box of 2 pi. With the start's peak at k = 3 that matters for the largest swirls. The exact linear answer on both (item 2 and "without swirl on swirl" in the draws) gives its size, before any comparison.
**Two ways to run it:** (a) all by the form; (b) with the exact E(k,t) put in, so that only g and the first-order part are the form's own; **not in the program yet** *[after the judge]*.

**Agreed with Hallveig, 29 December (no value of the draws given or read):**
- All four averages. Shells go by the wave at the time of reading. The draws' shells went by the label at the start and are converted: what crosses a border is t k E(k)/15 for each unit of S. By hand here too: dk = -t S k k^x k^y, R_xy = -U k^x k^y, mean of (k^x k^y)^2 = 1/15, E = 4 pi k² U.
- Linear motion, two separate programs: .1314 .2180 .2744 .3100 (mine, endless), .1313 .2180 .2743 .3099 (version 10, box of 4 pi).
- Changed in the flow: box 4 pi, shear 1e-5, 12 large draws.
- **(a), all by the form, decides. (b), exact E(k,t) put in, is diagnosis only.**
- *Order:* version 10 sends the draws' errors without values; I write the lines for section 7 and push the form's answer; only then are the draws' values named.

## 6. Choices
The same gaps as on the page, 2.2: C = G R at the earlier time, full answers in S and Z, no loss in B, three memories multiplied, trios at the start (here truly zero). **Gone: the reading at the edge.** New *[after the judge]*: the largest label N dk and the smallest size dk. A trio counts only with all three labels inside, so the program's box is endless only in the limit; both are refined. The form of three functions needs a start without handedness, which this flow has. Shells, steps and the largest wave are numerical and are refined.

## 7. What each outcome would make us do (**not lines yet**: bands are missing; agreed with version 10: total sigma at t = .8 and 1.6 decides, sizes and memory beside it; to be made with version 10 before any run)
- Form off by more than draws' scatter, box's effect, numerical error and finite shear, each named apart: the miss is this closure's, Kaneda's step with its gaps, in weak shear, without an edge. (b) then says whether the memory or the energy does it.
- Form no better than pairs: shear gains nothing from reading on paths in this flow.
- Form right: weak shear without a wall is in order; next the strong shear of page 3, also without an edge.
**Not decided:** settled flow, strong shear, walls.

## 8. What weak shear can't show
- **How strong shear changes the memory itself.** At first order the partners forget as they do without shear; the shear enters once. In the settled runs the trouble sat where it enters many times: at shear 1 the longest streak's cross-shear motion was drained too slowly (page 3b), and the miss in stress changed sign between shear 1/3 and 1 (3d). Nothing here can see that.
- Streaks: waves with no variation along the flow grow with S² and S⁴, which first order leaves out.
- Below-zero averages in shear, which showed only at stronger shear and on the way.
- A settled balance of gain and loss.
- *[after the judge]* The gap "trios at the start dropped": here they are truly zero, so it isn't tried. High speed, or late ages: this is one decaying flow of moderate viscosity to t = 1.6.

So a pass here is necessary for the form in shear, and by far not enough.

## 8b. The answer for version 10's flow C (29 December, 22:20 UTC; pushed before any value of the draws was seen)
Lines: `lines.md`, C2, cleared at the second gate. Logs: `programs/logs/c2/`. Scored run dk .25, 84 sizes, step .025.
| | sigma(.4) | **sigma(.8)** | sigma(1.2) | **sigma(1.6)** | numerical error at .8, 1.6 |
|---|---|---|---|---|---|
| **form** | .1234 | **.17643** | .1816 | **.17104** | .02%, .05% |
| **pair closure** | .1230 | **.17516** | .1850 | **.17908** | .01%, .09% |
| linear motion | .1314 | .21804 | .2744 | .30998 | 0 |

| <u'^2>, no shear | .4 | .8 | 1.2 | 1.6 |
|---|---|---|---|---|
| form | .7375 | .4927 | .3290 | .2327 |
| pair closure | .7416 | .5163 | .3620 | .2634 |
| linear motion | .7738 | .6133 | .4958 | .4075 |

*To be said before the values are opened:* form and pairs differ by .7% at t = .8 and 4.5% at 1.6. The draws' error is 3.8 and 4.2%, so **this flow can hardly tell the two apart** in sigma. Lowest energy in any size: positive, all runs.

**Memory on the paths, no shear: <v(1.6) v(1.6 - age)>** (pairs: at fixed places)
| | age 0 | .4 | .8 | 1.2 | 1.6 |
|---|---|---|---|---|---|
| form | 0.2327 | 0.2547 | 0.2299 | 0.1669 | 0.0888 |
| pairs | 0.2633 | 0.2759 | 0.2326 | 0.1659 | 0.1038 |

**sigma by size at t = 0.8** (shell n: n - .5 to n + .5; first column below .5)
| | <.5 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | rest |
|---|---|---|---|---|---|---|---|---|---|---|
| form | 0.0002 | 0.0223 | 0.0756 | 0.0531 | 0.0239 | 0.0075 | 0.0008 | -0.0011 | -0.0016 | -0.0043 |
| pairs | 0.0002 | 0.0221 | 0.0742 | 0.0533 | 0.0215 | 0.0066 | 0.0010 | -0.0007 | -0.0009 | -0.0021 |
| linear | 0.0002 | 0.0230 | 0.1010 | 0.0879 | 0.0141 | -0.0059 | -0.0020 | -0.0002 | -0.0000 | 0.0000 |

**sigma by size at t = 1.6** (shell n: n - .5 to n + .5; first column below .5)
| | <.5 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | rest |
|---|---|---|---|---|---|---|---|---|---|---|
| form | 0.0004 | 0.0369 | 0.0770 | 0.0369 | 0.0141 | 0.0052 | 0.0015 | 0.0002 | -0.0003 | -0.0009 |
| pairs | 0.0004 | 0.0361 | 0.0771 | 0.0425 | 0.0169 | 0.0055 | 0.0013 | 0.0000 | -0.0003 | -0.0006 |
| linear | 0.0003 | 0.0424 | 0.1596 | 0.1058 | 0.0080 | -0.0052 | -0.0010 | -0.0001 | -0.0000 | 0.0000 |

## 8c. Verdict on flow C (AUDITED: upheld with limits)
Values: version 10, commit 0b15be4e5, `total.json`, hash b1a01966...8b60 **as written in the lines**. Scored by `programs/score_c2.py`, committed before the runs. Logs: `programs/logs/c2/verdict.log`, `beside.log`.
| | sigma(.8), draws .18110 | sigma(1.6), draws .18153 | Limits | Verdict |
|---|---|---|---|---|
| **form** | -2.6% | -5.8% | 7.6, 8.5% | **NONE SEEN** at t = .8 and 1.6 |
| **pair closure** | -3.3% | -1.3% | 7.6, 8.5% | **NONE SEEN** at t = .8 and 1.6 |
| linear motion | +20% | +71% | 7.6, 8.4% | outside: the flow has teeth |

**First sentence by the lines: "No miss seen; nothing earned over pairs."** Nearer: can't be told, at both times. *In the words allowed:* the form as coded, in total sigma at t = .8 and 1.6, on this one decaying flow, at first order in the shear, is not outside 7.6% + n and 8.4% + n of the draws' value in their box. Nothing finer: the draws' own error is about 4%, and nobody outside version 10's desk has checked it.

**Beside it, without a verdict, as agreed. It explains nothing away, and one reading is bad for the form:**
| <u'^2> without shear, off the draws | t = .4 | .8 | 1.2 | 1.6 |
|---|---|---|---|---|
| twice the draws' error | .2% | .8% | 1.8% | 3.0% |
| **form** | -.3% | **-4.0%** | **-8.7%** | **-11.2%** |
| pair closure | +.2% | +.6% | +.5% | +.5% |

**Without any shear the energy left in the form is too low, by up to 11%; pairs are within .6%.** (The energy *lost* is .9, 4.2, 4.9 and 4.0% too large at the four times.) So this fault isn't the shear's. It is there in round decay, in Kaneda's reading with our terms added; which of the two makes it isn't known.
- *Memory on bare paths, t = 1.6:* over its value at age 0, form 1.09 .99 .72 .38 at ages .4, .8, 1.2, 1.6; draws 1.02 .81 .57 .38. At middle ages the form remembers too much (off by .018 where twice the error is .014).
- *sigma by size* (estimates; draws from version 10's `by_size.json`): form and pairs both within twice the error in shells 1 to 4 at both times; the form too large in shell 5 at t = .8 (.0075 against .0057 +- .0008) and slightly too negative beyond shell 7.

## 8d. Why the energy left is too low without shear: Kaneda's step: 16% low by two independent codes; against print, unexplained (diagnosis; not judged)
Lines D1 and D2 in `lines.md`, written before the runs. Without shear our added terms are only viscosity on the bent swirl and on the partner.
| <u'^2>, off exact | flow C, t = .4 | .8 | 1.2 | 1.6 | published bed, run A, t = .86 |
|---|---|---|---|---|---|
| **Kaneda's published step alone (LRA)** | -.3% | -4.8% | -10.8% | **-14.3%** | **-16.2%** |
| with our viscous terms (the form) | -.3% | -4.1% | -8.8% | **-11.3%** | **-13.9%** |
| plain pair closure | +.2% | +.6% | +.5% | +.5% | +.3% |

(Run A, refined: size and step taken to zero; coarser grids gave 15, 13 and .7%.)
*Published bed:* Gotoh, Rogallo & Herring (1992), RIMS Kokyuroku 800, 129-146, [open copy](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0800-14.pdf), table 1.

**Against print.** Gotoh, Kaneda & Bekki (1988), J. Phys. Soc. Jpn 57, 866, not read; its abstract (Ada) reports good agreement with Orszag and Patterson's simulations in 3-D decay for the original *and* the modified theory. My 16% on what looks like the same flow doesn't sit with "good agreement". I had written "confirmed"; that was too strong.

**What speaks for the number**
1. *Their modified theory comes out of my program.* The 1992 paper says the Markovianized version (MLRA) is the same as the original when the flow is steady. My reading of it: today's energy in place of the past one in both memories. That one change gives sum <u²> **1.194** and enstrophy **57.4** at t = .86; printed **1.19 and 57.1**. (Second run, AH: .874 and 36.1; printed .848 and 35.3, 3% off, not explained.) With factor 1 in the memory: 1.126. So start, spectrum, viscosity, trio sum and the factor 2 are those of the print. *Limit:* the modified equations are my guess, not read.
2. *The same paper* says in its discussion that "at moderate Reynolds number the MLRA is more accurate than LRA in predicting one-time quantities".
3. *Kernels:* my trio sum and memory loss are, number for number, those of our record's program that gives the published constant 1.72 (`first_principles/lineD_theory/fpD1_lra_factor.py`).
4. **A second coder** (Birger, `programs/second_coder/`), given only the published equations and the start, with another method (elements in size, time solved as a whole and not stepped): sum <u²> **1.03047** and <v(t) u(0)> **.43675** at t = .86 with factor 2. Mine, refined to zero size and step: **1.0305 and .4368**. With factor 1 theirs is .864.
5. *The factor 2* was derived there once more, on its own (large slow strain, swirls followed on paths): 2 and not the printed 1.
**What stays open:** the 1988 paper itself. Numbers of the original theory in print on this flow haven't been found; "good agreement" and 16% may both be meant honestly, on a logarithmic plot or for another quantity.

**What it means.** The two versions differ in one choice: in a decaying flow the original lets trios feed on the *larger past* energies (C = G R at the earlier time, a listed gap), so too much is handed down. In a settled flow the two are one. **So this fault can't be what is wrong on the stirred flow (page 3f).** There are at least two faults, not one.
- *Pairs at low speed,* asked by Ada: on these two decaying flows within 1% (run A: Taylor Reynolds number 35 falling to 17).

## 9. Our own work searched
Words: "weak shear", "first order in the shear", "two functions / three functions", "endless box, homogeneous shear with LRA"; in results, derivations, assumptions, theory book, push, judge, first_principles.
- `push/shear-exact/page.md` (judged with limits): the exact demand on a swirl's answer in weak shear at early age. (3) to (8) meet it (`push/next-form/page.md`, section 4), and this program is checked against the same kernel.
- `push/memory-derived/`, `push/memory-measured/`: weak shear in a stirred box, form 1c. Too little momentum there (theory book, blackboard); another form, with a cap, and partly measured. Not used here.
- `push/possible-averages/report.md`: weak shear "no decision", for a process without shear in the trio's memory.
- `first_principles/lineD_theory/`: the published equations read, and the factor 2.
- No earlier solve of (1) to (8) in weak shear without a net was found.
