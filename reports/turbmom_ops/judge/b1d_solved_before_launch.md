JUDGE REPORT  mode=RULING  item=B1D rows solved before launch  commit=8fa7cb4

**VERDICT: the first scored run may go ahead, WITH LIMITS.** The accident must be declared, and conditions 1 to 5 below met. It does no harm I can find, provided no value was seen.

**What I checked**
- By commit times, the ruling on 39a2ce0 (833d7aa, 11:44:32), b29afa2 (11:44:34) and 8fa7cb4 (11:45:11) all precede 11:46.
- The three solver files at 8fa7cb4 are those of 39a2ce0, and its `runs.jsonl` is empty.
- By reading, the runner prints no solved value.
- I could not see the run or the helper's session. "Nobody saw a value" is therefore a statement, not a finding.

**1. Harm**
- **Little to gain from a leak.** SPEC section 9 already lists SU2 results of these models for all F1 and F2 rows. The run was never blind, and may not be called so.
- **The solver file was judged, but is not yet qualified.** Its logs still had to be rerun on that file.
- **Changes after 11:46:**
  - Runner, adapter or publish: allowed if the judge reads the diff and it leaves solves, grids, tolerances, limits, statuses and row choice alone.
  - Solver, row map, scorer, SPEC limits or rows: only for a cause shown without these rows, judged, and declared as made after they were solved.

**2. The accidental run**
- **Declare it before launch** in `launch1.md`: time, cause, commits, run id, parts written and started, file names with sha256, who had access, and the helper's statement of what its commands displayed.
- **Copy its run-list lines, unedited, into the official `runs.jsonl`.** The official run then uses `--repeat-of 110057307d49` with the reason. Otherwise the published file would say "None in the run list" under "Rows solved more than once". The "`runs.jsonl` is empty" tick becomes "holds only these lines".
- **Keep it** unopened and unchanged, somewhere that outlives the scratchpad. It is never scored, merged or used to fill a gap.
- **Compare it once**, by a judge, after `scores.md` is committed. Compare solved numbers and statuses, not file hashes, because records hold times.
- **Fix now: the official run stands whatever the comparison shows.** Nobody chooses between the two.
  - Same files and processor class: identical numbers expected.
  - Any difference is reported.
  - A changed status, or a difference above the step-2 limit, makes those rows "pending". The cause is then found without targets. If it is a fault, every column it touches is rerun and both results stay.

**3. Labels**
- No status or score label on the rows.
- The published file must list them as solved more than once, with the reason, and carry one sentence on the accident at the top.

**4. Before launch**
1. `--run-rows` is no barrier, since test scripts carry it. The refusal must sit in `part`, where every route solves, and cover version 1 and free shear.
2. It must recognise the frozen rows by content, not by file location.
3. The permission must name the commit, models and output directory, and must not work in a clone. A token that is merely committed would be copied with the repository.
4. Show, in a committed test with the solver stubbed, that `start`, `shard` and `part` refuse frozen rows without it, also in a clone. The judge reads that diff.
5. Test scripts stop at the first error and check that the rows are off-row before any solve command.

Calling `run_case` directly bypasses the runner. That stays a rule for people and must be written down.

The other open ticks in `launch1.md` still apply.

**MAY NOT CLAIM:** that these rows were first solved in the official run.

**NOT CHECKED:** the run's files, shard logs and part list; the helper's outputs; `--repeat-of` with imported lines (read, not run); tests at 8fa7cb4. No row solved, nothing changed.
