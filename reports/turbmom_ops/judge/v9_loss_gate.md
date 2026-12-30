JUDGE REPORT  mode=GATE  item="v9 what the loss does in 2.2, plan"  commit=86d86504c23e41198c967f8dc99553d3eadb63e7  (Solbjorg)

VERDICT: PASS WITH CHANGES (changes 1 to 7; none needs another gate)
D is right and the lines can be implemented, but the word turns on two choices (the equal loss, the slot D is put in), most of what it is made of is already fixed by committed data, and the meanings say more than the subtraction shows.

FINDINGS (most serious first)

1. [decides what may be claimed] The equal loss carries the word. For a loss c alike for all, every first-order-beyond-pairs vector goes exactly as c^-3 and P as c^-1 (dimensions; checked on four free trios, |M0(c) - c^-3 M0(1)|/|M0| <= 3e-12, solbjorg_forks.py). So R = M1 - M0(1)/c^3. Large c: R tends to M1, the whole miss. Small c: R is nearly -M0, D/R tends to 0 and "the trio's product" is forced. Free trio C (1,1,0; 1,1,2), own spectrum, n=2, radius 3:
      c = mean/2: |M0|/P 1.075, R/P 1.013, D/R .03 -> trio's product
      c = mean:   |M0|/P .134,  R/P .082,  D/R .35 -> both
      c = 2 mean: |M0|/P .017,  R/P .061,  D/R .46 -> both
   "The one that leaves P alone" (section 2) is a tidy convention, not physics: it also gives every partner and bent piece of the crowd the trio's mean loss, so M0 is the miss of a different crowd. The page owns the choice (sections 2, 6) but not that the word can follow from it.

2. [decides what may be claimed; SEEN is wrong] Section 5 calls the loss-alike numbers seen "other size than here". By the c^-3 law the size is no difference: paths.log.txt holds the "loss one n 8 cut 5" rows for all eight cells (and the loss k2 rows), so M1, M0, the loss part R and the "no loss part" test are already fixed by committed data. Only D is new. I did NOT do that rescaling for trios 1-4.

3. [decides what may be claimed] Where D goes is a fork, and large. 2.2's trio form T = G x G x G sigma(R) has no C slot. The pair form has, per term, one answer and two two-time averages; the plan puts D into the two averages. Putting C/R into all three memories of the trio product is the other reading of "the trio's memory". The two agree at C = G R and differ at first order in D. On the four free trios the difference is 8 to 31 times the plan's D-part (D-part/P in trio A: .005,-.007,.003 against .032,-.220,.188). The plan's placement is the natural one if exact = pair form with exact G and C, plus the rest (answers and averages are then distinct objects); that argument is sound for fixed places and is not made for paths. "The same place where 2.2 puts G R" does not choose between them.

4. [decides wording of section 5] The word compares D with M1 - M0, never with 2.2's miss. Made-up log, D cancels the whole miss at loss k2 (M1 = D, M0 = -3D): the reader prints "the trio's product breaks" beside "with D put in: miss 0.0000" (solbjorg_madeup.py case 1). With the .1 threshold a word may also be about a tenth of the miss. So "the fault is a missing piece of two-time average" and "the trio's product" do not follow. What is left after D is a difference of the rest between two different crowds. It is not shown to be "forgetting", or that "the loss acts on pieces bent within the trio", or (for C = G R) "one swirl at a time". None of these is computed.

5. [limits (a)] "Two places only / everything else is a swirl of the trio meeting another swirl of the same trio through others" is not shown. kprime.md lists what the form leaves out as D AND foursomes at the start; the earlier audit (v9_paths_audit.md, finding 7) said the remainder also holds vertex-like terms from viscosity read along paths and the foursomes. The product form is at least two statements (average answers multiplied, with no joint answer; Gaussian source at the earlier time, no fourth cumulant), and the subtraction cannot part them. The decomposition "miss = D-part + the rest" is exact only because the rest is defined as what remains.

6. [decides testability of "settled"] No radius test. The earlier lines had radius 5 against 6; these have only n 6/8 and steps 480/960. The audit of the last result (finding 3) found the loss-alike crowd, which is M0, unsettled by radius in three cells (1 U2, 2 U2, 4 U2: 3.8 to 12.5% of |L|). The radius is a numerical limit (rule 7).

7. [limits (a), the check] The draws measure only <u_k(t) on its path, u_k(0)*>, a two-time average. No answer to a nudge is measured. So "The answers G themselves are not a third place, by draws" is too strong: the draws test the SUM G R + D. With loss alike B = 0, so only the pressure-loss part of G is tested there; the scattered parts S and Z are tested only together with D. The claim about G is still sound, on next-form's judged derivation (answer exact at second order).
   What does hold: D's formula and sign. loss_split.py.txt check reproduces loss_check.log.txt digit for digit. My runs of pathdraws.cpp.txt (.025 300000 7 1) agree with G R + D in all 12 values within 1.8 standard errors, and without D miss widely. Loss alike at the finer step (.025 300000 8 0), which the log does not have: all 12 within 2.3, so the 3.0 error at step .05 goes.

8. [limits (c), reader] (a) A NaN in the 960-step run alone is read as SETTLED (Python max drops it) and the words are printed, "moves nan%" beside them (case 2). (b) The key leaves out the radius and repeats are not flagged: a radius-6 line silently replaces the radius-5 one (case 4). (c) With loss k^(2/3) run on one grid, moves are 0 by construction and the reader prints an "ALL k23: C = G R breaks" verdict, although the page says no verdict (case 5). (d) Page "six or more with one word: that assumption breaks" includes "both"; the reader says "not one line" (case 3). The page's reading needs the reader's.
   The three words cannot overlap (|d|, |rest| < |R|/3 together is impossible), and they cover everything.

9. [minor] "P is the same to the last digit": the two crowds use different time grids; on free trio 5, U1, P0 and P differ by 2e-5, and B0 is 1e-7 where it should be 0. Harmless.
10. [minor] loss_check.log.txt's header gives no thread count; the draws depend on it, so the log is not reproducible bit for bit. verify_logs.py does not take these files.
11. [minor] "3% of the change of G R at k = 1" is 2 to 8% in the log.

RULINGS
(a) D: formula, sign, start average S/(n_k+n_q+n_m) and the omissions are right (by the replayed draws and by next-form's judged step). "Exact transfer differs in two places": only as a definition; see 5. The product is not one assumption. The check shows G R + D, not G alone (7). D in the two C lines: defensible, not forced (3).
(b) The split is numerically well defined (c = mean of three), but not the only fair one, and another c changes the word (1).
(c) Lines and thresholds: no gap or overlap; settled test incomplete (6); reader faults (8).
(d) Yes, section 5 goes beyond what is computed (4, 5).
(e) PASS WITH CHANGES.

CHANGES
1. Section 4/5: every word is stated as being about the loss part at c = the trio's mean loss, with D in the C lines. Drop "that assumption breaks" and the mechanisms in section 5 ("the fault is...", "one swirl at a time", "three swirls don't forget...", "bent within the trio"). The rest after D is called everything else (joint answer, fourth cumulant at the start, terms of path reading), with none named as the cause.
2. Section 5 "Seen": say that M0 goes as c^-3, so M1, M0 and R of all eight cells are already fixed by committed rows of paths.log.txt at n = 8; only D is new.
3. Say that the word can depend on c, and give beside it (no verdict) each cell's word at half and twice the mean, which needs no run.
4. Give the reason for D in the C lines or call it unforced, and report beside it the D-part with C/R in all three memories.
5. "Settled" also needs radius 5 against 6 at n = 8, both crowds and D, at the same 3%; the reader keys on the radius. A cell not run at both is not settled.
6. Reader: any non-finite value makes the cell not settled; repeated lines are flagged; no word or ALL verdict for a loss run on one grid; page says six "both" is "not one line".
7. Section 1: "two places" becomes what is shown (D, and all the rest by subtraction, foursomes at the start included); the draws check G R + D, and G alone rests on next-form. Correct "to the last digit".

WHAT THE RESULT MAY CLAIM: for trios 1-4, U1 and U2, given energies, no shear, loss k2, first order beyond pairs: how large the transfer change from D (put in the C lines) is beside 2.2's miss and beside the miss's difference from a crowd with all losses at the trio's mean; and whether 2.2 with D put in comes nearer.
WHAT IT MAY NOT CLAIM: that an assumption of 2.2 has been identified as the cause; anything about forgetting, bent pieces or one swirl at a time; that "the loss part" belongs to the flow independently of c; that D's size is independent of where it is put; anything about real strength, shear, walls, or the published theory; any number into a form.
NOT CHECKED: D, or the miss at the matched equal loss, for trios 1-4 with U1 or U2 (forbidden, not computed by any route, rescaling included); radius or grid convergence of D (free runs were n=2, radius 3, 480 steps: screen-grade, they show forks and nothing about the outcome); exact-run findings of versions 3 and 2.2 (not opened); the 1.5 core-hour estimate with the added radius runs; D's formula on a shear flow. No closed file opened; nothing written in the repository (git status clean). My pathdraws runs used 3 threads; no other processes left running.

PROGRAMS (beside this file): solbjorg_forks.py (run from the v9 folder: n radius steps, here 2 3 480), solbjorg_madeup.py (args: v9 folder, work folder).
