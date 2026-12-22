JUDGE REPORT  mode=GATE  item=B1D launch 3 (version 1)  commit=b667362

**VERDICT: NOT TESTABLE as written.** The launch command would also solve free shear. Do not launch.

**1. Hashes and logs: closed.**
- `b1d_v1.py` is 743708f953fc, `sigma.py` a71047f9ad9d.
- I replayed both logs at b667362: 190 and 29 lines, all identical. I called the scripts directly, not `verify_logs.py`.

**2. Wall only**
- **[decides] `start --v1 --wall-only` ignores `--wall-only`.** In `tools/b1d_run_rows.py`, `all_parts` returns every version 1 part when `--v1` is set. I called it without solving: 90 parts either way, 83 wall and **7 free shear**. The permission file cannot tell them apart, and the adapter's `--wall-only` then refuses the records.
- The row counts are right: 97 solvable, 13 cannot run, 2 left out. Two reported Corenflos rows are also solved; the page omits them.
- Wall first is acceptable under section 9 if the register marks version 1 "incomplete" until free shear is run with the same files.
- **[limits] Old text is still printed** (tested with invented records): "69 of the 108", "25 centres", "106 of the 108". The version 1 text says "of 117" and "50 calibration rows".
- **[limits] `scores.md` omits the version 1 text.** It goes only to `.beside.md`.

**Above the table:** SPEC section 13's fixed text; the version 1 text, corrected to the wall counts below; the register's version count and M.

**3. Rules**
- **[decides] Wrong denominator.** Rule 6 says "x of 115", which includes five unsolved free-shear rows. The scorer prints "of 110". Wall only is **x of 110**.
- **45 calibration wall rows is right.** The other 65 are 52 solvable and 13 cannot run. The scorer labels none of the 45, so the split must be given by hand.
- **[limits] Rule 4 is broken by the adapter.** For version 1 it prints pass counts and grid values to the screen. Send its output to a file, unread.
- **[limits] Missing from the page:**
  - the edition 1 count (section 13);
  - passes on rows a standard model fails (section 9), which the tool cannot give when version 1 is published alone;
  - the register and M.
- Nothing favours our rule on purpose. "Of 115" would understate its pass rate.

**4. Launch?** Not yet, even though the replay passes. First:
1. A launch route shown, without solving, to list exactly the 83 wall parts. A changed runner needs a difference check.
2. "x of 110", with the 45/65 split.
3. The missing items and the text above the table.
4. Adapter output unread.
5. The two reported rows named.

**NOT CHECKED:** run 1 and run 2 results; the SST audit's content; any version 1 row, target or injection data; the launch3.md edit made after b667362.

My worktree is removed; no repository file was changed.

---

JUDGE REPORT  mode=GATE  item=B1D launch 3, difference  commit=8ed06b8

**VERDICT: FROZEN WITH LIMITS. It may launch after the two wording changes below, without another round.**

**Confirmed**
- Runner, adapter, publisher, scorer, solver files and both logs are unchanged since b667362.
- **Route:** `list` gives 83 parts, 112 rows, 110 scored. The four shards cover each part once, all wall. No command of this tool reaches free shear or injection/suction.
- **Lock:** without a permission file all 83 parts are refused.
- **Counts:** on invented answers `present` gives 110, split 45 and 65. "Cannot run" counts as a miss.
- Points 2, 4 and 5 are closed.

**Limits**
1. A held row leaves the count, as SPEC wants, but the denominator then shrinks (109 in my test). A machine fault does the same, and `present` does not name it. **Publish only if it says "of 110".**
2. In the comparison rows, a standard-model row without a verdict counts as a miss. Check that all three have 110 verdicts.

**Words to change in `present`**
- "and the calibration rows set the constants" is wrong: only channel and pipe did. Write: "the constants were fitted to, or the form was chosen with sight of, the 45 calibration rows".
- After "logged screens" add: "(counted from 2026-12-22 only)".

Launch from the commit holding exactly these changes; the permission names that commit.

**NOT CHECKED:** `present` on the real run 1 and run 2 answers; a real `start`; any version 1 row.

---

JUDGE REPORT  mode=GATE  item=B1D launch 3, repeat  commit=c5f5328

**VERDICT: FROZEN WITH LIMITS. The run may be repeated once, in full, then published.**

1. **Cause: right.** With a stand-in solver, the old file leaves exactly those eight rows without a solve. It is a tool fault, shown without targets. My earlier checks missed it too.
2. **Repair: right.**
   - 88 of all 90 parts (81 of the 83 wall parts) are identical in case, start and limits.
   - The two rotating-channel parts now make three calls each. They differ only in starting friction velocity; the old call is among them.
   - One start per row from its own reference is what section 4 asks. All 119 planned rows get a record.
   - The new test covers this. I found no other gap.
3. **Tests: not loosened.** The golden hash is unchanged; 102 of 115 is right for edition 2. All 43 pass.
4. **Repeat: yes**, with `--repeat-of fec9d1a02b96` and a non-empty `--reason`. The run list holds 83 starts and 83 written, without values. Solver, runner, adapter, publisher and scorer are unchanged.

**Limits**
- [limits] The page gives no consequence if the comparison fails. Add: "The repeat stands whatever it shows; a difference is reported, and those rows are pending until the cause is found without targets."
- [limits] It covers 104 of 112 rows. The eight have no earlier value.
- [minor] Records do not hash `b1d_v1_rows.py`; the commit identifies it.

The launch commit may add only that sentence; the permission names that commit.

**NOT CHECKED:** the sealed values (not opened); your statement that none was displayed.
