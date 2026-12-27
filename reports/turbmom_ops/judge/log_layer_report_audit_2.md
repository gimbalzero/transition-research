JUDGE REPORT  mode=AUDIT  item=log layer report, second reading  commit=9203a6c86dd6fbb62e595ecb0359959ec202db6f  (Hedwig)

**VERDICT: UPHELD WITH LIMITS.** The logs support the new K2b result, and the lines of 16:42 were kept in both runs. Both pages may go to the coordinator once the sentences under point 5 are changed. Two of those changes are needed: S1 and S2. No new run is needed. Paths are under reports/turbmom_ops/push/log-layer/.

## Findings
1. [decides] **The two short versions leave out that the state found without the cap isn't a possible one.** It holds averages negative by up to 4.6% of the largest (`k2b_return_off.log`). Report section 3 says so. Answer 3 and the book's Outcome don't, and the book is read alone. My first ruling had this inside the allowed wording.
2. [decides] **The report quotes the log it says is not to be used.** "Settled in 8 rounds (0.007% of production)" stands only in the first part of `k2b_return_off_wrong_push.log`; notes.md 17:11 repeats it with I. That part ran with the push on and is sound: its rounds 0 to 3 equal `k2b_b5_off.log`. But settings.md says the log "is quoted nowhere", and the reader isn't told. The known state itself also comes from that part, since the good run starts from it. So "nothing leans on that run" holds for the part without a push, not for the file.
3. [limits] **The record of the breach is true but not complete.** Missing:
   - *Which code.* The warning in the log names line 64 for the last print. That line number fits `k2b.py` as at 621d3f4 and earlier, not 39ae74f, where it is line 66. So the run started from the version before 39ae74f. No page says so.
   - *Where it started.* "From the made state of K2b" should read "from the made state, set 30% off".
   - *That the same log holds a sound first part* (finding 2).
   
   What is right: ten minutes (846 to 1455 s), nine evaluations, no cap, B = 5, the net, the cause, "form 1c not run".
4. [limits] **"Lines written before any output" can't be confirmed to the minute.** The lines were committed at 16:40:59, though notes.md dates them 16:42. If the breach ended at 17:03, as recorded, its process began at about 16:39. By 16:41 it could only have printed the first round of a state already known from earlier logs. The first return came about 14 minutes later. So the lines were fixed before any result they judge. I see no harm.
5. [limits] **"Every energy within 0.002%"** is every cell holding over 0.1% of the total, as the line of 16:42 says.
6. [minor] **Book, Taught: "ours shrank for 15 rounds and then stayed" isn't what the logs show.** The step in I fell to 0.01 at round 15, grew to 0.15 by round 19, fell to about 0.02 at round 24, grew to 0.14 by round 31, fell to about 0.03 near round 40, and was 0.10 at the end.
7. [minor] **A second way in is left out.** With the cap switched on from 0.6% of production without it, the rounds didn't settle in ten rounds either (`k2b_b5_off.log`, rounds 4 to 13). This supports the report's case.
8. [minor] **program.md still has the old state:** K5 "holds only with the cut", without the frozen line, and "the reading of the cut may be K7's gap", which T3h has ruled out as a difference between the programs.

## 1. Logs against text, and the lines of 16:42
- **Cap off, supported.** Made state: 0.0002% of production, 0.00004% of a wave's gain, I steady; lines 0.1%, 0.3%, 0.1%. The push is 19.07 times the production, lowest over highest eigenvalue -6e-8, so it only gives energy to rounding. Return: six rounds, 0.018% of production, 0.003% of a wave's gain, I within 0.46% over five rounds; lines 0.5%, 1%, 0.5%. Then I off by 3.5e-5 and energies by 2.1e-5; lines 1% and 2%. **Met.**
- **Cap on, supported.** I joined the three logs: 13 + 18 + 29 = 60 evaluations, the two repeated ones counted once. The residual never falls below 46% of production; line 0.1%. From round 13 on the residual lies between 0.46 and 0.76, and at the end between 0.52 and 0.66. No trend. I ends at 1.13 and 1.22. By the line, "no known state found" and no return. **Right.**
- The program's limits (`fine`, C8, 30%, cells over 0.1%) are those written. The lines were not changed after the breach.

## 2. Is the comparison fair?
Yes, for what it says. Push, net, B, start (T3's state, round 0 has the same I), step and program are the same. What differs is one switch, which brings the cap and the dropping of motions below the border. I counted 45 of 98 left out in each direction at the committed round-12 state. "44 to 46" was counted in four rounds, not over all 60.
**Widest safe wording:** "For one made-up push that only gives energy, 19 times the production, at B = 5 on one rough net, the plan's rounds without the cap settle and come back from 30% off, to a state with averages negative by up to 4.6%, so not a possible one. With the cap switched on, which also leaves out the motions that are negative or empty, the same rounds from the same start don't settle in 60. Whether the cap, the leaving out, or the absence of such a state is the reason is open."
Not allowed: "the cap prevents a steady state"; "the closure without the cap works"; anything on form 1c without a push, on B = 100, or on another push.

## 3. The breach
- **Cause, confirmed in the code.** `change()` adds the push that is on. Before the mending it was still on, so the new push came out as zero.
- **Other results: none touched.** The fault has been possible since the made-state option came in (06e0b7c). I searched all committed logs for a made state that went on to a return: only this one and the mended run. For T3's state no push was on, and its logs show pushes of about 6 times the production. `swing.py` sets its push itself.
- **Leaning.** No conclusion in either page rests on the part without a push. See finding 2 for the first part.
- **The mended script does what it says, within limits.** It takes the old push off, stops below a tenth of the production, and with the plan's rounds stops if no state is found; the last is seen working in `k2b_return_on.log`. The guard is in `k2b.py` only: `Rounds` itself still runs without a push. The stop for "no known state" doesn't cover the older rounds (`PLAN` unset).
- **What I saw.** I masked the numbers of the part without a push when I read that log, but part of its last line showed. I quote nothing from it, and nothing here rests on it.

## 4. Were the earlier findings taken in?
Yes for 1 and 3 to 17 of the first ruling, in the report. Finding 2 is taken in only in section 3 (finding 1 above). The stored ruling is word for word mine. Replay: `k7_compare.py`, `k7_levels.py` and `t3h_compare.py` now give their logs from committed files (one title line in t3h.log apart). The changed figures in k7_coarse.log don't touch the report's. The book takes in all that concerns it, finding 1 above apart.
*Overclaimed:* findings 1, 2, 5, 6. *Underclaimed:* finding 7. Nothing in either page claims existence, slope or memory of form 1c, or anything on real turbulence.

## 5. May the pages go as they stand?
**Not quite. Needed:**
- **S1, report answer 3, first sentence:** "On one made-up, pushed case the rounds find a state without the cap, one with averages negative by up to 4.6% and so not a possible one; with the cap they find none in 60 rounds."
  **Book, Outcome, last sentence:** "On one made-up, pushed case the rounds find a state without the cap and return to it from 30% off, but it holds negative averages, so it isn't a possible one; with the cap they find none in 60 rounds. Whether the cap or the dropping of negative motions does it is open."
- **S2, report section 3, "settled in 8 rounds (0.007% of production)":** either take the figure from the good log, "settled (below 0.001% of production)", or keep it and add "(from the first part of the log of the breach, where the push was still on)". In settings.md: "the part without a push is quoted nowhere; the known state was made in the first part, push on".

**Should also change, no new reading by a judge needed:**
- S3, settings.md, entry 1: add "started from `k2b.py` as before 39ae74f" and "from the made state, set 30% off".
- S4, report: "every energy" to "the energy of every cell holding over 0.1% of the total".
- S5, book, Taught: "ours shrank for 15 rounds, then grew and shrank by turns to the end".
- S6, book, "Report: `JUDGED`": say that the first version was judged and that this reading covers the corrected one.
- S7, program.md: K5's row and the line on the reading of the cut (finding 8).

## WHAT THE RESULT MAY CLAIM
K2b's return holds for the closure without the cap in one pushed, made-up case. With the cap no known state was found, so K2b isn't met. Form 1c was not solved and was never run without a push.

## WHAT IT MAY NOT CLAIM
That K2b is met in any sense for form 1c; that the cap is the cause; that no state with the cap exists there; anything from the part of the breach without a push.

## What I ran
The three comparison scripts against their logs. A count of motions left out at `swing_start_R.npz` (45 of 98 in each direction, 36 or 37 of them negative; 54 to 56 with a tenfold border). A joined table of the 60 rounds. Diffs of the scripts, the log line numbers against three versions of `k2b.py`, and commit times.

## NOT CHECKED
I didn't repeat the K2b runs (20 to 80 minutes each); they are read from logs. The start states for the good return and for rounds 31 to 60 aren't in the repository. Times of day come from notes.md and commit stamps. The paper part was not read again. No closed file was opened, nothing was solved, the worktree is unchanged.
