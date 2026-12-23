JUDGE REPORT  mode=GATE  item=B1D side columns S-A-RC and SST-VRC, opening  commit=00cb3bc1

VERDICT: NOT YET. Two small things are missing: a value-free held check, and a table script that prints the rulings. No row needs solving again.
One-sentence reason: SPEC section 4 sends every row with a Newton correction above 1e-5 to the judge before any comparison is shown. The page never says whether a row is held, and an off-row neighbour of the disputed row exceeds that limit by 17 orders of magnitude.

FINDINGS

1. (decides) **The held check is not reported for any row.**
   - `baseline_rc.md` mentions "held" once, at line 140, and only for off-row stand-ins. Section 13 and `rc_holes_check.txt` say nothing about it. `tools/b1d_rc_holes.py` does not read `newton_correction`.
   - My off-row solve of SST-VRC (rotating pipe, Re_b 1.2e5, N 3.5, start 1) was laminar: max mu_t/mu was 2e-40. Lambda was within 7e-7 of 64/Re on the accepted grid.
   - Its Newton correction was **4.2e12**, against the limit of 1e-5. The tighter solve failed on 400 and 800 intervals, and the accepted pair was 800/1600.
   - `b1d_rc_table.py` would print "held" with no value, so nothing would leak. But the ruling would then come after the other rows' comparisons are shown, and the table would have to be made twice.
   - These neighbours were not held (corrections at most 1.6e-8, both starts, all laminar):
     - S-A-RC pipe at N 1.2 and 3.5
     - S-A-RC channel at Ro 2.4
     - SST-VRC pipe at N 2.2

2. (decides) **The table script does not carry the rulings.** By reading `judged()` and `main()`:
   - It prints nothing from section 12's check.
   - For `sst_vrc_013` (curved R3, two rows) one start has no accepted pair. The script would print the other start's value beside "unconverged".
   - S-A-RC carries no source label (`CARRIES["sa_rc"] = None`), although its primary paper was not read either.
   - It prints "pass" and "fail" and counts them, for columns that are never scored.
   - It has no test, and no judge's report on it was found.

3. (limits) **"Stands" does not mean turbulent or right.** The check never looks at mu_t. Off the rows, S-A-RC is laminar at N 1.2 and 3.5 and at Ro 2.4, and SST-VRC at N 2.2 and 3.5. So "27 of 27 stand" may include laminar rows.

4. (limits) **"Possibly a coarse-grid state" is the wrong name for 13 of the 15 rows.** The six rotating-channel cases (12 rows) and pipe N 1 have no accepted pair in either start, so there is no state to name. For them "b yes" is empty. The name fits only the two `sst_vrc_013` rows. This narrows my earlier rule (a).

5. (minor)
   - `rc_run/SHA256SUMS` lists 46 files that are not in the repository under those names, so `sha256sum -c` fails. Two of them are present as .gz and the run list sits one level up; those three match. The rest are saved solves, `.runs` files and `out_id`.
   - `breakdowns.json` was added by hand later (00cb3bc1) and is not in SHA256SUMS.
   - The third restart has no note in the run list naming the saved solves, unlike the first two.

RULINGS

**1. Frozen, true and verified: FROZEN WITH LIMITS.**
- **Order:** equations, constants and choices were committed before the launch at 214ddad. The only later solver change is the guard.
- **Equations:** I re-derived N by hand for the channel, the curved channel and the pipe with solid-body swirl. All agree with section 4, signs included. The factor in the code matches the page.
- **Shown:**
  - manufactured solutions for both models
  - two codes within 0.007 % in turbulence, up to Ro 1.90 and N 0.97 (S-A-RC) and N 1.84 (SST-VRC), and on curved channels
- **Only partly shown:**
  - Both codes share one author's factor.
  - The published comparison is one low-Re S-A-RC channel, read off a reprint.
  - SST-VRC has no published comparison. On the rotating channel neither code converges.
  - Neither primary paper was read.

**2. Run integrity: UPHELD.**
- All 32 record hashes match SHA256SUMS, `rc_record_hashes.txt` and the run list. All committed logs match.
- 29 records are at 214ddad and 3 at 723cddba.
- The three failed events have `fault` false and the exact error the rule names. Each part was repeated whole, once. Restarts were machine faults and are logged.

**3. Signs: enough to open.**
- This meets SPEC's rule for runs already sealed. For the 7 parts with no accepted solve there is nothing to check, and no value may be printed.
- Finer grids were not sign-checked. Say so.

**4. `sst_vrc_010` (pipe, N 4).** SPEC says a finer-grid label does not change the status. Fixed now, before the label is known to me:
- **Held:** it comes to me first.
- **Only "finer grid failed", and at least one finer grid solved within the limit:** the SPEC status stands, with the label.
- **"Moved more than the limit", or no finer grid solved:** print the SPEC status with "not confirmed by finer grids; possibly a coarse-grid state", and no value or error.
- If the status is laminar, there is no value in any case.

**Residual reading:** it can follow the opening. SPEC does not ask it of sealed runs, and the off-row readings show no false convergence. Two conditions:
- Its criterion for the rows is committed before opening. It must include the pipe's round-off swirl `w`, which fails the present criterion by construction.
- A row that fails later is marked, never solved again.

**5. Free shear: UPHELD.**
- I checked the steps: S = W, N = 0 because a diagonal matrix meets an off-diagonal one, so fr1 = 1. Where the shear is zero, production is zero too. The log replays OK.
- It holds for the thin-shear-layer equations only. Print the parent's value once, as the parent's. It is not a second pass.

WHAT IS MISSING, EXACTLY

A. A committed, value-free list over all 54 record rows, with the record hashes:
   - held, yes or no
   - if held, whether `newton_shift` is below 0.1, yes or no
   - for 010 only, which of the three cases above applies

   Every held row comes to me before the table.

B. The table script changed as follows, tested on invented records and committed before it reads a real one:
   - the labels below
   - no start values for rows without an accepted pair in both starts
   - "inside the limit" and "outside the limit" instead of pass and fail
   - held rows named above the table

C. The residual criterion for the rows, committed.

If A shows no held row and B and C are done as written, the records may be opened once without another ruling from me.

LABELS, WORD FOR WORD

- **Above the table:** "Side columns, never scored and not ranked. They show what two published rotation and curvature corrections do in this solver. Not blind: these rows' data were known. No equation residual has been read on these records. 'Stands' means only that the grid and start checks agree; it does not mean turbulent or correct. Finer grids were not checked for signs. A false state shared by both starts on every grid to 3200 is not excluded."
- **S-A-RC:** "S-A-RC, from NASA's page; primary paper not read; compared with one published low-Reynolds-number rotating channel, read off a reprinted figure; no published comparison for the pipe or the curved channel."
- **SST-VRC:** "SST-VRC, from NASA's page; no published result reproduced; primary paper not read."
- **SST-VRC, rotating channel (12 rows):** "Not converged to 3200 intervals; SPEC's 25600 not tried. Off the rows, at Ro 1.0 and 2.2, a second code does not converge either, though it does without the correction."
- **SST-VRC, pipe N 1:** "Unconverged: no accepted pair in either start up to 25600 intervals."
- **SST-VRC, curved R3 (2 rows):** "Unconverged: only one start has an accepted pair; possibly a coarse-grid state. No value is given."
- **Laminar rows:** "Laminar: the correction removes the turbulence here; no turbulent answer to compare."
- **Turbulent rows above the compared rotation:** "No turbulent two-code comparison at this rotation."
- **Keep:** "solved without the guard" or "solved with the matrix guard", "no Dean cells", the vorticity-production note, and "repeat; first attempt broke off".

WHAT THE RESULT MAY CLAIM: for each row with an accepted turbulent pair in both starts, what this implementation gives beside its parent; and where it is laminar or gives no converged answer.

WHAT IT MAY NOT CLAIM:
- a rank, score, family mean or headline
- that rotation corrections work, or fail, in general
- that SST-VRC has no solution, or two solutions
- that an unconverged or laminar row is a model error of some size
- that "27 stand" means 27 good results
- anything about Smirnov & Menter's own strain-based model
- any new pass on free shear

WHAT I RAN (one core)
- Tests: 29 passed.
- `verify_logs`: `free` OK. `formula` and `laminar` differ only in the solver hash in the header, which the guard changed.
- The value-free check, rerun: output identical to the committed file.
- Hash and run-list comparison, and the off-row solves above.
- F3 rows are identical in the first and second edition of the limits.

NOT CHECKED
- Any value, status, label or held flag in the records. The logs beside them and `breakdowns.json` were hashed or listed, not read.
- The 25 sign replays, and the `mms`, `compare`, `extremes`, `resume`, `guard`, `residual` and `published` logs: read or cited, not rerun.
- The table script was read, not run.
- SST-VRC near N 4.6 (stopped unfinished after more than ten minutes), and start 2 at N 3.5. So I do not know whether 010 itself is held.
- Both primary papers and NASA's page. My agreement with the published form rests on the earlier gate and on memory.

DISCLOSURE: my scripts loaded the records to hash them, to read `provenance.commit` and to rerun the yes/no check. They printed nothing else from them. My off-row cases are close to rows, so their laminar outcome suggests what some rows will show.

*Corrected later by the same judge on the curved R3 rows: [b1d_rc_r3_label.md](b1d_rc_r3_label.md).*
