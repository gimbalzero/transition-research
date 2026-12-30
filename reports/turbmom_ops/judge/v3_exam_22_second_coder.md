# Judge's report: may the carrying exam go on after the second coder's line was missed?
Stored word for word. Judge: Saxa (fresh, neutral brief). Items: `push/v3-motion/exam_22.md` at a2adae40f; `push/kaneda-shear/exam_answer.md` and logs at 98eab77.

JUDGE REPORT  mode=GATE (narrow)  judge=Saxa  item=exam 2.2 second-coder check  commit=98eab77
VERDICT: GO WITH CONDITIONS, option (a). The check failed at the page's setting, and its cause is now shown.

1. Truthful. compare_second.py on the raw logs gives 9 of 12 inside; over: -.152%, -.144%, -.109%. All four finer tables match, and the .025/.0125 and 280/420 table is right. My rebuilds matched the committed 280 and 420 runs at step .025. round.cpp and exam_start.py are identical at b6af0e005 and 98eab77.
Limit: the coder's report (says 23:36, before comparing) and the comparison share one commit (f0dfb7995, 23:40:50), so the order rests on that statement. round.cpp's numbers were already committed at b6af0e005 (23:10), so blindness does too.

2. Cause shown. My own runs without carriers, band energy at t=.8 and 1.2:
- Halving steps .025, .0125, .00625 gives change ratios 3.8 to 3.9: second order.
- Error at .025, t=1.2: .047% (form), .080% (pairs).
- Size 14 to 21: +.106%, +.031%. Size 21 to 28: under .002%.
- Sums .153% and .111%, against .152% and .109% observed.

3. n, for rho.
- |R1-R2| and |R1-R3| do measure both causes with carriers present.
- |R1-R2| is only 3/4 of the step error, if second order holds. Other terms may pad n but don't bound this. Without carriers the shortfall is about .03% of energy, far below L.
- Not known with carriers: step order (pairs' carrying rate times step is .35 at size 14, .5 at 21); effect beyond size 21; step-size cross term; how much cancels in rho. R1 to R3 also use the coarser carrier grid.
- rho_ride enters verdicts and has no n or resolution check.
- Raw E_band levels printed beside verdicts carry about .1 to .15% resolution error (without carriers).

4. Options.
(a) Allowed: the page bars runs only "until the cause is found". Leaves no new choice.
(b) Not needed. It changes a fixed page, needs a judge, and picks a finer setting after a mismatch (though blind to carriers). The page's time budget would also be at risk: from the quoted timings, halving R0's step costs about 8 times, size 21 about 2.25.
(c) Not required by the page.

CONDITIONS (commit before any closure run; checkable by diff)
S1 Record: "not passed at the page's setting; cause resolution". The finer "within .02%" is never reported as the check passing.
S2 Runs, settings, n, limits, round.cpp and exam_start.py stay unchanged.
S3 With the results, print for each closure and time the rho changes |R1-R2| and |R1-R3|, beside only, no verdict change.
S4 Beside every result state: n is not a bound (step term about 3/4 of the step error without carriers; nothing beyond size 21); rho_ride and raw levels have no measured resolution error in n.

NOT CHECKED: the coder's two.cpp (not re-run; its all_runs.log agrees with its report); its equations; the 560-size step-.025 logs and step .0125 runs (not re-run); dk .025 step or size convergence; u'^2 at t=1.6 in my step series; anything with carriers or ride; verify_logs (no committed .log pairs for these); score.py beyond n.

Worktree unchanged; nothing committed; my scratch directory removed.
