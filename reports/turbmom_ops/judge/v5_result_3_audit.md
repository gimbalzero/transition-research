JUDGE REPORT  mode=AUDIT  item=v5 result 3  commit=15df0ffc695d9993fb21c5540c794b0752d31354  (Ingunn)

VERDICT: UPHELD WITH LIMITS
The numbers reproduce, the program does what lines_3 (second version) says, and the word follows the fixed lines. The stated errors of the ratio and of L - Lr are wrong (about twice too large), and several sentences after the word go further than one flow and one total stress carry.

WHAT I RAN (ingunn_out/; no wall flow; about 2 core hours, at most 4 cores)
- det.py + harness.c: committed C right-hand side against my numpy version with the same permutations, and the routing read off the input files and compared with the text. I, L, Lr, T at 20, 50, 94 waves, 2 seeds each: largest difference 2.5e-7 (single precision), exchange sum <1e-17. Stranger is the largest (smallest for Lr) wave, ties fit one order, the third leg is taken when it occurs twice, one table per wave (L, Lr) or per trio and wave (T), conjugate and answer go to the right copies. Couplings are build.py's (not redone).
- repro.py: the committed C, first batch of five runs: identical to the logs to all digits. check1 at T=2000: identical to the committed log.
- mine.c, mk.py, run.py: own march (Heun, own generator, own orders and permutations), T=1000-1500:
  waves      I           L           Lr          T           L/T
  20       -.002       .069        .066        .079       .87 (.05)
  50       +.002       .048        .039        .052       .91 (.04)
  94       +.003       .061        .048        .066       .92 (.03)
  Errors on r .002-.004; 3 runs per form, 6 for I, L, T at 94.
- theirs_new.py: their T at 94 waves, four new seeds, T=800: r_T .070 (.004).

CHECKED AND FOUND RIGHT
- Stirring is independent in each copy, with variance q h per swirl per step, split into half kicks before and after RK4. Identity runs give the exact stress (theirs +.0006 (.0019) at 20 waves; mine -.002 to +.003 at 20, 50, 94).
- Time step .02; halving it at 20 waves moves r by -.0018 and -.0014 (.0029). Burn 100 against correlation times near 1.
- r = form/exact - 1 and its single errors are right: scatter of 4 runs, with 32 batches as a floor, combined with the exact side's error. Seeds shared between forms do not matter: the forms draw different numbers of permutations first, so the noise streams are offset, and shared noise would only tighten a difference.
- The reader's word rule is the frozen table, in order. The .8 side is robust: the ratio is at least .87 at all three sizes, and energy gives .87 at 94.

FINDINGS (most serious first)
1. [limits] The ratio's error is .020, not .04, and the line is passed by 3.3 errors, not 1.6 (result_3.md:18; page.md lab book). r_L and r_T divide by the same exact stress, whose error (.0021 of the .0023 on each r) largely cancels in the ratio. Treating them as independent gives .043, which is evidently what was done. stats.py from the committed logs: ratio .867 (.020); |r_L| - .8|r_T| = .0048 (.0015). "A gain of one fifth or more is unlikely but not excluded" is therefore understated. The word is unaffected: the line used central values.
2. [limits] The same slip in L - Lr: .0148 (.0017), not (.003) (result_3.md:19). Again the direction is unchanged. At 20 and 50 waves L - Lr is .003 (.0026) and .0034 (.0022), not distinguishable.
3. [limits] "The choice of stranger is a dial" (page.md, note of 21:30) and "so the choice of stranger matters" are not permitted. lines_3 says no word says anything about the stranger and |r_L - r_Lr| gets no word, because Lr also leaves more rings whole. result_3's "The order matters" is right. The first version's "dial" threshold (.0355) would not have been met either.
4. [limits] "An exact trio isn't what the pair closure lacks", "what is lacking lies in rings of trios" and "the gain seen there belonged to nets with few trios" rest on one integrated number (total stress; pairs' energy and per-trio quantities are not compared), in one flow at one gradient. The six-swirl nets differ from this flow in more than the number of trios (measure = energy handed per trio, no gradient, strength), so the last of the three is not established. The title "With many weak trios" is wider than the lines' own label, "only for this flow at 94 waves". "Weak" was not measured.
5. [limits] Check 2 ("T misses six-swirl net 5 by .100") was not run with the wave program. waves.py cannot do those nets; .100 is the figure lines_3 quoted beforehand from orthogonal blends. A permutation run does exist, linked_Q.log.txt (program linked.c): .099 on the current reference, so the line .05 is met. result_3 does not name it. It says nothing about waves.c.
6. [limits] The checks cannot catch a wrong but energy-keeping routing. Check 1 uses 9 ring-free trios, where any such routing is exact, inert tables included. At 94 waves there are only the exchange sum, the balance, copies 32 against 64 (L only) and the error size. Wrong stranger or wrong sharing would pass all of them. My comparison above closes this for the committed program; the listed checks do not. "Six checks passed" means passed, not "program shown right".
7. [limits] T at 94 waves: mine .066 (.0025), committed .072 (.0023). The exact-side error is common, so this is about 3 run-only errors. Their program with new seeds gives .070 (.004). I read it as sampling or my scheme, not resolved. It does not touch the word (my ratio is further above .8). It puts claim 2 at its edge: T - pairs is +.001 (committed) or -.005 (mine).
8. [minor] Not as frozen and not said: lines_3 "Cells" asks for two tie orders with two table draws each. The program makes four orders with one draw each (waves.py setup, rng(91000+seed)). Harmless.
9. [minor] Order of pushes: lines_3 second version 61809b2 (19:43); program, run script, reader and check-1 log bd453ee (20:03, "test running"); runs and result 0887b26 (21:25); wording 15df0ff. Lines, programs, waves_all.sh and reader did not change after they were pushed. Whether any run output existed at 20:03 git cannot show. All errors are far under the .005 line, so run lengths could not be used to steer the word.
10. [minor] Check 1's run length (2000) is in no committed file (found by trial). The 5.4 core hours have no committed record. "Within 1e-8" is 2.5e-8 in check 1 (line 1e-6). For a blown-up run the exchange column reads 0 (NaN never exceeds the running maximum), and the reader would print "open" where lines_3 says the second word. Neither happened in production.
11. [minor] The twin row has no errors; at 20 waves it is .034 (.012).
12. [minor] Logs are .log.txt, so tools/verify_logs.py does not replay them: the result stays PROVISIONAL. Baseline is the pair closure only (no benchmark row, so none other applies).

THE POSSIBLE REASON (T against the sign-scrambled flow)
Right as a difference between the two constructions, untested as the cause. In the scrambled flow every term using each trio's sign an even number of times survives, a ring walked twice included. In T the copies must come back to where they started, which after two turns round a random lift has a chance of order 1/N only. But that class is wider than "a ring that passes each trio twice", and nothing run here shows that it accounts for the .015-.045 between T and the twin. "Cancels" should be read as "the sign drops out". Keep "not tested".

SAFE WORDING
1. "In model flow S at 94 waves, linking with the largest wave as stranger has |r| .062 against .072 for whole trios: ratio .87 (.02), above the fixed .8 by about three errors. By the lines: linking adds nothing worth having here. It is a real gain of about an eighth, below what was asked."
2. "Whole trios alone give the pair closure's total stress to within about .005 at 20, 50 and 94 waves, in this flow. Energy and single trios were not compared."
3. "Reversing the order of waves lowers r at 94 waves by .015 (.002); not distinguishable at 20 and 50. It changes both who is stranger and how many rings stay whole, so no word on the stranger."
4. "The six listed checks passed; the second was made with the small-net program. They cannot by themselves detect a wrong routing; an independent comparison of the right-hand side finds the routing as written."
5. "In this flow's total stress, opening rings while keeping each trio exact reproduces the pairs' miss; the linked form, which leaves a minority of short rings whole, keeps .85-.90 of it." ("Minority" is the gate judge's unweighted count, not measured in this run.)

WHAT THE RESULT MAY CLAIM
SCREEN, one hand plus this audit's march: the four r values per size as tabled; the word for L at 94 waves, this flow; L, Lr, T all within a factor 1.5 of each other and none near zero.

WHAT IT MAY NOT CLAIM
That the largest (or any) wave is the right stranger; that linking is useless with many trios in general or with strong trios; that exact trios are never what pairs lack; which rings, or that rings are the only thing left; anything about walls, ranges of size, another gradient, a usable closure or a benchmark row.

NOT CHECKED
build.py's couplings and the exact reference (audited earlier, not redone); pairs and twin values beyond their committed logs; time step and N=128 at 94 waves; T at N other than 64 at 94 waves; rerun of linked_Q; the gate judge's ring count; full reruns of the committed production runs (first batches only). No closed file opened. My det.py wrote input files to /tmp/waves_*_{1,2}_00.in through waves.py's own setup; I removed those names. Worktree left clean.
