JUDGE REPORT  mode=AUDIT  item=v9 pace of cuts  commit=1b3e2fe
VERDICT: NOT UPHELD as written (the stop at strong exchange stands; "doesn't climb with waves", "W is slowest" and "the enemy is exchange, not the count of waves" do not).
The program is right and reproduces, but the write-up reports one of two verdict rows that apply and states more about waves and about W than its own numbers carry.

CHECKS THAT PASSED
- Reruns match pace.log.txt (net A R=32 to M=10; n=5 R=8 to M=8). `bridge.py.txt read` reproduces bridge.log.txt exactly.
- My own D, P, W (generator applied to monomials, re-expanded in He(Theta), least squares by lstsq/SVD, not the program's ladder operators or normal equations) agree to 1e-13: net A R=32, Theta .6F and 1F, M=2..8; n=3 R=8 seed 9, 1F. D is Gerlind's E (equal-energy drop).
- My own truth (implicit midpoint, other seed): A R=32 [1.166 1.924 1.684 1.268] vs [1.169 1.930 1.687 1.269]; n=6 R=8 seed 9 within 1.2% (noise); n=3 R=8 seed 10 agrees.

FINDINGS (most serious first)
1. [decides] Two verdict rows apply at once; only one is reported. pace_lines.md row 2: "for every method M5 rises by 3 or more from n = 3 to 6 at R = 8, or isn't reached". In pace.log.txt, n=6 R=8, both draws: D None, P None, W None. As run, row 2 fires ("size grows exponentially with waves ... these cuts stop") beside row 3. pace.md says that "isn't shown for D" without saying its own row fired. It fired only because n=6 was run to M=8, as the lines set.
   I ran D further (program's law(), n=6, R=8, Theta=1F, dense solve): miss at M=9, 10 = 3.2, 3.04% (seed 9) and 4.53, 3.21% (seed 10); with M=8 at 5.18, 5.74, M5 = 9 for both. So row 2 would not fire for D, but this is beyond the pre-registered run.
2. [decides] Claim 2. With that, D at R=8 on the ruler the lines say counts is 7,10,8,9 and 7,9,7,9. Rise n=3 to 6 = 2 in both draws. The lines' flat test is "rises by at most 1 ... at both R": met at R=2 (5 to 6), NOT met at R=8. Neither flat nor exponential: the lines' own "can't tell" territory (n=7, 8 not run).
3. [decides] Selective row, pace.md "On the better ruler at R = 8, first draw: n = 4, 5, 6: 7, 5, 6". The n=3 value, 4, is left out. The full row is 4,7,5,6 (+2). Second draw, not shown: 3,7,5,6 (+3, the exponential threshold). With n=3 the sentence reads the other way.
4. [decides] Claim 4, "W is slowest", is false at strong exchange. Worst miss at M=14 (D / P / W, Theta .6F):
   A R=32: 11.4 / 13.1 / 19 (1F: 22.4 / 87.7 / 24.4, W beats P)
   B R=32: 73.5 / 97.3 / 41.4.  C R=32: 92.4 / 123 / 43.6
   A R=128: 22.3 / 24.5 / 16.9.  B R=128: 116 / 136 / 34.5
   At M=8, A R=32, W (22, 25) also beats D (27, 43), the very cells in the page's table, from which the W column is missing. W is slowest at weak exchange and on the waves curve (R<=8). At strong exchange it mostly sits somewhat under the bare guess and creeps (A R=128: 20.3 to 16.9, guess 21).
5. [decides] Claim 5 is not supported. Waves were turned only at R=2 and 8, never at the strong exchange where the stop is (R=32, four waves only). So "exchange, not waves" was never turned apart.
6. [limits] Turned together with n on curve 2: (a) each trio's coupling is diluted as trios multiply (1, 3, 6, 10 per wave), a many-weak-couplings limit that can favour a flat curve; (b) stirring 4,1,4,1 makes odd and even n different mixes (theta* = 3, 2.5, 2.8, 2.5), and M5 zig-zags with it (7,10,8,9); (c) n=3 is one trio, with a second invariant (next_rank.md says so), so theta* is not its strong end: a special baseline. Like with like (3 to 5, 4 to 6) the change is -1 to +1: two points each.
7. [limits] "Size of the answer" does grow with waves in the log. P's distance from q is a lower bound on |h*-1|. At R=8, .6F, seed 9, its last values for n=3..6 are 0.615, 0.73, 0.756, 0.91, although larger n had FEWER rungs. M5 reads only wave energies. "A power of n" at fixed M says nothing about the M needed beyond n=6.
8. [limits] "Stops at strong exchange" means "not within 5% by M=14", a chosen line, not non-convergence. D is still falling at A R=32. Four waves at M=14 is a small solve. rungs/page.md already reports E needing 8 to 40 rungs for c=1 to 16, so claim 3 (exchange) confirms that rather than being new.
9. [limits] "Climbs with unequal stirring": nets A to B also move Theta/theta* (1.8, 3 to 3.6, 6), since Theta is tied to max F. One coupling pattern, censored M5 (mostly "none").
10. [limits] "Wrong invariants weren't what was missing": W's correct invariant count was checked by Gudny on one trio only, not on these nets. W also differs from D in objective and ruler, so invariants were not isolated.
11. [minor] M5 is not safe against non-monotone rows: n=3 R=8 seed 10 gives "P 2", faster than D's 7, but P goes back to 7.7% at M=4 and stays above 5% through M=8. "P isn't faster" survives on the data; the SUM line says otherwise.
12. [minor] "Controls met: without exchange D and P exact at M = 2" is in no committed log, and the program has no path that prints it. I ran c=0 (n=4): D, P miss 0.0; W miss 140% at M=2, 3. True.
13. [minor] P as coded removes the constant part of Lg (imposes <h>=1). The formula in gudny_candidates.md (uncentred Gram) would not be normalised. The code's reading is the sound one; the text is loose.
14. [minor] Two non-counting cells (n=4, 6, R=2, first draw) are printed in the table as numbers (8, 6). "D" also means the own-energy ladder in rungs/page.md. page.md carries "do not climb" as the headline. Lines went in 4 minutes before the results, with the program committed only with the results.

SECOND ITEM (bridge, claim 6)
- Stopped by its lines: upheld (a wave has no real answer already at net A, R=0.5).
- "Exchange alone shares energy equally": upheld (within 1%) for ONE coupling set, which A, B and C share; four waves.
- "Go to theta* about as 1/c": with limits. From R=128 to 512 (c doubled) the departures shrink by 0.46 to 0.65, not 0.5, i.e. roughly c^-0.6 to c^-1.1. At R=512 they are still up to 38% of theta*. The limit is extrapolated, not reached.
- "Fed waves overshoot theta* and return from above" (page.md line 6; next_rank.md F "waves fed by exchange"): NOT upheld. Only wave 3 does, in each of A, B, C. Waves 1 and 4, also below theta* at the start, stay below it through R=512 (A wave 1: 1.02 to 1.27, theta* 1.333).

MAY BE SAID
- On these small made-up nets, D, P and W as coded do not get every wave energy within 5% by rung 14 at R=32 (net A, either ruler).
- The rungs D needs grow with exchange.
- Up to six waves, on this diluted family at R=2 and 8, D's rung count shows no steady climb; from n=3 to 6 it rose by 1 (R=2) and 2 (R=8, the n=6 value from my run past the lines), with a zig-zag.
- P keeps its theorem and is not materially faster than D. W is slowest at weak exchange.
- The bridge in that form is stopped.

MAY NOT BE SAID
- That rungs don't climb with the number of waves, or that the cost in waves is only a power.
- That exponential growth is ruled out, or that the pre-registered row for it did not fire.
- That W is slowest in general, or that invariants are shown not to matter.
- That the enemy is exchange and not waves.
- That "fed waves" overshoot.
- Anything about larger or real nets, unequal losses, or walls.

FOR THE OWNER, IN PLAIN WORDS
The three shortcuts do fail to reach 5% when the swirls trade energy strongly, but the tests are too small and mixed to say that adding more swirls is harmless.

NOT CHECKED
Full M=14 reruns of all cells; higher M for D at R=32 (whether and where it reaches 5%); P or W at n=6 beyond M=8; n=7, 8; the bridge's series by an independent method; Gudny's invariant counts and error bound; her cited papers; novelty. No closed, sealed or scores file was opened. tools/verify_logs.py was not used (the .py.txt programs were run directly). Nothing in the worktree was written by me; my programs were in my own scratch directory, now removed.
