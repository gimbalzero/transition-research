# Judge's report: second gate of the carrying exam for version 2.2, with the plan for its draws
Stored word for word. Judge: Hildreth (fresh, neutral brief). Items: `push/v3-motion/exam_22.md` at 192bf5825; `yardstick/plan_D.md` at a1a10f873; closures' programs at b6af0e005.

JUDGE REPORT  mode=GATE (second)  judge=Hildreth  items=exam 2.2 (A with C) + plan_D (B)  commit=192bf5825 (B a1a10f873, C b6af0e005)

VERDICT A (with C): CLEARED WITH CONDITIONS
VERDICT B: CLEARED WITH CONDITIONS
The draw values are now scored by one defined recipe that matches the code; what is left can be closed in text and one small code change.

FIRST-GATE CONDITIONS
A1 met: J, H, G and quadrature match bed_D.py (read; run on made-up files).
A2 met: six in both.
A3 met: check (ii) has settings; I made the start files (nodes 10/5/6/10, mean k² as stated). Pass wording: finding 6.
A4 met in letter: finding 2.
A5 partly: finding 3.
A6 met: 1.5 to 10, half weights, in page, bed_D and round.cpp.
A7 met: "Said with every verdict".
A8 partly: findings 4, 8.
A9 met: §5.6.
B1 met: seeds and failure rule agree in A, B, code.
B2 met: three files committed; a made-up run printed only errors and a hash.
B3 met: 11/15 s a step gives about 6 h of draws; 9 in all is consistent.

FINDINGS
1 [decides] The verdict's rho_ride has no settings. Check (i) gives no V, grid, band or times; no R-run is it; check (ii) makes others (band to 7). Readers could differ at L(1.2) <= (rho_ride-1)/2 and in the pairs' test.
2 [limits] "Claimed one" can say more than the values (rules run on made-up values; e=n=1%, L=3.6%). (a) rho_ride-1=.5%, draws 1.02, pairs 1.061: claimed one, a 4% miss "of the size carrying alone would cause". (b) rho_ride-1=12%, draws 1.00, pairs 1.060: claimed one, though 6% is the page's own drain, with no carrying loss needed. The power line guards only NONE SEEN. It is sound as a noise floor; small rho_ride makes NONE SEEN unreachable, which is conservative.
3 [decides] Not told apart. Form just outside L, pairs just inside: does "Its step is reopened" still follow, or does "nothing follows" cancel it? Also, with pairs NO WORD (e.g. not converged), "the other [lies] inside its limit" can be false. "Told apart" looks at t=1.2 only.
4 [decides] Second coder's .1% names no grid. In round_checks.log, round.cpp's own flow C <u'^2> at dk .25 and .025 differ by .19% at t=1.2. It compares no band, carriers or ride.
5 [limits] "No larger than what its known fault could leave behind": the test is on |d|-L, the sentence speaks of the miss. d=9.7%, L=8.8% would get it, against a stated leak of .6%. Which time is unsaid.
6 [limits] Stops. §5 omits checks (i), (ii) and the second coder. "Draws are made whatever the closures say" meets "(ii) stop and report". No path if round.cpp must change after b6af0e005. Check (ii) reads "both smaller, or under .2%" two ways, and any small decrease passes.
7 [limits] bed_D.py with a failed check (I forced H=7%) still writes values and hash, exit 0. make_D skips existing files, so a halved step would reuse old runs.
8 [limits] A failed G cannot be met by "cut raised": the finer cut is out of reach in 12 pi (stop only). G at V=1 is in the 4 pi box, which the page calls drain-swamped.
9 [minor] The plan's program-check table has no committed script or log. Neither page pushes hashes of finished solves (long-run rule). Unlisted choices: G's boxes and seed, H's seed, n's form and 2%, tie/side rule, check (ii)'s band.

All nine verdict pairs have a row; I found no gap or overlap in MISS/NONE SEEN/NO WORD. No number from the exam reaches an equation by any route I found. Peeking is declared (pilot; pairs with carriers on a made-up flow).

CONDITIONS (commit before any closure or production run; none needs another gate, each checkable by diff)
CA1 State the verdict's rho_ride: start, V, dk, sizes, step, band, times.
CA2 Say for not-told-apart rows whether "What it changes" and "claimed one" stand, and give wording that is true when the partner is NO WORD.
CA3 Wherever "claimed one" or its phrase appears, print rho_ride-1, rho_pairs-1, d_pairs(1.2) and rho_draws-1 beside it, and say it is no evidence of cause and does not separate drain from carrying.
CA4 State the time for the 1% sentence; print |d|, L and .6% with it; never read it as covering all of |d|.
CA5 Name the second coder's grid and step on both sides; commit its result before closure runs.
CA6 Put (i), (ii) and the coder into §5; say whether draws run when each fails; say check (ii)'s "or" per quantity. Any later change to round.cpp or exam_start.py returns to a judge (that one would need a gate).
CB1 bed_D.py writes no values when a V=1 check fails, shown on made-up files; no run made at an old step or cut is reused.
CB2 Push each finished solve's hash, unopened.

COST: clearance to run, once these are committed: closures, checks and six draws, up to 15 core hours in all.

MAY CLAIM: how each closure's band-energy ratio compares with these six draws at V=1, this box, t=.8 and 1.2.
MAY NOT CLAIM: the page's "May not be said" list; cause; anything box-free; that NONE SEEN supports the form if rho=1 or the hand drain also lies within L; that G measures the 12 pi flow's cut error.

CHECKED BY RUNNING: teeth.py and drain.py match their .out; bed_D.py test and a made-up run; round.cpp pairs without carriers (280 sizes) reproduces round_checks.log to all digits.
NOT CHECKED: flow_D's dynamics or its check table; timings; round.cpp's physics, the form, or rho_ride's value (not computed, to avoid showing the answer); published papers; verify_logs (no .log for these scripts); check_repo.
Worktree unchanged; my scratch directory removed.
