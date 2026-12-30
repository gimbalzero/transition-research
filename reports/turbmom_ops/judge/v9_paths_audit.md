JUDGE REPORT  mode=AUDIT  item="v9 does version 2.2 make up the loop, result"  commit=45192f6d8de4799a1f5fef620c3f3ffcac433b7b  (Ingvild)

VERDICT: UPHELD WITH LIMITS (claim 3 NOT UPHELD)
The numbers reproduce and the headline follows the frozen lines, but only for loss k², with no spare cell, and several sentences around it are wrong or too wide.

REPLAY
- Eight paths.py runs replayed (2 1 k2 12; 1 1, 3 1, 3 2 at n8; 2 1 cut 6; 4 1 steps 960 noL; 4 2 one; 6 1 one): identical text to paths.log.txt apart from cpu.
- Own program (ingvild_own.py: Cartesian tensors, every time integral in closed form, nothing imported): P, K, Kg, K' for all 36 crowds at n=8, radius 5. Agreement mostly 1e-4 to 1e-3; largest is K in trio 3 U1, 1.6% of K (the log's time grid, about .1% of |L|). L is not my own; it was confirmed by an earlier audit.
- Plan at c27982213 (04:30:35) precedes the result commit (04:47:49); program and reader unchanged between them. Commits can't show when runs started or were read.

FINDINGS
1. [decides claim 3] "C = G R, which 2.2 takes, changes the answer ... by as much as the loop or more in several cells" is not shown.
   (i) Kg-K is the shortcut put into pairs at FIXED PLACES. It is not what 2.2 drops, which is D on paths. With a loss alike for all D is zero (below), yet |Kg-K|/|L| is .11 to 16 there.
   (ii) Even at fixed places, |Kg-K|/|L| in the eight cells is 3.32, .68, .25, 1.27, .29, .08, .14, .54 (ingvild_shortcut.py): at least the loop in TWO cells.
   (iii) paths_result §2 ".5 to 5 times the loop" quotes paths_read's "miss over |L|" (4.09 ...), which is |K+L-Kg|/|L|, Kg's miss, not how far it moves.
2. [decides wording] "In four of those six the loop itself is under 4% of the transfer, so there both are near" (In short) is false for trio 2 U1: pairs miss .039 of |P|, 2.2 misses .279. K' is -.641 against exact -.362, 77% too strong. In trio 4 U2 2.2's miss is .044 against .010.
3. [limits claim 1] The plan asked to report whether the other losses change the word (§3). The result gives tallies only. They do change it. By the plan's own rule on trios 1-4 (ingvild_settle.py, which also does the missing settling test, n 8 to 12 and radius 5 to 6):
   loss alike: 5 cells settled, r<1/2 in 1, r>=.9 in 2: "depends". All eight at n8: 2 and 3, still "depends".
   loss k^(2/3): 7 settled, 2 and 4: "depends".
   Unsettled by radius: loss alike 1 U2, 2 U2, 4 U2 (3.8 to 12.5% of |L|); k^(2/3) 4 U2 (15%). Their r barely moves.
4. [limits claim 1] Margin and weight. Exactly six cells have r>=.9 and six are needed. They are 1.13 to 7.15, so the .9 line could rise to 1.12 without change; one cell fewer gives "depends". Numerics don't threaten it (moves <=1.6% of |L|, and the exact-time values agree). The same counts come from reading along P only or the largest of the three numbers. Summed misses: 2.2 1.36 times pairs (1.15 without trio 2 U1). Only three cells have |L|/|P|>.04 (3 U1, 3 U2, 4 U1): one nearer, two farther, summed ratio 1.11. So "2.2 doesn't make up MOST" is firm at k² (r<1/2 in one of eight); "farther in six" rests largely on cells with little loop. Trios 5, 6 at k²: farther in three of four.
5. [limits claim 2] True for trio 3 U1 (r 1.13) and 4 U1 (1.32) at k² only. Trio 3 U2 has a 6% loop and 2.2 is nearer (.35). With loss alike, large loops are half made up in some cells (trio 3 U2 r .50, trio 1 U1 .52).
6. [limits claim 5] "Then paths alone don't bring the loop there either" is too strong. The 12 values are right, but for the plan's four trios 2.2 is nearer in 5 of 8 cells, under 1/2 in 2, and by the plan's rule it "depends". Fair: paths alone don't bring it in general; how far they go varies from r=.23 to 48.
7. [limits claim 5] "Two possible sources" holds only if the second means everything on paths that isn't a change of one line: K+L-K' less D's part. That is not the Eulerian L, and it includes vertex-like terms from viscosity read along paths and the foursomes/trios at the start that kprime.md names. "The loop of trios that no way of reading brings": one way of reading was computed.
8. [minor] "Plain pairs fail grossly (K=-13320 P) and 2.2 doesn't": true on K's scale, but there exact is -39 P and K' is -7 P (paths_check, line C), so 2.2 keeps under a fifth of what remains.
9. [minor] The two-step split depends on order: with loss alike, C=GR is wrong at fixed places and right on paths, so K to Kg is not an error 2.2 carries. Logs are .log.txt, outside verify_logs.py.

(d) IS D ZERO WITH A LOSS ALIKE, STIRRED AND SETTLED, AT THIS ORDER? Yes (my hand derivation, not tested numerically).
Read on paths, dv/dt = -n v - (grad p)(x+eta) + f(x+eta); a uniform damping reads along a path unchanged, so B=0. In <v_k(t) u_k(s)*>: (i) f after s is independent of the past, which includes u(s) and eta(t): zero. (ii) grad p_k at the unmoved point is along k and drops under P_k. (iii) The shift term <(eta_q . grad) grad p_m u_k(s)*> at leading order factors into <eta_q u_-q> <pressure of (-q,k), u_k(s)>, which is h C_k; its fourth cumulant is higher order. So C obeys G's equation with C(s,s)=R: C = G R. This agrees with next-form's D, whose source carries B.
So the loss-alike cells do show reading on paths without the shortcut, against exact, at this order: what that brings is as in finding 6, and what it doesn't bring is the whole of K+L-K' there. For loss k², the test can't part D from the rest. Full/bare answers inside S, Z drop out at this order. Whether 2.2's cap acts at this order I did not check.

(e) WORDING I WOULD ALLOW
1. "For trios 1 to 4, U1 and U2, given energies, loss k², no shear, first order beyond pairs: 2.2 (with C = G R) is no nearer the exact transfer than pairs at fixed places in six of eight cells, all settled, with or without trio 1 U2. Under half the pairs' miss in one. With loss alike or k^(2/3) the same lines give 'depends'."
2. "In the two cells where the loop exceeds a tenth of the transfer (trios 3, 4 with U1, loss k²), 2.2's miss is at least as large as the loop."
3. "At fixed places, replacing the pairs' own C by G R moves their answer by .08 to 3.3 times the loop in these eight cells, by the loop or more in two. This does not measure the D that 2.2 leaves out."
4. The table and counts stand. Replace ".5 to 5 times" and "both are near" (findings 1, 2).
5. "What 2.2 lacks here is D's part and whatever on paths is not a change of one line; this test can't part them at k². With loss alike D is zero at this order, and 2.2 is then nearer than pairs in 5 of 12 cells (5 of 8 for trios 1-4), not settled in all."

ONE SENTENCE SAFE TO PASS ON
"On paper, at the first order beyond pairs with no shear and given energies, version 2.2 does not generally make up what pairs lack: with loss k² it is no nearer in six of eight test cells, with other losses it varies by cell, and nothing follows for real strength, shear, walls or any flow."

MAY NOT CLAIM: how much of the loop is carrying; that the shortcut's size is known on paths; that paths are wrong or right; "lacks whole where the loop is large" beyond those two cells; other ways of following; any number into a form.

SECOND HAND (opened only after my ruling was written down): paths_first_order.md "Numbers" and logs/paths_compare.log.txt on origin/claude/v4-mean-and-swirls give K' along P = -.409, -.129, -.641, -.205, -.069, -.024, -.114, -.038, as here. It changes nothing above. Its "exact" for trio 3 U1 (.853) is at radius 4, unsettled, as it says.

NOT CHECKED: L by a program of my own; K at n=12 by my program for loss k²; the plan's check A (settle.cpp) and B, C, D runs; numerical test of D=0; the cap; real strength; Kaneda's published equations; verify_logs.py (does not cover these logs). No closed file opened; nothing written in the repository.
PROGRAMS (scratchpad /tmp/claude-0/s/982888984227/scratchpad/): ingvild_own.py (run where paths.log.txt is: n radius trio,U,loss ...), ingvild_settle.py (run from the v9 folder, with ingvild_own.py beside it), ingvild_fair.py and ingvild_shortcut.py (argument: paths.log.txt).
