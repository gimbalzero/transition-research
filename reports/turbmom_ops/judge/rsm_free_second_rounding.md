JUDGE REPORT  mode=GATE  item=rsm_free_second log  commit=7c4f4c98 (later evidence and edits read at ad435831)

VERDICT: FROZEN WITH LIMITS. The retry may be built on the four conditions under ruling 2. (c), (d) and the note corrections are accepted.
Reason: the 25600 solution exists and is reached repeatedly; only the path to it depends on round-off. No status depends on it.

**RULINGS**

1. **Diagnosis: shown for this solve** (decides).
   - I rebuilt the 12800 state and ran the third stage only. Seeds 3 and 4 both converged in 34 steps, S change -4.1738e-04, largest node difference between them 6.1e-10.
   - The page omits its best evidence. In the same committed log, start 2 converged on 25600 with the same S change, from a 12800 state within 2.7e-10 of start 1's.
   - Four of four seeds do not give a success rate.
   - The fronts are where the large updates sit, not a proven cause (limits).

2. **(a) is honest, not "try until it works"** (decides). Only the first guess changes; equations, stopping test and limits do not. Seeds 1 to 3 were already known to work here, which must be stated. Conditions:
   - The rule covers every grid solve, case and start, not one named solve. In the committed log no other grid solve failed, so nothing else should change.
   - The values file records, per solve, whether the first attempt failed and which seed was used. The note says so beside the result.
   - If all seeds fail, "FAILED" is printed as now.
   - The code stops at the first seed that converges, so it cannot notice a different solution. The existing "two starts on the same discrete problem" line is the check, now on 25600 cells. `verify_logs` ignores differences below 0.1, so a person must read it. A difference clearly above the 1e-9 level seen here is reported as "not unique" and comes to me, never accepted.

3. **(b) as written could hide a later failure** (decides). It prints the same whatever happened.
   - It is acceptable only for this one solve, and only if a retry on any other solve prints its own line, so that the replay flags it.
   - The line must also say that the values file records what happened.
   - The cure without a retry (start 1 "not decided by this solver on 25600", its 12800 result, start 2's 25600 result beside it) is equally honest and changes no conclusion. Either may be used. The retry's one gain is comparing both starts on 25600 cells.

4. **(c) and (d): nothing a result needs is lost.**
   - (c) is a gain. `verify_logs` skips lines containing "(N s)", so the S-change lines were never compared. Even now it protects their text and the orders, not S changes near 1e-4 (limits).
   - (d): the tables' largest entry is 5e-10 in both logs. The count above 1e-6 is zero for any accepted state, because that is the solver's own test, so it adds nothing (minor). Only node positions are lost; the old log stays in history.

5. **Nothing published rests on the failure.** Start 2 alone gives 4.2e-4 against the 2e-4 limit. The plane wake is unconverged at 1.2e-3 from both starts. "Free shear: not run, solver not verified" stands. The old "final S 4.2e-04" line compares 12800 with 25600 cells and must not be quoted as a difference between starts.

6. **Merge without me: yes, if all hold:**
   - the change is only what is ruled here;
   - the log is a fresh full run of the final script (at ad435831 it is still the old script's), with the values files from that run;
   - every other status, S change and order is unchanged;
   - both starts agree on 25600 cells as above;
   - the replay passes on GitHub's runner;
   - the page is corrected as below.

   Any changed status, second solution or retry elsewhere comes back.

**OTHER FINDINGS**
- minor: the page at ad435831 gives 1.9e-9 as the largest residual for all five solves; I got 2.1e-9 for seed 3.
- minor: the node difference is given only for seeds 1 and 2.
- The note's two corrections at ad435831 are right.

**MAY CLAIM:** start 1 reaches the same 25600 solution as start 2; its path is decided by round-off; the mixing layer is unconverged.
**MAY NOT CLAIM:** grid convergence, a success rate, or the fronts as proven cause.

**NOT CHECKED:** the helper's AVX2 solve; seeds 1 and 2; stages one and two; the unperturbed failure (I stopped my run before it finished); the full script; `verify_logs` on the two logs.

**DISCLOSURE:** I wrote, then deleted, `/tmp/claude-0/s/755704392552/scratchpad/fs.py` without checking whether another session's file had that name. If one did, it is lost. My worktree and temporary directory are removed; nothing was committed.
