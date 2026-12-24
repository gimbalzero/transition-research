JUDGE REPORT  mode=GATE  item=B1D version 1 free shear  commit=9e282d98

**VERDICT: NOT TESTABLE as written.** The rule, solver, grids and run list are frozen and correct. What follows from the second code is open to two readings, and one path scores a failed comparison as agreement. Do not launch yet. The points are small, and a difference check is enough.

## FINDINGS

**1. [decides] A second code that returns NaN counts as agreement.**
- `not_run_by_second_code` tests `rel_difference > SECOND`, which is false for NaN.
- I put NaN on all seven rows of the test's invented records. `join` returned 0, published, showed no "not run" line, and all five free rows passed.
- The page says a mixing row with no second value is "not run". r = 0 has never been run in the second code, so this path is not excluded.

**2. [decides] What "not run" covers and how it counts is a fork.**
- *Which rows.* The page and tool drop the one row that differs. SPEC section 8 says "that flow and model **pair**" is not run. The frozen scorer's reading (`scoring.md`, item 14) is every row of the flow and column. If only mixing r = 0.6 differs, the tool still scores r = 0; under SPEC both go. The reported row r = 0.9 differing would also remove both.
- *How it counts.* The tool prints "Not run, and counted as not passed" and still gives "x of 115". SPEC section 5 says no family score is reported for a "not run" row. The page never states how the row counts. With one invented difference, the headline read "33 of 115" while the scorer's table below left F7 out.
- *What happens next.* SPEC says "not run until the cause is found and fixed". The page says "published once" and gives no route after that. A fault of the second code alone would become a permanent miss of the rule.

**3. [decides] A second code that fails on a jet or wake is not covered.**
- The page gives a consequence only for the mixing rows. The tool scores the jet or wake, prints "-", and drops the reason. I confirmed this with an invented failure.
- A missing `second_code` entry is also accepted without a word.

**4. [limits] Cut at the front: it meets the valid-states rule in substance, but the description is incomplete.**
- *Not an excuse for a clipped state.* The march runs outward from the axis. If a cut step starts at f < 0.01, the nodes that fix S and the 1% point are computed before it. Beyond the front, f = 0 satisfies the equation. No k, ω or other transported quantity exists.
- *The last step is missing from the count.* The solver also sets the first non-positive value to zero. "The one cut there is" and "up to 2e-3 in f^½" leave that out. Off the rows it removes up to **2.3e-2** in f^½ at 200 intervals and 1.1e-2 at 400.
- The tool stores this as `front` in the JSON, does not count it, does not test where that step starts, and does not print it on the page. In my cases the step started at f ≤ 1.6e-4, so it was harmless.
- *The sign test on f^½ is empty for jets.* It reads values already set to zero.
- *Coverage.* Only the accepted pair and the tighter solve are checked, not the finer grids up to 3200. This is acceptable for version 1, which predates the rule, but it must be said.

**5. [limits] "Refuses to start before the standard models" holds for `start` only.**
- `shard` runs all seven parts without that check. Shown with a stand-in process and the permission stubbed out. The permission file is then the only lock.
- `--after` accepts any file: uncommitted, sealed, or with every status "not run" (tested).
- SPEC section 9 says "in **and judged**". The page says only "published".

**6. [limits] The published page can be wrong or incomplete.**
- `join` works without `--others`. It then prints "0 of 115" for S-A, k-ω and SST and counts every row as missed by all three. Missing verdicts always count as misses in those two lines.
- The first-edition count is missing. SPEC section 13 requires it beside every second-edition count, and run 3's page has it.
- "All rows run" in the title is hard-coded, and so is "l and nu_t are not negative on any checked state".

**7. [minor]**
- `join` may be repeated and overwrites its output. It refuses only run 3's own directory.
- `same_as_run3` checks three files, not the page's table, and reads one run 3 record.
- `turbmom_b1d_v1_check.py` changed since run 3 (bfe35f6). The change concerns the machine class only, and the log is identical. The page does not say so.

## YOUR QUESTIONS

**(a) Yes.** All hashes in the page's table match, and all equal those at 19a3702. `rows.json` is also unchanged. SPEC gained only the two entries named. Both version 1 logs replay OK with `verify_logs.py` at this commit.

**(b) Wall and injection/suction: closed.** The list is 7 parts, 7 rows, 5 scored, and no command of the tool reaches another part. Start order: only partly enforced (finding 5).

**(c)** See finding 4.

**(d) The rule is legitimate and stated in advance, but incomplete (findings 1 to 3).** The second code is independent enough for numerics and formulas. It uses other variables and grids, and collocation for the mixing layer. It took its equations from the same page and uses the same first edge (xi_e = 3), so it tests neither the equations nor which branch is right.

My own off-row comparison, first code on 400 intervals against second code on 800:

| Flow | Source amplitude or r | Relative difference |
|---|---|---|
| plane jet | +1 and −0.4 | 1.3e-7, 1.0e-7 |
| round jet | +1 and −0.4 | 6.1e-7, 7.0e-7 |
| plane wake | +1 and −0.4 | 9.1e-8, 8.4e-8 |
| round wake | +1 and −0.4 | 4.4e-8, 4.0e-8 |
| mixing layer | r = 0.02, 0.1, 0.3, 0.45, 0.75 | 1.3e-4, 1.8e-4, 2.3e-4, 2.4e-4, 2.5e-4 |

- **No further off-row case for jets or the wake is needed before launch.** Something comparable does exist: check D in the committed log, with the source term on. The amplitudes above lie on both sides of the plain case, at least 1000 times inside the limit.
- The helper's mixing figure at r = 0.1 on 400 intervals agrees with mine. I did not repeat r = 0.05 or 0.01, nor its 800 and 1600 figures. The margin on 400 intervals is at least a factor of four.
- r = 0 itself stays untried.

**(e) Yes, it stays a check.** It writes no record, is tied to the record's hash, and requires the same value bit for bit. A mismatch blocks `join`.

**(f) Join: correct.** On invented free records the 112 wall answers stay byte for byte, the total is 115, the split is 50/65, and run 3's file is unchanged. The first-edition count is missing (finding 6).

**(g) Labels: honest.** They cover calibration, the upper branch, uniqueness and the domain. The scorer adds the free-shear text of SPEC section 13.

**(h) Clear for failed parts, machine faults and unconverged rows.** Not clear for second-code failures. A false alarm of the state check goes to the judge, which is right. In my off-row states there was none on any grid from 200 to 1600.

## CONDITIONS BEFORE LAUNCH
1. State, for every flow, what follows when the second code differs, fails, or gives no finite number. Include which rows it covers, how they count, and what happens next. This must agree with SPEC sections 5 and 8, and the tool must do the same, NaN and a missing entry included.
2. Describe the last-step cut correctly, test where it starts, and print it. Say that finer grids are not checked.
3. `join` must refuse unless all three standard models have verdicts on the rows compared. Add the first-edition count.
4. The three standard models' free-shear results must be committed and judged. `--after` must name those files. Do not call `shard` directly.
5. Tests for conditions 1 to 3, then a difference check. The permission names that commit.

## MAY CLAIM (once the conditions are met)
- The frozen version 1 code gives these spreading rates on its upper branch, inside or outside the limits.
- x of 115, final check not run, with calibration rows counted apart.

## MAY NOT CLAIM
- Evidence for the rule, prediction, blindness or accuracy.
- Uniqueness, or a passed domain test.
- That the second code confirms the equations or the choice of branch.
- That every grid solved was checked for valid states.
- A ranking of models on mixing r = 0 or 0.6.

## NOT CHECKED
- Any free-shear row, scored or reported, and the second code at r = 0.
- Any standard model's free-shear record, score or judge report.
- A real `start`, `check` or permission file, and the run-time estimates.
- The branch values against Result 50. I compared them only with `v1_beside_score.json`, where they match.
- Injection/suction.

## DISCLOSURES
- SPEC section 9 prints earlier free-shear errors of our rule, S-A and k-ω. I read them as part of the governing text.
- My off-row script printed S for source amplitudes +1 and −0.4 and for five mixing ratios. These lie on both sides of some rows' conditions, so they hint at the likely size of row values. I compared none with a target.
- My script used 3 processes, and the log replay ran beside part of it.
- The 19 committed tests pass.
- My worktree is removed and no repository file was changed. My scripts and the replay output are in `/tmp/claude-0/s/755704392552/scratchpad/jv1f`.
