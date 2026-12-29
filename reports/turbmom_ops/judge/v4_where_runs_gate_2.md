JUDGE REPORT  mode=GATE  item="v4 where runs 2"  commit=138aa3631380c4e7b9bd101ca693282597fa39cf
(Judge: Thyrgerd)

VERDICT: FROZEN WITH LIMITS
Both deciding points of the first gate are dealt with and the step logic is testable as written; what is left is wording and two places where page and reader differ, none of which changes a run, a threshold or a step.

FIRST GATE'S DECIDING POINTS
- Launcher: dealt with. The committed launch test reproduces bit for bit (cap: 0 solvers left; second launcher refused; launcher killed: 0 left; resumed: 12 of 12 arrays identical; 8 batches). I also made every solver a stub that fails: flows FAILED, arms never started, "a flow failed, 2 left". Time is kept across restarts and checked before anything is relaunched.
- Step outrunning word 1: dealt with. The step names only the form that keeps the streak trios, "nothing back" is gone, and page and where_read.py give the same step for every pair of word-1 outcomes, a failed size-20 check and a missing size-20 run. With size 40 missing the reader prints "U40 NOT RUN" and keeps the step (made-up data).
- Its limits (ring numbers, hub 11%, S/U not independent, size 40 voiding all, ln units, "spread evenly"): each is corrected in the file.

FINDINGS (most serious first; none decides)
1. [limits] The "others" arm is a stand-in, not the form of the "Why" paragraph. where_lines.md asks about a form that "treats the rest like pairs do"; the run scrambles the rest and solves them exactly. Pair closure is itself not the scrambled twin: in many-waves (run/report.md, "r, same pairs, twins") pairs sit .014 (S) and .024 (U) of the stress from the twin at size 20, against gaps of .057 and .076, i.e. a quarter to a third of the gap, more than the fifth DOESN'T RESTORE allows. So neither step says what a pair-like treatment of the rest would give back. Name the step's object "the rest sign-scrambled", and say this.
2. [limits] "RESTORES is close to ruled out by counting" holds only if rings weigh about alike. What is exact: RESTORES needs the sum of all terms held wholly by streak trios to exceed half the gap. The f_O have either sign and may cancel; four-ring counts do not bound them. That is the assumption the guess is testing. Add "if rings weigh about alike".
3. [limits] The blind guess has no failing line. "Each arm's part of the gap is its touched row" has no rule for "follows". Made-up cells give share bars of about .08 to .15, too wide to part streak .30 from hub .26. "If the arms follow this row, which trios is a matter of counting only" says more than class totals can show: delete it, or say only that arms within their bars of the row are consistent with counting. The guess is blind as far as the repository shows (no part-scrambled stress is committed; "made some, unread" cannot be checked).
4. [limits] Page and reader differ. (a) "Also printed ... every arm beside its 'touched' row": where_read.py prints no such row (no "touch" anywhere in it). (b) "at size 40: no word there": with a failed size-40 check the cell's own line still prints "streak against hub: MORE"; only the summary says A CHECK FAILED (I forced it). Fix: print the row or say it is compared from logs/where_rings.log.txt; hold back that line when bad40.
5. [minor] Step table, first row: "a check fails" should read "a size-20 check fails". The Checks paragraph and the code let a size-40 failure leave the step alone.
6. [limits] Printed shares (v/A, e/A) leave out the error of the whole gap A (about 10 to 15% of it; at size 40, the committed .0612 +- .0015). Comparisons of a share with its counted row must not use e/A alone. Word 1 and words 2 and 3 use paired combinations and are not affected.
7. [minor] "Hub sets come within about 11%": with weights from a short flow of my own, .128-.156 against .143 (U) and .124-.153 against .142 (S, whose draws are 101-108), so up to about 13%.
8. [minor] The counted rows use classes cut with equal energies and U's draws; the runs cut them with the flow's energies, and S with other draws. I recounted with run-like weights: streak .30, others .98, hub .26/.27, random .46/.48, far .71, near .14/.14. The rows hold; say which they are.
9. [minor] Choices list omits: the gap measured as ln of the stress, and the stress alone (energy is saved and not read).
10. [minor] The gate commit's title carries [skip ci] (CLAUDE.md: the last push before a gate goes without). Nothing says that the .npz files and reader log will be committed; rule 7 needs the log. Progress is saved on the machine only, not pushed.

RING COUNT
Right for what it says. Script and log reproduce. My own enumeration (all even four-sets by XOR, 774 and 3292 trios): no two-trio rings; three-trio rings are impossible by parity; 1116 and 11118 four-sets, of which 1058 and 10996 are on six distinct waves. Including the doubled-wave ones moves streak .30 to .29, others .98 to .985. Table entries match the log.

REPRODUCED
where.py checks, where_rings.py, where_launch_test.py and where_cases.py give the committed logs exactly. The page's "4 of 20" (others .98) and "17 of 20" (others .90) match the case log. build.py, mw.py, ex.c are byte-identical to many-waves programs/build.py.txt, run/mw.py.txt, run/ex.c.txt. Committed gaps .0551, .0729, .0612 are the ln of 1.0566, 1.0756, 1.0631.

BEFORE THE START
Nothing that touches the runs. Findings 2 to 5 are text and printing edits; make them, if at all, before any output is read, leaving words, thresholds, arms, draws and times as they are.

INGREDIENTS
No rule and no constant for a rule. Thresholds .5 and .8, 95% bars, check limits (3 errors, 1%), class strength set by the streak class, draws 8/6, sizes 20/40.

WHAT THE RESULT MAY CLAIM
Screen-grade, for this given-shear free-slip net with wave numbers 1 to 2: how much of the flow-twin difference stays when the streak trios keep true signs and the rest are scrambled; the exact three-part split; whether scrambling streak trios does more than scrambling one random set of other waves' trios of about the same push strength.
WHAT IT MAY NOT CLAIM
That streak trios do not matter; what a form treating the rest by pair closure would give back; that counting alone explains the arms; anything on size ratio from far against near; a spread-even gap; walls, wall streaks, an answering mean, wide ranges, a cause, or a number for a rule.

NOT CHECKED
None of the 206 runs as planned. The committed launch test, which I reran, uses planned seeds at short length; I neither printed nor read its stresses and deleted its files. Timing and the 8-hour margin (I rely on the first gate's figures). The reader on real output. Bar-width and power figures beyond the committed cases and one made-up run (.64/.42/.36 are the first judge's). Time-step convergence. Rings longer than four. tools/check_repo.py, verify_logs.py (these logs are outside it). No closed file was opened.

Scratch: only report.md kept in my directory; no process of mine left; the worktree is clean.
