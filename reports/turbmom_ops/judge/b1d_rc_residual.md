JUDGE REPORT  mode=GATE  item=b1d_rc_residual, B1/B3  commit=ee713efb3

**VERDICT: FROZEN WITH LIMITS.** Accepted after the text fixes in point 4.

**1. B1 and B3: built as ruled.**
- Invalid states are counted on every converged solve, and zeros are printed.
- Criterion and words are unchanged. All 80 old solve lines are identical apart from the dropped node and unknown.
- Four S-A pipe lines read "solved" with no `w` note. That is correct: `w` is exactly 0 there.

**2. The two S-A lines: "harmless" is right; "undefined" would be wrong.**
- For `w` the whole field is rounding, so `glob` is 0/0 too. nu~ is a real field, so its `glob` (4e-15 or less) is defined.
- I solved start x1. At that node production (-1.2e-42 of the largest term) is unbalanced on 400 intervals. On 800 the equation balances to 2.5e-5.
- So the equation is unsolved in a decayed tail, with no visible effect: Re_tau moves 0.002% (unstable) and 0.002% (stable) from 400 to 800.
- (limits) "nu~ at rounding size" in `baseline_rc.md` is wrong. Say: "a decayed tail; the equation is not solved at that node; no effect on the scored quantities".

**3. Class log and drift entry: accepted.** On both classes I re-ran all pipe and strong-channel S-A jobs. All 47 lines match each committed log.

**The fixed text is allowed and hides nothing, provided:**
- **C1.** It applies only where max|w|/max|u| < 1e-12 and `w` is the worst equation.
- **C2.** The same line prints `rel`, `glob` and the word for the other equations, under the unchanged limits. Today `w` masks them. `rc_residual_swirl.log` shows them all at 2.3e-9 or less.
- **C3.** `corr`, `shift`, the ratio, the old word, the old count and FAIL stay.
- **C4.** The summary maximum covers defined measures only and prints how many were left out.
- **C5.** Raw values are committed per class, and the log names the file.

**It does not cure the author's warning.** The old word still comes from the 0/0 `glob`, so it can flip on another processor. That DIFF must then show. Do not hard-code the word or exempt it. If only such a word and its counts move, record it in the drift entry; no ruling is needed.

**4. Merge without me: yes,** as it stands or with the fixed text, if:
- the nu~ sentence is corrected;
- the drift entry says that differences below 0.1 are not compared, and that the AVX2 log is emulated and not yet checked against CI's runner;
- with the fixed text: C1 to C5 hold, both logs are complete fresh runs, and every other old field is identical.

**Back to me:** an invalid state, nu~ < 0, a changed word on any line where `w` is not zero to rounding, or another equation above 1e-4 on a `w` line.

**MAY NOT CLAIM:** that the check passed. It reads FAIL by its frozen criterion.

**NOT CHECKED:** a complete replay (mine timed out at 580 s); moderate and curved channels re-run; real AVX2 hardware; `residual_d` at 7c48fdf.

**DISCLOSURES:** off-row cases only; nothing committed; my worktree and directory are removed.
