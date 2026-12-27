## 12-27, does second order on fluid paths give the exact exchange in a sudden shear? (Kreszentia; rules by Gundula; PROVISIONAL, not audited)
**Question.** Put a box of swirls suddenly in uniform shear. Does the exchange among them, computed to second order along the sheared paths, with 1c's cap, stay near the exact one? And does its memory matter?

**Reasoning.**

    du_k/dt = L_k(t) u_k - i P_k(t) [k_j(t) (u_j u)_k],   k(t) moves with the shear     exact, cut to fixed labels, none entering
    Y_k = R_k - (linear motion of the same start)                                    what partners have handed over
    M^2 = |Y_form - Y_exact|^2 / |Y_exact|^2,  noise taken out by halves of the draws
    form: R from C = G R along the paths, G answering with h, S and Z                  page.md (3) to (8)
    memory off: h = S = Z = 0, G is linear motion alone

The cut is no error of M: form and exact equations live on the same waves, and a trio counts only with all three inside. So a miss would be the form's own. "Near" says little by itself, since the linear motion feeds the exchange too; hence the rival without memory, with and without the cap. Lines fixed first: a miss is M >= .50 (lower end), follows is M <= .25 (upper end) and .05 better than memory off.

**Outcome.** *Go on*, for the equations cut to these waves, with none entering. Eight cells (two starts, S tau0 = 2 and 4, 1 and 1.5 lifetimes): seven follow, none misses, one reads "averages near, memory not tested". M of the candidate is .09 to .15, at S = 0 .15 to .20. In four of the seven the cap alone would do it. In seven of the eight the cut flow isn't settled, so this isn't a statement on an uncut flow there.

**Broke on.** Nothing in the form at these lines. Two check lines were missed: noise at short age, and the exchange sum (2.1e-12 against 1e-12), which is rounding in the cap. Both repeats met their lines.

**Taught.**
- At S tau0 = 4 a memory without partners, once capped, does about as well as the full one. A test of the memory needs the capped rival beside it; the uncapped one flatters.
- Averages can't tell the candidate from 1c or linear + h here: they lie within .02 of each other in every counted cell.
- Exact equations cut to the form's own waves make the cut harmless for the test, but not for the claim.
- The cap's search for a direction breaks the mirror symmetry of waves that are their own image. Solving on all waves removes it.

**Closed.** Nothing by my word. **Unsure.** Whether it holds with waves entering, later than 1.5 lifetimes, or at walls; which part of the memory helps at S tau0 = 2; how independent the eight cells are (the judge says two to four).
**Files.** `push/shear-averages/` (frozen, page, report, cells, logs).
