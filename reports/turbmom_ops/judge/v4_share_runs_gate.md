JUDGE REPORT  mode=GATE  item=v4 share runs  commit=3f0970f9e1629fea24f373a8276723d6b4b791c7
VERDICT: NOT TESTABLE (the runs may not start yet)
The launch script starts no run at all, and several words misread outcomes that can occur.
Paths are under reports/turbmom_ops/push/v4-mean-and-swirls/.

MUST CHANGE BEFORE THE START
1. [decides] programs/run_share.sh:7 starts nothing. `echo "... $1 $r"` leaves a trailing blank when r is empty, and `xargs -L 1` then joins the next line on. A dry run of the same pipeline (launch replaced by echo) gave 3 calls of 82, 22 and 74 words instead of 30 runs; share_run.py would reject each. The script would still print SHARE DONE.
2. [decides] share_read.py:25, NOTHING TO GAIN is tested first and looks only at "all". Made-up all .04, share .40 gives "NOTHING TO GAIN ... this flow can't tell" (d = -0.76). Sharing made it ten times worse.
3. [decides] share_read.py:49-52, the dials report MOVES when nothing moves. g = |all| - |share| on net B can be zero or negative, and then |x| - g exceeds the bar by itself. All .10, share .30, border and box moving .002 +- .004: both MOVES. The same for all .01, share .05. The page says "One MOVES: it stops, whatever 1 says" and calls it a hidden dial. The committed share_cases log already shows MOVES under NOTHING TO GAIN, unasserted.
4. [decides] Word 1 names sharing as the cause, but "all" and "share" also differ in the signs, and the control "own" never enters word 1. Made-up own = share = .05, all = .40 (sharing does nothing) prints GAIN, "sharing at least halves the miss", "the combination goes on". NO GAIN names "the assumption that broke: the pairs' miss sits in how streaks are treated", which this comparison cannot isolate either. share_lines.md itself says a gain does not say "which change did it".
5. [decides] NO GAIN means only "not halved". All .40, share .22 (45% less miss, 23 times its bar) prints NO GAIN, "the combination stops here", with the streak assumption declared broken. The numbers say the opposite of that sentence.
6. [decides] An unfinished run is read as a dead one (share_read.py:8, t[-1] < 599 returns None, the same as death). One share16 run stopped at t=500 prints SHARE DIES; one unfinished true run prints "the flow itself dies: NOT RUN". The "stopped at 10" core hours is in no script, and the cap is likely to be hit (finding 7). Research rule 7 keeps "not run" and "unconverged" apart.
7. [limits, goes with 6] Cost. The committed timing table gives 7.8 core h (600 units x s/unit x runs), against "about 8.3". The pilot, run four at a time, took 0.17 (M 1) and 0.38-0.42 (M 4) s/unit against 0.13 and 0.28 in the table. That is 1.3-1.5 times slower, so about 10-11 core h. Several true-flow runs are near the end of the queue.
8. [decides, a fork] "What we do" is missing for ROLLS HOLD, STARVED, LOST and NO DECISION, for dial STANDS and NO DECISION, for UNCONVERGED and for ALL DIES (which the page does not list). For GAIN with ROLLS STARVED, reader A goes on ("goes on, with 2 and 3") and reader B stops.

THE CLAIMS
1. Signs and solver: the code matches the arm table. copies.c is used unchanged, with only the sign array and set_a differing. The exchange pays 0 to 5e-17 of its size in all three arms, M 4 and 8, all three nets (my run). [minor] "With all copies alike streaks and rolls feel exactly the flow's push, in every arm" is false for "all" (relative error 2 to 3) and was never checked there; share.py checks only share and own. Exact for share and own.
2. Words: they can come out, but not with the stated meaning (findings 2-6, 8).
3. "own" holds: its sign table differs from share's only in trios where a k_x = 0 wave receives; the wave signs are identical (same draws). The initial k_x = 0 parts differ, which is part of sharing.
4. Numerics: tolerable for a screen word, with the limits below.
6. Resume: bit-identical in my made-up short run (A share, M 2, seed 99, 30 units, stopped at 10). No committed file shows it, and CLAUDE.md asks for that before a long run. [limits]
7. Guard: share_run.py wraps every run; pilot guard lines say "clear" at Re_tau 90; no row touched. [minor] The timing loop in `share.py checks` marches the flow without the guard.

OUTCOMES THE WORDS CAN MISREAD (advice unless listed above)
9. [limits] Flow rate alone decides. |miss| lets an overshoot of under half count as GAIN, and errors in streaks, rolls and waves can cancel in the flow rate. Those are printed (waves too), not judged.
10. [limits] Several living states: one start dying removes the whole arm; two starts in different states widen the bar toward NO DECISION. walls-by-copies/page.md reports deaths after t=300 on nets of this size, so 600 does not settle "lives".
11. [limits] Box dial carries the change of net (declared). The border arm also gets a different sign draw from share8, because shared trios are skipped before drawing (share.py signs()). Dials are read at M 8 only and are outside the UNCONVERGED test.

BARS AND NUMERICS
12. [limits] The pilot log reproduces, but its bars come from one start, M 4, t 150-300 (three blocks of 50), with no start or sign spread. "The words will turn on the marks, not on noise" is not shown.
13. [minor] The bar of d treats the two misses as independent although both use the same true run: too wide when they have the same sign, too narrow when opposite.
14. [limits] Step .01 is never halved for these runs, and the wave set is never refined. M 16 and 24 motions are compared by word only.
15. [minor] "HOLD if above .5 less its bar" can be read as v > .5 - bar; the code does v - bar > .5. share_read's --from and --block in its usage line are ignored.

FREEZE AND SCOPE
Marks .05 and .5, t 150/600 and the blocks are declared choices; I found no committed value that fixes them. No held-out flow; screen-grade; no constant enters a rule. That nobody looked at the pilot values cannot be verified from the repository.

WHAT THE RESULT MAY CLAIM (once 1-8 are dealt with): on these small nets at Re_tau 90, whether the flow rate of the "share" process is nearer to the same net's flow than that of "all", and whether rolls live in "share" and "own".
WHAT IT MAY NOT CLAIM: that sharing caused a gain or its absence (from word 1); anything on the fluid, other speeds or a wall law; a hidden dial from the box alone; that the combination is the equation.

RAN: share_cases.py, share.py checks and share_read.py --pilot directly from the worktree (no bytecode written, build in my directory), not through tools/verify_logs.py; outputs match the committed logs apart from timings. Also made-up data through share_read.py, the pay and sign-table probes, the dry run of the launcher, and the resume test. git status of the worktree stayed clean. None of the planned runs was started. From the pilot files I read only bars, run times and guard lines with numbers blanked.
NOT CHECKED: the C solver beyond what walls-by-copies' checks and mine cover; shared_streaks.md's argument (judged separately); the effect of step or waves; the closed files.
