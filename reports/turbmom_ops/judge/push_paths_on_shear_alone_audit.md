JUDGE REPORT  mode=AUDIT  item=ada-day page.md section 7 (version 2.2 on shear alone)  commit=79d67133, added paragraph a5535f28
VERDICT: UPHELD WITH LIMITS
The closure fails on this flow, for a stronger reason than the page gives: its written equation makes impossible averages. The run-off itself isn't shown to be free of the step at net 40, and the table's sizes are too high.

| Claim | Verdict |
|---|---|
| 1. "Runs off, a miss" | upheld with limits |
| 2. Early comparison with the true flow | upheld with limits (sign yes, sizes no) |
| 3. "What should brake the streak is too weak" | upheld with limits (net exchange only, late window only) |
| 4. Negative energy | upheld; **it comes from the written equation**, not from program, step, cut past or net edge |
| 5. Run-off on small sets; which rule | survives halving the step on a closed set; no run-off on net 20. Which single rule: can't tell, but the page's first suspect isn't enough alone |
| Added paragraph (step .025) | upheld; its "still open" is now answered |

FINDINGS
1. (decides 4) **Own solver.** I typed (1), (3) to (8) anew in Python (`own.py`, correction to (7) included) on a closed set: 124 fixed labels, sides -2 to 2, nothing enters or leaves, whole past, S 1, viscosity .02, start .1. Lowest energy over the total:
   | | step | (1,-2,+-1), t = 1 | (0,0,1), t = 3 | (0,0,1), t = 4 |
   |---|---|---|---|---|
   | mine | .1 | -2.99e-3 | -2.185e-3 | -9.19e-3 |
   | mine | .05 | -2.95e-3 | not run | not run |
   | settle.cpp | .1 | -2.77e-3 | -2.177e-3 | -9.16e-3 |
   | settle.cpp | .05 | -2.90e-3 | -2.188e-3 | -9.2 to -9.3e-3 |
   | settle.cpp | .025 | -2.92e-3 | not run | not run |
   Two programs by different hands, several steps, no edge, no cut past. (The two values at .05, t = 4 are for past 3 and past 8.5.)
2. (decides 4) **Net 20, the moving net.** (0,0,1) goes below zero between t = 10 and 14 while everything else is smooth, on nets 2 and 3 at step .1. Net 2 at t = 14: -4.6e-4 (step .1), -5.8e-4 (step .2). At step .2, pasts of 5, 10 and 15 agree within 3% from t = 12 on. On net 10 (step .1, t = 30) it never happens. So sign and event are safe; size and time depend on net and step.
3. (decides 4) **Exact flow and pair closure.** The exact flow can't show it: this energy is an average of squares. The ordinary pair closure can't either, in exact arithmetic, since a real system with random couplings stands behind it.
4. (limits; overlooked record) The page calls "equation or program" open. The judged record had already said this form doesn't keep averages possible after a sudden start, and that finer steps don't cure it (`next-form/page.md`, answer 4 and section 4; `kaneda-shear/page.md`, section 1 table; section 3, shear 2: the longest streak). Not cited in section 7.
5. (limits 2, 3; not reported) The last column of the page's own log is the bound any real pair of two-time averages must obey. It is broken at every printed time in every run: -9.7e-3 of the total at t = 1, the same at steps .1, .05, .025; -.02 at t = 3; -.03 at t = 5. **So the closure's averages are impossible before the first window of the table, not only from t = 5.**
6. (limits 1) Three of five runs ran off; the other two were stopped. Net 3 went from 3.0 to 9.1 on halving the step. Net 2 has a run-off at step .1 only. The lines hold two rules, "runs off: a miss" and "over 2% change: go further, or no answer"; the page applies the first and must say so. With finding 1 the miss stands whatever the run-off is.
7. (limits 1, 5) **Run-off, small sets.** Closed set, whole past: runs off, and halving the step hardly moves it (energy at t = 6: 2.634 and 2.638; at t = 7: -2.59 and -2.29). Net 20, net 2: no run-off to t = 80 at step .2, nor to t = 25 at step .1. It comes near a steady state, energy 1.74, with (0,0,1) still impossible (-5e-4); the exact flow there has 1.17 +- .01 (my draws). Net 20, net 3, step .2 runs off by 3.4, but step .1 is smooth to 16: that one is the step's. Net 40: can't tell.
8. (limits 2) **Same quantity, start and units: yes.** The start is .1 on the same waves (program read; energies at t = 1 agree). True windows are full averages, the closure's are means of two ends. On my runs that costs at most 2% in window 2 to 3 and 1% later. Not a problem, but not listed.
9. (limits 2) **The true flow is noisier than the table lets one feel.** I wrote my own exact program and ran 2048 draws. Window 6 to 7: R11 .375 +- .009 (page .330 +- .019), R22 .0388 +- .0008 (page .0351 +- .0017), R12 -.116 +- .003 (page -.103 +- .005): the page is about 2 errors low in all three, which hang together. Closure over my draws:
   | t | net 2 R11; R22 | net 3 R11; R22 | pairs R11; R22 |
   |---|---|---|---|
   | 2 to 3 | .94; .85 | .96; .87 | .84; .77 |
   | 4 to 5 | 1.20; .97 | 1.23; 1.04 | .84; .71 |
   | 6 to 7 | 1.64; 1.29 | 1.69; 1.42 | .87; .75 |
   Errors 2 to 2.5%. So 1.87 and 1.92 are too high by about 14%; the excess is still 10 or more errors. **"The true streak peaks near 4 to 5 and falls again" isn't upheld as a clear fall:** .378, .389, .384, .375 (+- .008) in the windows ending at 4, 5, 6, 7. It is nearly level; the page's drop is largely chance between separate sets of draws.
10. (limits 3) From the page's closure values and my draws I took the net effect of the exchange on (0,0,1) between t = 4.5 and 6.5 (net 2). Net loss rate, closure against true: R11 .44 against .68; R12 .21 against .43; R22 about .01 against .15. So the net brake is too weak in all three. This can't separate "loses too little" from "is given too much". In window 2 to 3 version 2.2 is *below* the truth, like pairs; "on the other side from pairs" holds late only. And it describes a state that is already impossible.
11. (limits 2) Step agreement: true for (0,0,1) on net 2 only. Whole flow, net 2, steps .1 and .05: stress differs by 1.3% at t = 6 and 6% at t = 7, and the energy account is *worse* at the finer step (left over -.034 at t = 7, -.14 at t = 8). Net 3 has no step check after t = 2.
12. (limits 5) **Which rule** (one switch at a time; closed set, step .1, and net 20, step .2):
   - bent swirls moving linearly: still negative on both; scattered part left out: worse on both;
   - two-time average = answer times energy kept, but answers from the ordinary pair equation at places moving with the mean: **no negative energy** on the closed set (t = 8, round-off only), net 20 (t = 20) or net 40 (step .1, t = 10), and no run-off there. The two-time bound is broken all the same (to -.07).
   So the first suspect alone doesn't do it. It takes the path-read answers together with that rule. This variant is my own patch, with no second hand.
13. (minor) "In both nets and at both steps": net 3 at step .1 had run off at 3.0, so three runs, not four. "Between t = 5 and 6": two of the three are already below zero at t = 5 (-2.6e-5, -9.0e-5).
14. (limits; rule 7) Commands and data files for the true windows and for the early pair runs aren't committed, and `early.py` reads files that aren't in the repository. The table can't be replayed by `verify_logs.py`; it is screen-grade.
15. (minor; rule 11) Choices not listed: past 5 wasn't in the lines, and at t = 8 the oldest answers kept still have half their size; ends against averages; reading (0,0,1) alone; averages odd under mirroring set to zero; the gaps 2.2 itself carries (its page, 2.2). Admitting the windows were chosen after the runs is right; it stays a look.
16. No constant or line was changed after the runs. The added sentence in the lines file is marked as such.

ADDED PARAGRAPH: its numbers match the logs, and the past kept (1.5) is longer than the run (1.1). "Neither the step nor a cut past makes it" is upheld for (1,-2,+-1) at t = 1. It says nothing on (0,0,1); my runs on the closed set and net 20 do. "Still open" can go: it is the written equation.

MAY BE TOLD
"On one small periodic box on shear alone (S = 1, viscosity .02, net k^2 up to 40, sudden random start), version 2.2 fails. No settled state was reached: three runs ran off, two were stopped. Its written equation gives a negative energy to single waves, at t = 1 and later in the longest streak, which no flow can have. Two programs by different hands show this on a small closed set, and neither step, cut past nor net edge causes it. Beside it, a look and not a test: by t = 6 to 7 the longest streak has about 1.6 to 1.7 times the true energy along the stream and 1.3 to 1.4 times up and down, where the ordinary pair closure has too little. The net brake by the other waves is too weak."

MAY NOT BE TOLD
- That 2.2 is shown to run off at net 40 whatever the step, or when it does.
- 1.87 or 1.92 as the size; that the true streak clearly falls after t = 5.
- That the early comparison is a passed or failed test, or that the closure is sound before t = 5.
- That the loss, rather than the gift, is what is wrong.
- That "two-time average = answer times energy" is the cause; that the step was checked on net 3.
- Anything on walls, larger boxes, other viscosities, Kaneda's theory without shear, or every closure read on paths.

NOT CHECKED: net 40 at step .05 or .025 beyond the committed logs; the page's own true-flow and pair runs (files not committed); net 3's edge terms by my solver (the closed set has no edge); a second viscosity or start; `verify_logs.py` (nothing here for it to replay). My closed-set run at step .025 was stopped by me at t = 1.5. For under a second I ran three processes at once, one over the limit. A few outputs went to the tool's own background files; I didn't open them. No refusals.
