JUDGE REPORT  mode=GATE last diff  item=B1D row runner  commit=3527e1b

**VERDICT: FROZEN WITH LIMITS.** The tools may be used for the S-A and k-omega wall launch once the ticks in question 7 are met. No code change is required. Findings 1 to 4 are limits to accept in writing; fixing one changes a tool file and needs another diff reading.

3527e1b changes only the free-log tag pattern, its test and `adapter.md`; the runner is as in f899a64.

## FINDINGS
1. **[limits] The lock compares numbers exactly.** Row files re-saved with rounded inputs get through, although the answer would be practically the frozen one:

| Change to the inputs | Wall rows not recognised (of 114) |
|---|---|
| key order, extra key, new id, band or centre | 0 |
| 12 digits | 22 |
| 6 digits | 36 |
| shift of 1e-6, last bit, numbers as text | 114 |

2. **[limits] A leftover permission file stays valid** for the same checkout, commit, models and directory.
   - `part` called directly on a finished part solves it again and overwrites the record, without asking. `start` and `shard` skip it.
   - If the run directory is deleted and the launch command repeated, the 24 accidentally written parts are solved again. The other parts I tried were refused.
   - Both cases stay in the run list.
3. **[limits] Four accidental parts never ended.** They are S-A Superpipe 8f and 11f, and k-omega pipe Re1972 and open channel Re541. If the official run never started them, the adapter would call them machine faults and allow publication. Check that all four have official records.
4. **[limits] The sink hold has a gap.** If H is accepted and Re_theta never is, with failed checks listed, H is not held. The wall solver can lose a mark there too. Read such records by hand.
5. **[minor]** The permission does not separate wall from free shear. The branch's `launch1.md` is older than main's.

## Q1. EARLIER FINDINGS
| Item | State |
|---|---|
| 1, model choice | closed; `start` and `shard` have no default |
| 3, runner locked to records | closed if the file stays unchanged through SST and free shear |
| 4, running check | closed on one machine (by reading, tests); other machines stay unseen |
| 5, minor points | closed |
| Publishing rules | together: enforced. "Once" is not enforced, but every call is listed in the file |

## Q2. THE LOCK
All solvers were stubbed first.
- Without permission, all 285 reference parts and 90 version 1 parts were refused, as were `start`, `start --v1` and `shard`.
- With permission, each of these was refused: another model, directory or commit, a shortened commit, another checkout named, and a clone.
- No case in the committed solver case files is a frozen row.

## Q3. NUMERICS
**Yes, nothing that decides a result changed after the accident.** The three wall solver files equal 39a2ce0, and the scorer hash and SPEC are unchanged. After 8fa7cb4 the runner gained only the lock. The adapter gained the sink hold, which only withholds rows. The free-shear record handling changed at 92f88c7, before the accident.

## Q4. RUN LIST
- The 52 lines hold no value: 28 starts and 24 written, with ids, times, machine, rows and hashes. All 24 hashes match the sealed list.
- `--repeat-of` works: refused without it, accepted with it, and recorded on the 24 written parts only.
- The sentence at the top and the repeat list are shown by the committed test, which passes.

## Q5. SINK HOLD
It works as worded: both rows are held, and the blind file carries no value. See finding 4 for the gap.

## Q6. FREE SHEAR
**By reading, final.** The runner handles every ending I found in 2ffc6a8b. The r = 0.3 results are the helper's statement only, so commit that log before free-shear rows are solved. The tag fix works: `compare`, `exact`, `mms`, `mms3`, `mms_limiters` and `serr` are accepted unedited. Their contents were not judged.

## Q7. REMAINING TICKS, OTHER THAN THE WALL LOGS
1. Findings 1 to 4 are accepted in `launch1.md`. Main's version of that file is used.
2. The helper's statement of displayed output is added there. I cannot confirm it.
3. The launch commit is fixed, with tool files identical to 3527e1b. The permission names its full hash. A later commit in that checkout blocks a resume.
4. `runs.jsonl` has 52 lines; no rulings; `publishes.jsonl` is empty.
5. Clean checkout, pinned packages, one processor class, one thread.
6. The `adapter.md` commands are used with `--repeat-of`.
7. The permission file is written last and removed after the run.

For information, 16 of the 25 wall logs on the solver branch now carry the final `b1d.py` hash.

**MAY CLAIM:** the accident as it happened would now be refused.
**MAY NOT CLAIM:** that no route can solve a frozen row; direct solver calls and rounded inputs can.

**NOT CHECKED:** the accidental files; the helper's session; `start` with a real solver; several machines; CI. Tests: 134 passed, 2 skipped at 3527e1b; the version 1 tests passed at f899a64. No row was solved; my worktree and clones are removed.
