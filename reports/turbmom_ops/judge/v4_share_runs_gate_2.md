JUDGE REPORT  mode=GATE  item=v4 share runs 2  commit=3915b93d6230a037730c14e98a033047941f32f8
VERDICT: FROZEN WITH LIMITS, on condition that changes A and B are committed before the start. Both are small; no new reading is needed.
The arms, launcher and words now work, but in one reachable outcome the program gives a different step from the page, and one step states more than was measured.
Paths are under reports/turbmom_ops/push/v4-mean-and-swirls/.

MUST CHANGE BEFORE THE START
A. [decides] A dead arm is read as "half step not run", hence UNCONVERGED (programs/share_read.py, halfstep(): any string from arm(), "DIES" included, is "not run"). Made-up runs: "share" dies on every net, both starts, half step too gives "ARM DIES" then "REPORT ONLY: unconverged [half step not run: share_M8]". The same for "all". The page's table says "an arm dies: stop on these nets". The code reaches that step only if the seed-1 half-step arm lives (e.g. only start 2 dies). Page and code are two different readings. The 18 cases have no arm dying in both starts.
   Same function [limits]: C or a half-step run NOT RUN is also printed as UNCONVERGED ("24 motions differ from 16" when C is merely absent). The step (report only) is right, the word is not (research rule 7). These runs are last in the launcher's queue, so a stop at the cap gives exactly this. Change the two together.
B. [decides, one sentence] The STARVED step says more than the word measures. share_lines.md, table: "the limit of many copies ... has no rolls"; do() prints "STOP: no rolls in the limit of many copies". The word only says share's extrapolated roll energy is under half the flow's. Made-up share .45 at M 8 and 16, own .9 prints exactly that stop; so does share .48, own .52. The stated ground must match the mark.

THE CLAIMS
1. First report's [decides] items: 1 (launcher), 2 (NOTHING TO GAIN), 3 (dials), 5 (not halved) are dealt with. 4 (attribution) is dealt with for word 1; see limit 1. 6 (unfinished read as dead, no cap) is dealt with in arm() and the launcher; the residue is in A. 8 (steps) is dealt with: do() returns one step for every combination, apart from the page/code difference in A.
2. share.py: the arms are as the table says. Exchange pays 0 to 2e-17 of its size in share and own, border included (my rerun). My check at M 2 and 8 on net B: signs on the trios that are waves-only under both borders are identical for border 0 and 1, and share and own have identical wave signs.
3. Every word can come out. B is the case where a step means more than was measured.
4. Launcher: 31 runs; its file names equal the set the reader wants (stub run, 31 = 31). With a stub it stopped above the cap (4 terminated, 19 not started); called again it started 4 and stopped again. Resume bit-identical in my test (A share, B border, A own, M 4, to 30, stopped at 10). The cap counts saved time only, so it can overrun by the unsaved 10-unit pieces.
5. Numerics are enough for a screen word, with the limits below.

LIMITS AND ADVICE (none holds the start)
1. [limits] "share against own", which the go-on step cites for "sharing or unsigned streaks", is outside the UNCONVERGED test. So are the rolls word and the dials. The rolls word rests on a straight line through two M, one net.
2. [limits] Flow rate alone decides; errors can cancel in it, and an overshoot counts by size. Bars come from a pilot with one start. Waves are never refined; the step is halved only on net A at M 8, one seed. A word that goes from NEARER to NEARER BY HALF between M 8 and 16 is UNCONVERGED.
3. [limits] Cost: "7.7 core hours at the pilot's speed" now has no committed support for M 8 and 16: the timing table was removed from share_checks.log.txt and the pilot ran M 1 and 4 only. The old table times 1.4 gives about 7.8. My right-hand-side timing gives 6.8 h, single thread, alone. The cap of 10 has margin.
4. [minor] share_resume.log.txt has no committed script that makes it. tools/verify_logs.py skips share.py and share_cases.py (logs are in logs/, not beside the scripts).
5. [minor] A NaN in the last 10 units would read as "SAME" (share_read.compare on a NaN mean); an earlier blow-up reads NOT RUN. Net C's flow dying shows as UNCONVERGED. "ARM DIES" does not name the arm on the word line (the rows above it do).

WHAT THE RESULT MAY CLAIM: on these small nets at Re_tau 90, whether share's flow rate is nearer than all's to the same net's flow, share against own as a controlled comparison of sharing, and whether share's and own's roll energy is above or below half the flow's in a two-point extrapolation.
WHAT IT MAY NOT CLAIM: sharing as the cause from word 1; "no rolls"; anything on the fluid, other speeds or a wall law; that arms living to 400 live for ever; that the combination is the equation.

RAN: share_cases.py, share.py checks and share_launch.py --dry from the worktree; all three match the committed logs exactly. Made-up outcomes through share_read.py; stub launcher and cap; short resume runs (seed 99, my own directory); sign probes; a timing of single right-hand sides. None of the 31 planned runs was started. From the pilot files I read only shapes, times and guard lines with numbers blanked. The worktree stayed clean. My temporary work folder is removed; only this report is left in ragnvi/.
NOT CHECKED: the C solver beyond reading copies.c.txt and the checks; shared_streaks.md's argument (judged separately); a resume of a half-step run; step, wave or time sufficiency on real runs; the closed files.
