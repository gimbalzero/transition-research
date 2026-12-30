# Judge's report: the early exchange of version 2.2 in pieces
Stored word for word. Judge: Thorgerd (fresh, neutral brief). Item: `push/v3-motion/early_22.md` at 97fd91a72. The page was corrected afterwards.

JUDGE REPORT  mode=DERIVATION  item=early_22 (unnumbered)  commit=97fd91a72
VERDICT: UNSOUND as worded (headline reading). Expansions and graph sorting are SOUND.
Reason: what the form misses is mostly not "what the three do together" by the page's own pieces.
Sections: 1 SOUND. 2 SOUND WITH LIMITS. 3 SOUND WITH LIMITS. 4 UNSOUND. 5 incomplete.

FINDINGS
1 [decides] The remainder is L plus Y, and Y is single swirls' lines read two ways, plus D. Remainder minus L (from the table): -.16, -1.27, -3.31, -5.47, -7.05 at k0 = 2.5 to 6. L is 94, 58, 26, 13% of the remainder at 2.5 to 5, with the opposite sign at 6. At 4, "what the three do together" is -1.2 of -4.5. The page itself says the remainder "is loop and change of reading together".
Sentences to change:
- "What it lacks is what the three do together, and read on paths that is more than half of the whole."
- "The fault is the product of three single memories."
- "In the exact flow the three together lose far more": no exact three-swirl memory is computed.
What is shown: path answers and averages are right to second order, yet the exchange formula joining them misses b. Which part of the formula fails (product, reading, coupling) isn't isolated.
2 [limits] "18% at t = .2; measured ... 13%. Pairs: 5% and 3%" isn't like for like. 18 and 5 are relative to a·t; 13 and 3 are relative to the exact flux. From the same series (1+b t²/a) form/exact-1 is 27% and pairs 7%. The truncated series is far off at .2, so "Why version 2.2's form is wrong early" is shown only for the t³ term.
3 [limits] "Pairs ... lack a small piece only": true at 4 to 6 (8 to 14%); 34% at 3 and 72% at 2.5.
4 [limits] "against my first idea": T concerns partners riding on a larger motion in a sheared streak. Here there is no shear and no larger carrier, and at 6 the sign agrees.
5 [limits] Not replayable from committed files. early.py needs e, f and T npz files; neither they nor their seeds are committed. With the scratch copies the output is identical to early.log. legs.log records no seeds; my seeds 0-29 differ from it within a few errors.
6 [minor] Y "being what the lines lose" omits D at places (-.46 of Y at 4).
7 [minor] Unnamed choices: the time label of the energies that defines E; "L left over" subtracts endless-size closures from boxed exact (a = .44 against .50 at 2.5). L_k (lines) and L (loop) share a letter; the logs call L "T" and D "A".
8 [minor] legs: exact exceeds P at places by up to 7 of its errors. The stated "1 to 4%" holds; the cause isn't stated.

CHECKS MADE
Expansions: I re-derived both closures (C(t,r), the integrals t³/6, the loss on each leg); they match pieces.cpp. The exact recursion is right.
Viscosity: leaving it out is justified, more strongly than worded. By parity of the Gaussian fields, t³ has only inertial and ν² terms; the ν² ones are exact in all three, and the form's viscous S, Z enter at t⁴. So the t³ miss doesn't depend on ν (my argument, not run). The quoted b/a are the inviscid ones.
D = 0 on paths: proof holds. D vanishes at r = 0 and at t = r, and its slope in t at t = r is a gradient against a no-slip wave.
Sorting: my own net (6 variables, 4 triads, unequal variances, exact averages). Double-line graphs from together.py equal the direct-interaction series to 1.4e-14; all graphs equal the exact recursion. So neither class holds what the other has. On 4 vertices the only other graph is the tetrahedron. L is computed independently, not as a leftover.
Exact numbers: 180 new starts, box 4 pi: -3.80, -5.28, -8.18, -10.60, -9.09 (errors .03 to .08). 48 starts, box 6 pi: -3.91, -5.21, -8.16, -10.71, -9.01. Same seeds with cut 16 and 21: equal to 1e-4.
Closures' own programs: -3.65, -6.92 reproduced.
Sum closure: exact against "L + single pieces" by itself agrees within 0.8 to 2.4 errors.

No number here is offered for any equation.

MAY CLAIM
- For this start, inviscid, at t³: exact, form and pairs b/a as tabulated.
- Pairs equal the double-line graphs; they lack exactly the loop.
- The form's single swirls' answers and averages on paths are right to second order; D is zero there.
- The form's exchange formula still misses, by 55 to 76% of exact b.
- At places the loop is 8 to 14% of b at 4 to 6, larger below.

MAY NOT CLAIM
- That the form's miss is mainly a joint memory of three, or specifically the product.
- That this accounts for the 13% at t = .2.
- That the first idea T is refuted.
- Anything on shear, later times, other spectra or settled flow.

NOT CHECKED
Viscous case by computation; a separate recomputation of H and P on the lattice; round_dump's time-step convergence beyond what own() does; the trio-memory third derivative against this b (my net check used the recursion); tools/verify_logs.py (these logs aren't under it). No closed file opened. Nothing in the repository changed; my scratch directory is removed.
