# A test of second order between two walls (Kunhild, 27 December 2026)
**GATED (Hadwig, `judge/push_wall_averages_gate.md`): CLEARED WITH CONDITIONS W1 to W13.** Nothing past age .19 is drawn before they stand in a frozen page a judge has compared with the list.
**HINT: a design, one hand, unjudged.** No exact flow was run past age .19. Other numbers are closures against closures on tiny made-up nets.

**In five lines**
1. The full candidate is dear in a wall solve, *not on a small net* (101 s against 24 for linear + h). So all forms are solved and hashed before the first draw; linear + h is read first.
2. Averages alone are half blind again. **One reading sees memory (K):** restart the flow half way as strangers with the same averages, and see what is lost.
3. **New gap:** the judged kernel holds for the trios (k,q) and (k,-q) *together*, and a cut net often keeps only one. Sharing D and F half and half then misses by 38 to 78%; sharing in time order, by 1e-6.
4. The test can end second order at like strength, or clear a form for a judged plan. It can't tell the forms with memory apart.
5. About 25 to 50 core hours, two to three programming days.

## 1. Rivals: what each prints
Distance from the full form over its size, one lifetime, 4 waves, U0 2 and 6 (brackets: 12 waves, U0 6). Y, K, Uv: section 3.

| Form | Y | K | Uv |
|---|---|---|---|
| linear + h + cap | .05 to .09 (.07) | .27 to .50 (.39) | .12 to .33 (.15) |
| 1c | .08 to .10 | .48 to .64 | .21 to .22 |
| fixed places, no cap | .06 to .09 (.08) | .28 to .50 (.44) | .08 to .27 (.16) |
| **cap alone** (memory off) | .23 to .30 (.22) | **1.4 to 2.0 (1.2)** | .33 to .77 (.63) |
| memory off, no cap | .47 to .51 | negative averages: not read | .70 to .83 |
| without S and Z / without D and F | .03 to .05 / .02 to .03 | not solved | .09 to .15 / .06 to .12 |
| **the start does it all** (no memory) | - | **1 exactly** | - |

*Artefacts.* Slip of the reading shows beside the wall: there linear + h is .22 from the full form at U0 6, in the middle .07. Few waves: rings are large, so a miss may be the net's. Few heights: from 4 to 6 modes a kind Y and K move by up to .02 and .11, from 6 to 8 by under .01 (linear + h against memory off). A free mean flow can hide or feed a miss, so it is held.

## 2. The flow
Walls at y = -1, 1, no slip, nu .05. **Mean held:** U = U0 (1 - y²)(1 + .3 y²), U0 = 3 and 6; 0 as a control outside the count.
- **Waves** (.6 a, 1.0 b), a and b from -2 to 2, without (0,0): 12 independent waves, 26 trios. Control net: b to 3.
- **Modes** per wave: 6 with wall-normal motion, (1-y²)² times polynomials, 6 across, (1-y²) times polynomials, orthonormal. Check with 8 + 8.
- **Start,** Gaussian: R_k = c D exp(.2 nabla²) D k² exp(-k²/2) on these modes: no slip, possible, every motion filled; total energy 12. I: D = 1. II: wall-normal kind times .33. III: across kind times .33. Stored and hashed.
- **Age** T = 1.5. By then partners have cut the memory to .2 to .6 of linear motion's: about one lifetime. Age 3 is printed, never counted: K is then 5% of Y, mostly noise.

**The cut.** N_k(p,q) = <f_k, (f_p.grad)f_q + (f_q.grad)f_p>, integrated exactly; a trio counts only with all three waves inside; the plane average of the swirls is left out. Draws and closures use the *same* N, so partners make no energy, trio by trio (seen: 3e-15 or less). Cutting in *height* leaves the kernel exact (1.4e-6 with 4 + 4 modes), since bent swirls and paths come from the same cut motion. Cutting in *waves* doesn't, unless each trio m = k + q gets its own share (u = u_q, eta* the path shift by its conjugate u*, a and b carried by U):

    D:  T_ij = int <eta*_i u_j>  for (1/2)<eta_i eta_j>;     d = int { <(eta*.grad)u> + U'' T_yy e_x }
    F:  eta'_i < u*_j d_i d_j u + (d_i u_j) d_j u* >
    Z:  <(a.grad)u*> + <(b.grad)u> + <eta'_i eta*_j d_i d_j u>,   a from v1 + (eta'.grad)u,   b from (eta*.grad)g + eta'_y eta*_y U'' e_x

Summed over q and -q this is the judged (7): bookkeeping, no new form. In the box real averages should hide it (by hand). **A second hand must confirm it.**
**Row guard:** no benchmark flow, yet call `check("forced_channel", Re_tau=sqrt(2.6 U0/nu), stress=U'(y)/U'(wall))` before the first solve: 12.5 and 17.7; it refuses below 11. Not run by me.

## 3. Readings
M² = <X - E_a, X - E_b>/<E_a, E_b> as in reading A, a and b halves of the pairs, all waves and pairs of heights.
- **Y** = R(T) minus linear motion of the same draws.
- **K, memory.** At T/2 draw new Gaussian swirls with the R found there and go on to T. K = R(continued) - R(restarted): what trios born before T/2 still do. Each closure does the same with its own R. No path is followed, so no form is favoured. K is .13 to .18 of Y. *Doubt:* a form's error in R(T/2) enters both legs.
- **Uv, momentum:** the change of -<uv>(y) by partners, summed over waves *before* the distance is taken, so cancelling counts. Honest on momentum, **no memory test**: with 6 modes memory off lies .42 from the full form, linear + h .33.
- **Near wall:** Y at one point within .3 of a wall; a word outside the count.

**So that no number chooses a form:** each form gets a word against fixed lines, never against another form. No ranking, difference, sign, wave, height or profile is printed. Forms with the same word are "not told apart"; the choice is made on paper or by cost. Averages stay local, deleted after the audit.

## 4. Prediction against the exact flow
Section 1's distances plus the box's misses (.08 to .20); a guess.

| | Y | K | Uv | near wall |
|---|---|---|---|---|
| full form | .15 ± .07 | .4 ± .25 | .3 ± .2 | .2 ± .1 |
| linear + h + cap; fixed places | .16 ± .08 | .5 ± .3 | .35 ± .2 | .25 ± .1 |
| 1c | .17 ± .07 | .6 ± .3 | .4 ± .2 | .25 ± .1 |
| memory off + cap | .28 ± .08 | 1.5 ± .5 | .6 ± .3 | .35 ± .15 |

K separates memory from none by about twice the uncertainty. **Nothing here separates the first four forms.** Expected half widths at 16000 pairs (4 waves, as if Gaussian): .007 (Y), .05 (K), .03 to .05 (Uv).

## 5. Lines, all fixed before the first draw
**Order.** (1) Second hand on section 2's shares; judge's gate. (2) All closures at 24 and 36 ages, hashed. (3) Short age. (4) All draws. (5) One reading. A fault found after (4) ends the test without an answer.
**Checks.** Energy sum of the exchange <= 1e-10 of its parts (the cap's rounding reached 2e-12 in the box). 24 to 36 ages: Y <= .03, K <= .10, else that form is "not solved". Half step of the draws <= .01. Age .19, start I, U0 6: upper end of M(Y) <= .08 for all forms with memory, else the programs disagree and the test ends.
**Noise.** 16000 pairs. If a half width is above .05 (Y), .12 (K, Uv) or .025 (short age), pairs double with the next seeds, pooled, up to 128000; the program shows the half width only. Still above: "undecided".

| | Y | K | Uv (own word) |
|---|---|---|---|
| follows | upper end <= .25 | upper end <= .50 | "within a third": upper end <= .33 |
| misses | lower end >= .50 | lower end >= .75 | "wrong": lower end >= .67 |

*Why:* K = 1 is what no memory prints; Y as in reading A. A cell *follows* if Y and K do, *misses* if one does. If memory off + cap has its lower end in K below .50, the cell is "memory not tested" and can't follow.
**Throws:** three starts, two shears, own seeds each: six cells, at most six throws, three if the shears share a fate. Ages, forms and readings add none.
**Net:** start I, U0 6 again on the control net. If a form's Y or K moves by more than .15 there, its words read "on this net" and can't stop it.

| Outcome, for each form by itself | What follows |
|---|---|
| 5 or 6 cells follow, none misses, Uv nowhere "wrong" | a judged plan for a steady wall solve with that form |
| 3 or more miss, in two starts and both shears | that form ends between walls. If all forms with C = G R miss, second order ends there; if fixed places alone follows, reading on paths does |
| Uv "wrong" in 2 or more | no wall solve for that form |
| anything else | decides nothing; no second run on this flow |

**Where S, Z, D, F matter:** hardly in Y (.02 to .05); in K; beside the wall in strong shear; and at late age, where D grows as a power of age. One lifetime barely reaches the last.
**The eight gaps.** *Close first:* 1 (fields that slip: read weakly, P first, then L), 2 (index order), 7 (wave sum), and the new one, shares of single trios. *Checked:* 4 (cap in small steps). *Avoided:* 3 (every motion starts filled), 5 (the start is the last age), 6 (U held), 8 (one start, one answer). **A pass says nothing on 5 and 8, on which a steady solve hangs.**

## 6. Cost (4 cores, 15 GB; scaled by hand from small nets, within a factor of two)
| | Core hours |
|---|---|
| cheap forms with restarts, both age steps, 7 cells | 5 to 10 |
| full form, the same | 10 to 25; stored paths about 8 GB at 24 ages and more than fits at 36: births done in groups |
| draws, 16000 pairs, products on points | 6 to 12 (dense: about 100) |
| programming, second hand included | 2 to 3 days |

**Order:** linear + h first. Its word already says whether pressure forgetting and the cap carry exchange at like strength beside a wall. If money is short, drop 1c, then the full form: but its closures can't be added after the draws are read.

## 7. My strongest objection
**The test is kind to every form with some memory.** At Re about 30, 26 trios, one lifetime and no large slow swirls, fixed places do as well as paths: paths aren't needed here. What stopped us (spread growing with age, the part that never fades, slow carrying, which solution counts) needs settled flow and long memory. "Follows" would buy a dear solve without touching its likely causes of death; a miss might be the rings of few waves. For the *full* form a cheaper kill comes first: test 1 of the candidate's page as its judge corrected it (does memory end with lasting partners?), closures only. I'd run that first, and this test with linear + h whatever it says.

**SEEN.** `see.py`, `runs.py`, `dist.py` (closures: U0 0, 2, 6; energy 3, 12; starts I, II; ages .75 to 3), `noise.py`, `early.py` (exact, age .19, 4 waves, U0 6, 48000 pairs: M(Y) .03, upper end .045, for full, linear + h and fixed places alike), `one2.py` (shares), `kcheck.py` (my memory rate against followed swirls: 4e-4, 1e-4 at 12, 24 steps). K's lines were set after seeing the closures' distances. **Not checked:** start III, U0 3, 12 waves with 6 + 6 modes, 36 ages, the control net, a second method for the cap, literature.
