JUDGE REPORT  mode=GATE  item="v4 where runs"  commit=52fe25b176ec34a48d90d88bfbdf47251a769cdc
(Judge: Asgerd)

VERDICT: NOT TESTABLE
The launcher's cap does not stop the solvers, and a restart over the survivors silently double-writes runs that the reader then accepts; besides, one step says more than word 1 measures and trap (1) is numerically false.

FINDINGS (most serious first)

1. [decides] Launcher: cap and resume are broken (where.py:45, :48-60). At the cap, p.terminate() kills the Python child only; its solver `ex` (started by subprocess.run) lives on. The same holds if the launcher alone dies. A restart then starts a second `ex` on the same .out and .state.
   Ran: a scratch copy with own seeds (+9e7), times 400, MYCAP=8, two flow jobs. After "WHERE STOPPED AT THE CAP, 2 left" both `ex` processes were still alive and writing. Restarted while they lived: "0 failed", and each .out and .npz held 13 batches where 8 were wanted. No message; where_read.py does not count batches.
   So the 8 h stop does not stop the work, `used` also misses the orphans' time, and "resume without double counting" is false. A clean resume of `ex` alone (killed, rerun) was bit-identical in my test, but no resume test is committed and tools/run_resumable.sh is not used.
   Also: a failed flow job does not hold back the arm jobs, which would read a short flow .out (read from the code, not run).

2. [decides] Step "stop the split by streaks" outruns word 1 (where_lines.md, outcome table; where_read.py:37). Word 1 tests only sufficiency: D(others), "streak trios exact". It says nothing on whether the streak trios' signs are needed.
   By the page's own split, D(streak) = streak-alone + both. In the committed made-up case "streaks special, not enough alone" (streak .9, others .98), scrambling only the 14% streak trios removes 90% of the gap, "both" = .88, and the step is "STOP THE SPLIT" 17 of 20 (logs/where_cases.log.txt). The author's own guess (streak .45, others .98) puts .43 of the gap in mixed rings that hold streak trios.
   The opening question "Do the trios with a streak hold it?" is not answered by this word.
   The printed DO line says "keeping streak trios exact gives nothing back". The word DOESN'T RESTORE is "surely over .8", i.e. under a fifth back. "Nothing" is not measured. Page and reader also differ here: the page names no "contradictory" or "not in all three cells" outcome; the reader has both.

3. [limits; must be corrected in the file] Claim 1: the split is right, trap (1) is not.
   Split: I re-derived it. With independent fair signs, D(A) = minus the sum of f_O over O meeting A, and the three formulas follow by inclusion-exclusion. The even-wave rule follows from flipping one wave's sign (linear term diagonal in waves, noise symmetric, stress diagonal in waves), given one steady state per sign choice. It holds for any f, so also for ln stress, which is what the reader uses.
   Trap (1), "for n = 4 ANY 14% would touch 45% of the rings", is false. A class made of whole waves' trios is clustered. I enumerated all 1116 four-trio rings of the size-20 net (no two-trio rings), with classes from my own flow run: rings touched are streak .29, hub .19-.31 over the 8 draws (mean .25), near .15, far .73, random .40-.51. Only the random classes come near .45.
   Trap (2), "nearly every ring holds both": 68% for a median split by size ratio.
   The need for a control survives; the numbers and the word "any" do not.

4. [limits] Word 1's "RESTORES" was close to ruled out by structure, and the page does not say so. Streak-alone is carried only by rings made wholly of streak trios: 17 of 1116 four-trio rings (1.5%). RESTORES needs those to hold over half the gap, some 30 times their count share (unweighted count, four-trio rings only). No trio holds two streak waves. "Others near 1" is what counting alone suggests, so DOESN'T RESTORE is weak news and must not be read as "streaks don't matter".

5. [limits] Far against near is confounded with ring reach (.73 against .15 of four-trio rings, one draw). A "far MORE" would not show that size ratio matters. It is report-only.

6. [limits] Hub is a reasonable control but not a complete one. Ran with flow averages: strength .128-.158 (size 20) and .085-.093 (size 40) against streak .143 and .092, so up to about 11% off (the page says "a few per cent"); 98-124 trios against 110; 4-5 whole waves against 4; 5-14% of hub strength is streak trios (declared); rings touched .25 mean against .29. Two things are not matched:
   (a) rings wholly inside the class: streak .0152, hub .0018-.011 (mean .0045), about a third;
   (b) the hub waves' own energy, stress or lifetime. In my short size-20 flow the 4 streak waves carry 9% of the stress against 4% of the wave count; "strength" matches the trios' push only.
   So MORE can mean these waves' stress share or lattice geometry (all collinear), not "streak" as such. No third quantity is needed to compute word 2, but it may not be read further than "these 4 (6) waves' trios against a random set's".

7. [limits] "The gap looks spread evenly" (page, outcome table) does not follow from NO DIFFERENCE SEEN in streak against hub: one comparison, and a non-detection. With the committed per-draw scatter (.0054 in ln at size 20) the bar is about .09-.12 of the gap. My Monte Carlo of the reader's bars: a true streak-hub difference of .10 of the gap gives MORE with chance .64 (U20), .42 (S20), .36 (U40), and in all three .10.

8. [limits] Chances of word 1 (same Monte Carlo, scatter .0054, both families treated as independent): RESTORES .84 at others .35, 1.00 at .2; DOESN'T RESTORE .92 at .98, .34 at .90, .04 at .85. So inside the author's own guess range (.85-1.05) its lower part ends "report only". Every word can come out. The "3 in 20" holds only at .98.
   S and U are not independent looks at the signs: at size 20 they share trios, sign draws (rng [11, draw]) and nearly the same classes (rng [7, draw, arm]).

9. [limits] Cost and cap. Timed here: about 1500 steps/s alone and 1200 four at once (size 20), 366-374 (size 40). That gives about 6.5 core hours plus start-up and moments, so 7.3 is plausible. The cap of 8 leaves 10-20%. Size-40 runs come last, and any missing run voids every word, size-20 word 1 included ("a run missing ... report only").

10. [minor] The checks and printed shares mix measures: D is ln(arm/flow), the committed .0756, .0566 and .0631 are ratio minus 1 (ln: .0729, .0551, .0612). The gap check is offset by about .5 of its own error (no realistic false failure); the size-40 shares are 3% low and carry no error from .0631.

11. [minor] Record. "7.3 core hours at the speed timed here" has no committed timing. "No stress of any part-scrambled run has been seen" cannot be checked; I found no committed part-scrambled result in what I searched. A RESTORES can also come from an overshoot (D(others) far below 0), which the words do not separate. The logs are .log.txt, outside verify_logs.py. During the flow runs only two cores work (arms wait for the size-40 flows).

CHECKED AND FOUND RIGHT
- build.py, mw.py, ex.c are byte-identical to many-waves programs/build.py.txt, run/mw.py.txt, run/ex.c.txt (run/ex.c differs from programs/ex.c, as expected).
- where_checks.log.txt and where_cases.log.txt reproduce exactly (run from a copy).
- Arms match the table: classes, others = complement of streak, sizes, draws, times, 206 jobs. One sign per trio and draw, the same in every arm. Noise seeds are distinct across jobs; the half-1/half-2 seeds differ by 1, so their lane states share words but are not equal streams (by reading ex.c, not tested statistically).
- Reader: thresholds .5 and .8, the paired Student bar, flow error scaled by 1 minus the threshold, cancelling in word 2, all as the page says, except finding 2.

WHAT THE RESULT MAY CLAIM (if run after repair)
Screen-grade: for this given-shear, free-slip net with wave numbers 1-2, how much of the flow-twin difference remains when the trios with an x-constant wave keep true signs; and whether scrambling them does more than scrambling one random set of other waves' trios of like push strength.
WHAT IT MAY NOT CLAIM
That streak trios do not matter; that the gap is spread evenly; anything from far against near about size ratio; anything on walls, wall streaks, an answering mean, wide ranges, rings individually, or a closure; a cause; a number for a rule.

NOT CHECKED
None of the 206 runs was started (my solver tests used own seeds and short times). No run of where_read.py on real output. Balance check's false-failure chance (committed twin balances are below .06%, far under 1%). Time-step convergence. Rings of more than four trios. The size-40 ring counts. Files on the closed list were not opened. verify_logs.py was not used (these logs are outside it).

My scripts are removed; only this report remains in /tmp/claude-0/s/810303293529/scratchpad/asgerd. No process of mine is left running; the worktree is clean.
