JUDGE REPORT  mode=AUDIT  item="v3 one path, comparison and corrected wording"  commit=c1f5e8639  (Thurgunna)

VERDICT: UPHELD WITH LIMITS overall. A holds; B, C, D hold with limits; E holds with limits; F's table needs corrections and F's last sentence is NOT UPHELD.
Reason: the one-path computation is right and reproduces, but section 5's by-hand comparison mixes two boxes, and "breaks in the joining, not in the legs" is not what either page shows.

FINDINGS (most serious first)
1. [decides F] "in both limits 2.2 breaks in the same place, the way the three legs are joined, not in the legs" (comparison_9.md) does not follow.
 - On version 9's side D sits in each leg's two-time average. That is in the legs: 3-11% of the miss on the net, 6-26% in the eight crowds, 80% in one trio of a judge's net (screen-grade).
 - Y is each line's own path shift, made of each swirl's own partners. Version 9's judge refused to call L+Y one thing.
 - early_22.md section 4.2 and its report say the failing part (product, reading, coupling) is not isolated. "The way the legs are joined" names one.
2. [limits F] Table errors.
 - "Closes to 1e-4 of the miss": sum_page.md says 2e-4 or better in seven of eight trios and 8e-4 in the eighth (1e-4 is the equal-loss case).
 - "Size of D 3 to 11%" omits the crowds' 6-26%.
 - Row "At fixed places left out: D there + L | L alone" compares unlike closures. Version 9's is a C=GR form read at places. Mine is pairs, which keeps D at places, and D is not zero here (+.67 at 2.5, -.46 at 4, -.66 at 5). So "What differs: D ... a start without viscosity can't show it" is true of D on paths only.
 - Point 4, "neither has one mechanism", should read "none has been shown".
3. [limits B, C; section 5 wrong] The by-hand numbers +2.54 and +7.30 subtract endless-box lines_d, divided by the endless a (.497 at 2.5), from the box's b, and are set beside box draws (a .444).
 - My exact mode sums on the draws' own box (own triad coefficients, no draws, rate P+k^2): a=.4440 and 4.620; lines_d -6.01 and -15.31 (page -6.32, -15.44); pairs -.80 and -6.89.
 - So the by-hand L' is about +2.21 at 2.5 (+-.07 from b) and +7.17 at 4. Against +1.93+-.23 and +7.13+-.09 that is 1.2 and 0.4 errors. The "2.6 errors" is the box mismatch. So "I haven't shown that this is the reason" can be closed: it is.
 - "Gives L' without draws" is also too strong. b-lines_d equals L' only if closed' and the off-diagonal part vanish, and b still comes from draws.
 - Does it matter? Not for the word by the draws. It does for the by-hand route: 2.54 would read "no better than three" at 2.5, 2.21 reads "in between", 0.1 inside the 2.31 border. The border uses endless-box L+Y, and I did not compute its box value. So the word at 2.5 is marginal between boxes.
 - The same mix sits in early_22's L at 2.5: in box terms b-pairs is about -3.0, not -2.73 (the by-itself -2.91+-.20 agrees with -3.0). Y is endless minus endless and is unaffected.
4. [limits B] The sum check cannot test the ride at all.
 - Any factor on the new term (1, .5, -1) is still a pure phase on each wave, so b is unchanged. I confirmed per mode to 2e-14. L'+lines'+closed'=b holds for a wrong ride too.
 - At 2.5, 3 errors = 2.3, which is 60% of b and more than L' itself.
 - What does support B: my deterministic check that the code's v1, v2 equal u1, u2 shifted by the particle's path built by hand (0 and 2e-16); ride=0 equals together.py (N=24, 3 draws, exactly); the box route of finding 3.
5. [limits B] Convergence.
 - Only b was checked from 12 to 16. L', lines' and closed' exist at one cut and one box (4 pi).
 - My paired run (first 60 starts of O0, cut 16 against 12): L' shift +.07+-.13 at 2.5 and +.02+-.03 at 4. No sign of a shift, but not a 2% demonstration at 2.5.
 - Box dependence at 2.5 is probably about as large as the error (endless lines_d -6.32 against box -6.01). The number is a box-4-pi number.
 - The statistical errors are right: std/sqrt(6000) = .232 and .085, 40-block .206 and .074, mild tails. They leave out a's error (about 1% at 2.5), the cut and the box.
6. [minor, amendment] Fair.
 - The lines in section 3 are unchanged by diff. The cure was forced by the b check, which does not involve L'.
 - No new-run file predates the 07:50:54 amendment. The void files are as described (40 x 250, cut 8).
 - "No L' was read" cannot be verified. For the record only (void data, not a result): they give L' about 2.78 and 7.63, which at 2.5 would have read the other word. Nothing in the committed changes follows that.
 - read_one.py was first committed after the void run; its word logic matches the table.
 - Seeds changed (1000 to 200000) without the page saying so.
7. [limits C] The identity is confirmed. Raw ring rates of the 6000 draws, without the polynomial, equal box P+k^2 within errors in eight shells from k=1 to 6 (e.g. 9.32+-.07 against 9.32; 25.90+-.21 against 25.86).
 - "In a large box the average is exp(-k^2 t^2/2) times the fixed-places one" is shown to second order in t only.
 - "Off-diagonal averages hardly count (agree within errors)": the errors .76 and .58 are too coarse for that argument. A sharper route, b - L' - closed' - box lines_d, gives +.02+-.09 at 4 (supported) and +.31+-.24 at 2.5 (not resolved).
 - That "lines'" (graphs with a double line) is the same thing as closure lines carrying all off-diagonal averages is stated, not shown. Section 5's "same definition of L'" sits beside "their lines are diagonal only".
8. [limits B] Section 4 "What it says" gives the ordering at 4 only. At 2.5 one path has the SMALLEST loop in size (1.93 against 2.73 and 2.89).
9. [minor] Choices not listed: cut 12, box 4 pi, degree-6 fit of c1 (data to k=7.5, held flat above 7.2), D taken from fixed places, the check's b (400 starts, cut 12) differing from the table's (192, cut 16). "Seven of eight trios" in section 5 are eight crowds from four trios. The title of early_22 ("Why ... wrong early") covers the t^3 term only.
10. [minor, E] Statement 4: Y includes D at places (-.46 of -3.31 at 4), not only "single swirls lose more". "Mostly real for the trio" and "because carriers are as large as the carried" are readings: no run varied the scale ratio. Statement 1: legs.log's excess of exact over P at places is largely lattice weighting; box-weighted P gives .835, 1.993, 4.022, 7.822, 14.33, 22.87, 33.73, closer to exact in all but the lowest band.

PER CLAIM, WITH WORDING THAT MAY BE PASSED ON
A. HOLDS. "With v(x,t)=u(x+rho(t),t), rho the position of one particle with uniform start: equal-time spectra and b are unchanged, dv/dt=B(v,v)+(v(0).grad)v, and sorting the graphs into double-line, no-double-line and closed is a complete split of b." "Lines'" is a sorting by graphs, not a shown closure.
B. HOLDS WITH LIMITS. "Gaussian start, t^3, no viscosity, box 4 pi, averages over all space, draws: L'/a = +1.93+-.23 at k0=2.5 ('in between' by the prior lines) and +7.13+-.09 at 4 ('one path is no better than three'). Errors are statistical only. The sum check does not test the ride term."
C. HOLDS WITH LIMITS. "To second order in age, averaged over the box, the diagonal forgetting rate on one path is the fixed-places rate plus k^2 (one-component u^2=1). Reading near the particle isn't computed." The box-picture explanation is heuristic.
D. HOLDS. "In both limits, at first order beyond pairs, averaged over all space, one common path puts the particle's ride into each line and the loop has to take it out. Reading at the particle is not computed." Not: that the remainder is larger at every size (not at 2.5 here).
E. HOLDS WITH LIMITS. Statements 1-3 as worded ("right" means to second order in age; percentages reproduce from early.log). Statement 4: "From k0=4 up most of the form's miss is Y, the difference between lines with D read at fixed places and on paths (74, 87, 113% at 4, 5, 6); L is the smaller part there and most of it at 2.5." The "why" may be passed on only as an untested reading. L at 2.5 carries a box mismatch of about .3.
F. Table: NOT AS IT STANDS (finding 2). Points (1) and (3) hold. Point (2) holds in the sense that D is what C=GR drops (zero here on paths by proof; zero there on paths with equal losses). Point (4) holds only as "none shown". The "What this allows" sentence: NOT UPHELD. Passable: "In both limits, at this order, each single swirl's answer on its path is right; 2.2's miss is D in the two-time averages plus a remainder L+Y; neither L nor Y is generally the small one, and no single broken part has been identified."

WHAT THE RESULT MAY CLAIM: the wordings above.
WHAT IT MAY NOT CLAIM: that the joining rather than the legs is broken; that the sum checks verify the one-path program; that L' is converged to 2% or is an endless-box number; anything near the particle, with viscosity, shear, later times, settled flow, or for a repair.

REPLAY: read_one.py on a copy of the data with a freshly built pieces gives one_path.log identically; piece O0 regenerated bit-identical. tools/verify_logs.py does not cover these push/ logs and was not run. Cost well under one core hour.

NOT CHECKED: the other 59 O pieces and the G, B, C pieces regenerated; a second box size for L'; the form's H or the form's miss in the box; "b .2% off on 24 starts"; early_22 make.sh; version 9's numbers (read from its pages and judge reports, not rerun); page.md; prior art. No closed file opened. Nothing written in the worktree or data folders; my scratch directory is removed; only my own two background runs, both finished.
