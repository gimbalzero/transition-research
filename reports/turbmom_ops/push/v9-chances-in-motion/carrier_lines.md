# Lines, second version: does the wrong share belong to the trio, or to the net round it? (Oddny, 30 December 2026)
**First version: NOT READY** ([report](../../judge/v9_loop_and_lines.md)); section 8 answers it point by point. **Second gate: PASS WITH CHANGES** (Sigrdis, [report](../../judge/v9_trio_or_net_gate.md)); all nine are made below, before any truth or closure on the new nets. 5 core hours (Ada). Derivation: [carrier.md](carrier.md).

**Question.** Two small fast waves y, z meet through a slow large one x, and the pair closure shares wrongly between y and z. Is that fault there when the three are alone, or does it come from the other three waves?

## 1. Nets
**Triangles** (picked by hand, no rule claimed): x = (1,0,0), z = y - x, y = (0,0,3), (-1,0,3), (-2,1,2), (-3,0,1), (0,0,9), (-3,0,9). |y| is 3.0 to 3.2 in the first four, 9.0 and 9.5 in the last two.
**Each in three surroundings:** *alone;* tetrahedron **A;** tetrahedron **B.** The fourth corner w is a whole vector, not in the plane of the triangle, with its three waves between a third and 1.5 times |y| long and no trio beyond the four faces; for the last two triangles only multiples of 3. A is the corner where the loop formula (setting *hole*) is most negative, B where it is most positive.
**The triangle is the same in all three:** same F and same losses of x, y, z. Losses: y, z and the other three k², x a tenth of the mean of y and z, all times one factor set by the *triangle's own* exchange R = X theta*/nubar², X, theta* and nubar taken over x, y, z and their one trio.
**Settings.** *Hole:* x and the edge opposite to it unstirred, others F = 1. *Strong x:* x at F = 2, else as hole. *Ada's control:* x and its opposite at F = .5, loss of x equal to the mean of y and z.
**R = .5 for the verdict,** then 1 and 2. A tetrahedron's own R is 1.55 to 2.6 times the triangle's, and 12 to 14 times for (-3,0,1), a thin triangle; so R = .5 here is about the hint's R = 1 in five triangles (the hint's own trio had .70 by this measure). These figures are for *hole*; strong x is close. Nets, corners and formula: [apex.log.txt](apex.log.txt), printed at R = 1; the formula's sigma is proportional to R.

## 2. Truth and closure
**Exact:** ladder, rulers .6 and 1 times the largest F, rungs to 9, to 10 where 9 doesn't settle. *Settled:* the three numbers of the triangle xyz move by under 3% of its |Pi| from rung M - 2 to M and M - 1 to M on both rulers, and the rulers agree within 3%. Only this trio must settle. |Pi| is the length of the mean of the two rulers at rung M, and that mean is the value. A solve with residual above 1e-6 doesn't count as a rung.
**Closure:** direct interaction with the true stirring; steps .08 and .04, extrapolated as (4 x fine - coarse)/3; step and range as `grid(n, step, 9)` of `closure2`, for *alone* with the losses of x, y, z only; tolerance 1e-7 within 200 rounds, else no answer; G under 1e-3 at the end of the range; start 1, and start 2 at step .08.
**Counted:** exact side settled; an answer from every start; at step .08 the starts agree in each of the three numbers within .5% of the exact |Pi|; G has died as said. Anything else: *not counted*, listed with its reason. No random paths unless hours are left at the end; then by the judged rule, reported beside the rows; they change no row and no sign line.

## 3. The number
    sigma = [ (Pi_y - Pi_z) exact - (Pi_y - Pi_z) closure ] / ( 2 |Pi exact| ).

e = the largest of: sigma's change with the exact side at M - 1 instead of M, with ruler .6 or 1 instead of the mean, with the fine step instead of the extrapolated value.
*Resolved:* |sigma| >= .01 and >= 3 e. *Wrong share:* resolved and |sigma| >= .06.

## 4. What each claim says
| | alone | A and B, hole | A, strong x |
|---|---|---|---|
| *From the net, by the loop* (mine) | far smaller than in A | signs as the formula: A negative, B positive | **sign turns**: positive in all six (B: negative in five, positive in (-3,0,1)) |
| *Inside the trio* | wrong already | same sign as alone | same sign as alone |

"Inside the trio" holds carrying by x *and* every higher corrected coupling a lone triangle has; the test can't part these two. "From the net" holds the loop and higher ones through the corner; only the signs speak for the loop. In *hole* x has no more energy than the net hands it; *strong x* is there for those who say that only an energetic slow wave carries.

## 5. Rows, at R = .5, for *hole* and for *strong x* each; the first that applies
A triangle is counted if alone, A and B are. n = triangles counted.
1. n < 5: **not examined.**
2. Fewer than four counted triangles have a wrong share in at least one of alone, A, B: **no wrong share to explain.**
3. Alone |sigma| < .06 and under a third of the larger of |sigma| in A and B, and that larger one is itself a wrong share, all in the same n - 1 triangles or more: **from the net.**
4. In the same n - 1 triangles or more: alone is a wrong share, A and B each have a resolved sigma of alone's sign, and alone's |sigma| is at least a third of the larger of theirs: **inside the trio.**
5. Else: **can't tell.**

Rows are read only for a setting whose 18 nets have all been tried; otherwise it is "not run".

**The loop's signs,** read if row 3 applies in at least one setting: the resolved sigmas in A and B of counted triangles, both settings together, against the formula. Fewer than 16: *signs not examined.* At least nine tenths right: *with the loop's signs.* Fewer: *the sign line fails.*
**Reported, no verdict:** the same rows at R = 1 and 2; Ada's control (carrying expects it to shrink strongly; the formula says .59 to .97 of the hole in A, .92 to 1.22 in B, same signs; three things change at once, stirring, x's loss and the tetrahedron's R, 1.26 to 2.25 against .78 to 1.31, so no verdict); sigma alone for the four small against the two large; the slow wave's own error, rho and chi everywhere.
**Order of runs:** R = .5 hole, R = .5 strong x, R = 1 hole, R = 1 strong x, control at .5, R = 2, paths. What the 5 hours don't reach is "not run".

## 6. What each outcome changes
*Each is said per setting. If the settings differ, both rows are reported and neither is said without its setting.*
- *From the net, in both settings:* on these triangles, at this exchange, the sentence "carried exchange is shared wrongly" isn't about the trio. With the loop's signs: versions 2 and 7 hear that a trio's share in the pair closure can be spoiled by the waves round it, for corners chosen to be extreme. **Not said:** that carrying or memory is harmless, or anything about a flow.
- *Inside the trio:* the lead stands, and which of its two causes is open.
- *No wrong share, or can't tell:* said so; the lead stops here.
- A failed sign line doesn't refute the derivation, which speaks of weak exchange; it says that weak exchange doesn't reach R = .5 on these nets. "Not examined" says nothing.
- No number here sets or mends a form.

## 7. Choices nothing forces
Triangles, extreme corners, a tenth, F = 2 and .5, R and that the triangle sets it, .06, .01, 3 e, a third, n - 1, four, 16, nine tenths. None is changed after a number.
**Seen before:** all of the examiner of memory (S and L, exact and closure, R = 1, 2, 4); S and L at R up to .16; the hint. On the new nets the formula only; the judge computed their limit R -> 0, which is the formula.

## 8. The first gate's points
1 the triangle sets R and its losses, the same alone and in A and B. 2 triangles listed, no rule. 3 control: figures redone (they changed with point 1), no verdict from it. 4 row renamed to what it tests, third causes named, x stirred in a second setting. 5 no verdict without a wrong share (row 2). 6 section 6 cut. 7 corrected. 8 all in sections 2, 3 and 5; the corner search now covers every allowed corner and says "not in the plane".

## 9. Amendment, 30 December, 00:55 UTC: written AFTER the numbers at R = .5 ([trio.log.txt](trio.log.txt))
**By the lines as they stand both settings are "not examined":** all three nets are counted for triangles 1, 2, 3 in *hole* (n = 3) and for 1 and 5 in *strong x* (n = 2). That verdict stays as the verdict of the lines.
**Why.** Five nets of *hole* and four of *strong x* don't settle by rung 10; in *hole* they still move by 3.2 to 5.7%, against the 3% asked. For (-3,0,1) in A the closure gives no answer from the second start.
**Added.** The same nets go to rung 11, both rulers, by the same rule (M = 11, moves from 9 and 10). Nothing else changes; what doesn't settle then stays not counted; nets without a closure answer stay out. *Reason:* rungs are a numerical limit, to be refined until the answer stops moving; 10 was a limit of cost.
**Seen when this was written, so it isn't blind:** in *hole* alone is .015 or less in all six; A is -.18, -.18, -.34 in the three counted, and the uncounted ones look like -.41 and -.30. So I expect *hole* to read "from the net" if triangles 5 and 6 settle. *Strong x* can't reach five whatever happens unless (-2,1,2) settles too, which moves by 14%.
**Kept apart:** every row read with rung 11 is marked *with rung 11* and pending until a judge has ruled on this amendment.
