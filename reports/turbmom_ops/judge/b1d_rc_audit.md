JUDGE REPORT  mode=AUDIT  item=B1D side columns S-A-RC and SST-VRC  commit=e00f653

**VERDICT: UPHELD WITH LIMITS**

The table is a faithful, reproducible reading of the sealed records. The S-A-RC misses belong to the model as NASA's page states it; I found no error of ours. Three things must travel with the table:
- The "Laminar" label misdescribes several rows.
- Two of the four S-A-RC channel rows at Ro 2.1 and 2.7 are near-laminar in the DNS itself.
- The three SST-VRC rows printed "unconverged" do have converged solutions, which our starts miss.

## FINDINGS

**1. (limits) The "Laminar" label is wrong or misleading on several rows.** It says "the correction removes the turbulence here; no turbulent answer to compare."
- **The DNS is nearly laminar at Ro 2.7.** Laminar Re_tau at Re_b 30000 is sqrt(3 Re_b) = 300. The DNS mean is 301 at Ro 2.7 and 319 at Ro 2.1 (`brethouwer2017_table1.dat`).
- **The hidden S-A-RC values are close to the DNS.** SPEC rightly gives them no pass, but "misses every row" is false. The table shows 20 turbulent rows outside the limit and 7 laminar rows with no error.

| row | wall | record value | DNS | difference | limit |
|---|---|---|---|---|---|
| Ro 2.7 | unstable | 302.19 | 302 | +0.06% | 0.5% |
| Ro 2.7 | stable | 301.05 | 300 | +0.35% | 0.5% |
| Ro 2.1 | unstable | 325.02 | 318 | +2.2% | 0.5% |
| Ro 2.1 | stable | 311.02 | 319 | -2.5% | 0.5% |

- **"Removes" is too strong where eddy viscosity remains.** Max nu_t/nu is 0.65 (S-A-RC, Ro 2.1), 0.12 (S-A-RC, Ro 2.7) and 0.65 (SST-VRC pipe, N 2). In that last row lambda is 34% above 64/Re.
- The label is apt for S-A-RC at N 2 and N 4 and for SST-VRC at N 4. There nu_t has vanished while the reference is turbulent, with lambda 11 to 13 times laminar.

**2. (limits) The three non-channel SST-VRC "unconverged" rows have converged steady turbulent solutions.**
- I ran the second code on the rows, then restarted the first code from its answer. Newton converged in 4 or 5 steps on every grid tried (N 1: 400, 800, 1600; R3: 800, 1600).

| row | second code | first code, restarted | against the centre |
|---|---|---|---|
| pipe N 1 | 0.0045201 (20 to 320 elements) | 0.0045202 | -52% |
| curved R3 convex | 0.0019761 | 0.0019763 | -20% |
| curved R3 concave | 0.0040607 | 0.0040607 | -24% |

- The printed status is right under SPEC, because neither SPEC start reaches these states. It describes our starts and iteration, not the model. These numbers are judge's screens, not table entries.
- **R3 may have more than one steady state.** A 0.3x start in the second code gave 0.001987 / 0.003607 at 160 elements. My check at 320 did not finish.

**3. (limits) The S-A-RC pipe row at N 1 has a second state that both starts missed.**
- The record has lambda 0.0004812 (64/Re) with nu_t about 1e-200.
- My solver, the second code, and the first code restarted from it all also give lambda 0.0006815, max nu_t/nu 0.82, grid-independent.
- Both states count as laminar, so the status stands. Agreement of the two starts did not show uniqueness here. The row sits just past the laminar switch.

**4. (limits) The convex R3 finer-grid labels are correct but uninformative.**
- The accepted pair is start 2 on 800/1600. Grids 3200, 6400 and 25600 failed. Grid 12800 converged and moved 0.35%, against a 0.1% limit.
- The table does not say which grid did which, so the two labels read as a contradiction.
- "Possibly a coarse-grid state" is supported: the pair lies 2.5% from the state in finding 2.
- The concave wording is true.

**5. (limits) The S-A-RC channel numbers depend on one convention: S-tilde uses relative vorticity (choice 2).** NASA's page does not settle it for S-tilde.
- With absolute vorticity, my solver gives Ro 0.45 as 1177 / 537 instead of 1319 / 580, and Ro 0.9 as 706 / 430 instead of 826 / 462. Both are further from the DNS.
- The published Shur curve supports the choice made. Peak nu_t/nu is 15.6 (relative) and 7.7 (absolute), against about 14.9. U/U_m rms is 0.026 against 0.052.
- Dropping f_t2 moves the stable wall at Ro 0.45 by +1.1%, which is more than the row's limit.

**6. (minor) Stale or wrong sentences in `baseline_rc.md`.**
- Line 10, "No scored row has been solved by this work", and line 192, "No row has been solved", are both now false.
- Line 340, "The table script is unchanged", is contradicted by the next paragraph.
- Line 45 says strain and relative vorticity differ in the rotating pipe. Section 5 shows they are equal there.
- `rc_pairs.txt` no longer reproduces with the current script: that row's label now fits, so it prints 0 misfits instead of 1. The page should say it belongs to bc50a66.

**7. (minor) Ranking.**
- The page prints no count, mean or rank.
- "Fail" for the parents beside "outside the limit" for the corrected columns puts two vocabularies side by side and invites a comparison of scores.
- The single "inside the limit" (SST-VRC, N 0.25, +0.67%) invites being quoted as a pass. The same column is -15% at N 0.5.

## RULINGS

**1. Order: upheld, with one thing I cannot prove.**
- The records were sealed at 7a713eb, and all 32 hashes match.
- The table script last changed at b86c16a. The table was committed 19 seconds later, with no change to tools, source or tests.
- The earlier script does refuse on the real records and prints nothing.
- I looked at two run logs and searched the uncompressed logs for five table values and the zipped ones for three. I found no value in them.
- "Opened once" rests on the author's word. Git cannot show it.

**2. Records against table: upheld.**
- Rebuilding the table gives a byte-identical file.
- My own reader applied its own limit test to all 54 rows. Every value, error, limit and status agrees, and all 54 parent entries match the two published score files, whose hashes match the page.
- On every turbulent row the grids up to 3200 stay within 0.04% of the printed value.

| column | inside | outside | laminar | unconverged | not converged to 3200 |
|---|---|---|---|---|---|
| S-A-RC | 0 | 20 | 7 | 0 | 0 |
| SST-VRC | 1 | 9 | 2 | 3 | 12 |

**3. Physics and numerics: this is the model of NASA's page.**
- I re-read both NASA pages. The formulas, constants, limiter and D² match the code.
- I wrote my own S-A-RC solver: cell-centred finite volumes, with N taken from the full 3x3 tensors and DS/Dt from the turning basis. It covers all 27 rows.

| row | table | my solver |
|---|---|---|
| channel Ro 0.45 | 1319.45 / 580.09 | 1319.34 / 580.02 |
| channel Ro 0.9 | 826.03 / 462.29 | 825.78 / 462.21 |
| channel Ro 1.5 | 421.40 / 346.71 | 421.33 / 346.67 |
| channel Ro 2.7 (laminar) | 302.19 / 301.05 (record) | 302.17 / 301.03 |
| pipe N 0.25 | 0.0134346 | 0.0134307 |
| pipe N 0.5 | 0.0080929 | 0.0080905 |
| curved R3 | 0.0013533 / 0.0041964 | 0.0013516 / 0.0041957 |

- The largest gap in any turbulent row is 0.13%.
- The second code agrees within 0.05% on the S-A-RC curved rows I ran (R3, 6, 20, 40.5), and within about 0.02% on all 10 turbulent SST-VRC rows.
- S-A-RC is further from the centre than S-A on two rows: unstable Ro 0.45 (-8.7% against +4.9%) and concave R3 (-21.2% against -12.2%). That is the model's over-response, not a fault of ours.

**4. SST-VRC on the rotating channel (12 rows): the label is right and claims no more than is known.**
- No grid converged in the two parts I printed (Ro 0.45 and 2.7), and no start has an accepted pair in any of the 12 rows.
- I tried the second code on those two rows to 80 elements. It did not converge either.
- Finding 2 shows why "not converged" must not be read as "no solution".

## WHAT MAY BE SAID
- "S-A-RC as given on NASA's page, with S-tilde on relative vorticity, solved in 1-D: every row where it stays turbulent (20 of 27) lies outside the row's limit, by 2.8% to 45%. Independent solvers reproduce these values."
- "It is laminar on 7 rows. On the three pipe rows (N 1 and above) the reference is clearly turbulent. At Ro 2.7 the DNS is itself within about 1% of laminar."
- "SST-VRC gives ten turbulent values, one inside its limit. It gives no converged answer from our starts on 15 rows and is laminar on 2."
- **As a yardstick for version 2:** "Both corrections respond in the right direction on the turbulent rows, but not by the right amount."
  - In the pipe, S-A-RC falls too fast with N: -7%, -33%, then laminar at N 1.
  - On the convex wall the error runs from +14% (R40.5) to -45% (R3) for S-A-RC, and from +18% to -13% (R6) for SST-VRC. It crosses zero on the way, so a small error at R10 is a crossing, not accuracy.
  - On the concave wall both stay low, by 8% to 21%. Dean cells are missing there.

## WHAT MAY NOT BE SAID
- That S-A-RC "misses every row", or "removes the turbulence" at Ro 2.1 and 2.7, or fails there.
- Any score, count of passes, mean or rank, or "better than S-A or SST".
- That SST-VRC has no solution, or that its 15 rows are misses of some size.
- That rotation corrections fail in general, or anything about Smirnov and Menter's strain-based model.
- That beating these columns shows version 2 is right, or that matching them is a target. They are published attempts, not data.
- That the N 0.25 row validates SST-VRC.
- My screen numbers in findings 2, 3 and 5 as table values. They are not in a committed log.

## WHAT I RAN
- The table rebuild, my own 54-row reader, the record hashes, and the held and pairs scripts. The held output is identical.
- 45 tests, all pass.
- `verify_logs` on `formula`, `published` and `laminar`. Each differs only in the solver hash in its header, which the guard changed.
- My own solver, the second code on rows, and the first code restarted from second-code states.

## NOT CHECKED
- The primary papers, and the accuracy of the read-off Shur points.
- The sign replays, the row residual reading (not done by anyone yet), and the `mms`, `compare`, `extremes`, `guard` and `resume` logs. I read `compare` and `extremes` but did not rerun them.
- SST-VRC channel rows at the other four rotations in the second code.
- Uniqueness of the R3 states beyond 160 elements.

## DISCLOSURES
- **Shared scratchpad: possible loss of others' files.** The scratchpad turned out to be shared with other work.
  - I cleaned up with the patterns `run*.py` and `run*.out`, and also removed `own.py`, `old.py`, `old2.py`, `mysa.py`, `r10.py`, `s1.md`, `s2.md`, `t.md`, `__pycache__`, and `spalart.html` and `sst.html` in `tmr/`.
  - Anything there with those names that was not mine is gone, or was overwritten when I wrote mine. I did not list the matches first.
  - Please check whether another job kept files under those names.
- I stopped my own runs with `pkill -f` on `run4.py`, `run7.py` and `run8.py`. A process of someone else's with the same script name would have been stopped too.
- A read-only text search of the scratchpad was still running in the background when I finished.
- My worktree is removed. I changed no repository file and no other worktree, and opened none of the closed data.
- I solved scored rows off the record, after the table was published.
- I fetched NASA's two public pages. The earlier judge's labels were re-examined, and finding 1 goes against one of them.
