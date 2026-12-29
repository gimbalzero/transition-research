JUDGE REPORT  mode=DERIVATION  item=v5 statement 1 (cuts that do not feel the filter)  commit=fe0f91eb4dfc58377a1da1c2f5badd035d5427c7
VERDICT: UNSOUND as worded. The path theorem holds with limits, but the two-way split and section 4 draw from it a conclusion about filter shapes that is false.
(P = reports/turbmom_ops/push/v5-size-by-size/page.md, L = .../lines.md)

FINDINGS (most serious first)

1. [decides] "Filter shape" is not "path in H" (P:42-46, P:50). The theorem needs agreement over ALL paths, including ones whose shape changes on the way. The paths a size filter h_i = K^2 s(k_i/K) can make are a much smaller set, and the concatenated path used in the proof is generally not one of them. So "not path-independent" does not give "the answer holds the filter's shape", and "same answer for every shape" does not give "ordinary closure".
   Counterexample, with the sizes of L (1,2 and 1.6,3.2 are both ratio 2): let y(K) = K^2 s(1/K). Then h2/4 = y(K/2), h3/2.56 = y(K/1.6), h4/10.24 = y(K/3.2). Take the smooth step dX = a(h1,h2/4) d(h2/4) - a(h3/2.56,h4/10.24) d(h4/10.24), with a a compact bump. The two integrals are equal after K -> 1.6K, so X(end) = X0 for EVERY shape s. But two monotone paths from (8,8) to (3,.1) give X - X0 = -0.751 and 0, so no Y(h) exists.
   Run: ragnfrid/shape_blind.py (log shape_blind.log). Six shapes, including L's three, agree to 3e-17.
   This is a made-up F, not one of the cuts. It shows that the logical step is missing, not that any physical cut behaves so. P:46 excludes only "two or three shapes"; agreement for all shapes is not covered either. Whether demanding it for every assignment of sizes closes the gap is not shown.

2. [decides] Section 4 (P:50) "a single cut can't be the source of the equation and also free of a hidden choice, unless it is an ordinary closure". Beyond finding 1: (a) an ordinary closure is not free of choices. Which averages are kept, what stands for the dropped one and where it starts (P:26) are all still there; only the filter's shape drops out. (b) "Source of the equation" is not addressed by the theorem, and door (b) (P:52) itself proposes the step as a source. (c) Door (c), a filter forced by physics, would be a non-blind cut without a hidden choice. (d) The setting is a finite net, and the sentence is unqualified.

3. [decides, for lines] "Door (a) is closed" (L:31) does not follow. Door (a) is a row of cuts coming together (P:51). Two members on twelve six-swirl nets cannot show that a row does not converge; the page's own chain example converges slowly (P:18). The maker of the idea would also be declaring it dead (research rule 6).

4. [decides, for lines] Cut 2 has no check of its own and is not fixed. L:12 and L:20-21 test cut 1 only. "The coupling of each trio... follows its own step; everything above zero" (L:11) does not say which corners and lines in the coupling's step are full or bare, which index or noise vertex types are followed, or whether the pair step then uses the full coupling. Two implementers can build different cut 2s, chosen after results are seen. A coding error could produce "closed".

5. [limits] "No answer" is undefined (L:24, L:31). A solver stopping counts toward closing the door, although an earlier judged page had "the solution ends" turn out to be the program's end (judge/push_three_swirl_answer_derivation.md). D and "half of cut 1's" are undefined when cut 1 or one shape has no answer.

6. [limits] "The filter hardly matters here -> on to shear" (L:29). This fires on D alone, with any miss M, and without cut 2 ever run. It therefore says nothing on whether cuts come together, which L:5 says the test decides.

7. [limits] Unforced choices in L, not listed as such: the three shapes (one, "even", takes no sizes in at all), sizes handed to random swirls "in the order drawn" (no link between size and dynamics), 2%, one half, 9 of 12, 6 of 12, and c = 1. The exact error is stated against the largest energy (L:9) while D and M are divided by |e exact|, and no bound ties the two. "M not larger" has no tolerance. Note M >= D/2 by construction (the P:44 inequality).

8. [limits] Unstated assumptions in the proof (P:30-38):
   - Smooth F gives only local existence and uniqueness. Every path, and every concatenation, must have a solution all the way. "One solution along each path" is overstated.
   - "Whole memories" make X a function space, where reversibility is not automatic. It is fine for a fixed discretisation.
   - There must be one common start. At finite h0, "very strong friction" data are only asymptotic, and they must satisfy the step among themselves. With the start at infinity, different directions are different starts (L's three shapes start at different h).
   - h = 0 must lie in H, or be a continuous limit of it.
   Restricting to monotone paths in a box does NOT break the proof (checked by the same argument).

9. [minor] "An ordinary closure" (P:40): Y is only shown to exist, and it may be computable only by integrating F. The converse is immediate (F = dY/dh). For a closure given implicitly it needs invertibility in X and one branch; folds are excluded at P:46. Pair closures here are known to have more than one solution.

10. [minor] P:44 assumes a single true settled state at h = 0 and a filter that is removed. It does not apply where the filter is the real stirring (P:12, P:22).

CLAIM BY CLAIM
1. Claim and proof: SOUND WITH LIMITS. May say: "For a finite discretised net, a smooth step, one consistent start, and solutions existing on all paths in H: the end value is the same for all paths, mixed and changing shapes included, iff X is a function of h along them."
2. "So Y is a rule... blind to the filter": SOUND WITH LIMITS. May say: "Then the kept averages are a single-valued function of the net's friction and stirring; conversely such a smooth function can be written as a path-independent step. Nothing says Y is cheap, explicit or obtainable without the step." The split "Not blind. Its answer holds the filter's shape" is UNSOUND (finding 1).
3. |a1-a2|/2: SOUND WITH LIMITS (triangle inequality; one true value, filter removed). Both answers may be worse than this.
4. Section 4 sentence: UNSOUND. At most: "a step that is path-independent over all of H adds nothing to the closure it integrates to; independence over filter shapes alone is not shown to imply that."
5. Diagram closures are blind: SOUND WITH LIMITS. For the pair closure with whole two-time G and C, h enters only the linear part and stirring, so the step is an exact derivative and integrates back. The same structure holds for the next skeleton term solved together (not the frozen or first-order variants) and for the three-swirl answer with the vertex kept in X. This holds on a branch followed without folds, with a consistent start and no frequency or memory cut. It is not true of rate-memory forms by this argument. The dropped term has no found solution at full weight on the flow (push/dropped-term/page.md).

EMPTY OR NOT: not empty, but elementary (it is path independence = integrability). Its one safe consequence: independence of the path cannot choose among closures, since every single-valued closure passes. The page states no local test (cross derivatives) and does not show that cut 1 or cut 2 as defined fails it.

LINES, ruling: each outcome can occur, and L was committed with no program beside it (git show --stat HEAD). The control is a sound code test for cut 1. The measure does test dependence on three particular filters on random nets. The decisions for the "closed" and "hardly matters" outcomes do not follow from them (findings 3, 6), and cut 2 is not testable as written (findings 4, 5). The lines do not test statement 1 itself.

WHAT THE RESULT MAY CLAIM: the wordings under claims 1, 2, 3 and 5.
WHAT IT MAY NOT CLAIM: that shape-blindness means ordinary closure; that a non-closure cut necessarily depends on filter shape; anything for continuum, walls, shear or a flow; that three shapes show blindness (the page says this itself).
NOT CHECKED: the literature in section 1 and Blaizot et al.'s result (not opened); the 1.124-1.785 numbers; no numerical check of the pair-closure identity (argued from the equations' form); no cut was run on any net; novelty. No closed, sealed or score file opened. Nothing in the worktree changed.
