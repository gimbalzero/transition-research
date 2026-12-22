JUDGE REPORT  mode=AUDIT difference check  item=B1D row runner and adapter  commit=cb1f605

**VERDICT: UPHELD WITH LIMITS.** The runner, adapter and publish step do what SPEC section 4 now says. A scored run still waits for the solvers. One fault path stays open until their catch-all changes (finding 1).

I solved no row with an unmodified model and compared nothing with a target. Injection data and the sealed set stayed closed.

**What I ran**
- The adapter, scorer and version 1 tool tests with the real solvers (wall 2064aae, free 83867c2): 177 passed.
- A full wall-only run through the real commands, in scratch clones:
  - 17 cases by 3 models, with shifted inputs, changed model constants and invented centres. The curved channel and injection were left out.
  - The Newton fields were synthetic, and I added the log tags myself.
  - I used two "machines" and one kill mid-run, then merge, adapter and publish. All 51 parts came through.

## FINDINGS

**1. [decides, closes with the solvers] A fault outside `solve`, on one grid only, still changes a result with no trace.**

| Injected fault (off-row channel, perturbed S-A) | Result |
|---|---|
| Disk full on every save | MachineFault, no record |
| Saved files truncated | MachineFault, file removed, later attempts succeed |
| MemoryError in the solve | MachineFault |
| I/O error in the solve on 400 only | MachineFault |
| MemoryError on 400 only, outside `solve` (in `outputs`) | **record written; accepted pair moves from 200/400 to 800/1600; `refuse_faults` sees nothing** |

The page admits this gap. Only the solver's own `except Exception` can close it.

**2. [limits] Records are locked to the adapter's bytes.** After my run I added one comment line to `b1d_adapter.py`. All records were then refused, committed or not. So a harmless adapter fix after the run makes good records unusable, or forces a repeat solve. The adapter does not produce the numbers. Settle before the run what happens then.

**3. [limits] Free text reaches the blind file.** `failed_checks` and `attempts` are copied word for word. An invented entry "value 86.90 vs 79.0" appeared in it. The numeric fields are clean. The solver's texts must hold no value.

**4. [limits] `--ledger ""` bypasses the repeat check.** With the default list, a second solve was refused (exit 1). With an empty list it ran and wrote a record (exit 0). It is then listed only in its own directory. A second machine also cannot see the first one's list until the lists are merged.

**5. [limits] A held row's partner stays visible.** With KKH CP1 moving held, the fixed wall's value and pass were in the tables, and the force balance gives the other wall. The ruling is mechanical, so this offers no choice. It means "blind" holds for the file, not for the published tables.

**6. [minor]**
- A part still running is published as "machine fault: started and never ended (killed, or still running)". Do not publish while shards run.
- The scorer's "Column" line now lists every record hash (15,600 characters for 119 records).
- For Delta U+, smooth and rough shifts of 0.09 each are both accepted. SPEC tests each solve, so this complies.
- The held rule skips version 1, although SPEC says "a wall row". Settle that before version 1 runs.

## 1. EARLIER ITEMS

| Item | State |
|---|---|
| Must 1, faults | closed in the runner; finding 1 open in the solvers |
| Must 2, held rows named and released | closed |
| Must 3, check solves | closed in the runner: a stop below 25600 is refused. Solvers owe the rule |
| Must 4 and finding 5, missing correction | closed |
| Must 5, real fields, tags, unpatched path | open, solvers |
| Must 6, commit and repeats | closed, with finding 4. An uncommitted solver edit was refused |
| Finding 6, one-off | closed, with finding 4. No log is deleted |
| Finding 7, provenance | closed: tools hashed, and tags must name the row map and `b1d.py`. Opens finding 2 |
| Finding 9 | closed: other start's finer grids, inertial reason, `start` after wall-only. Free finer grids after a failed step 3: the runner refuses, so the solver must supply them. Rotating and CPQS start values unchanged; acceptable |

## 2. PUBLISHED FILE: UPHELD
- It shows held rows with correction and record hash, the reason for each missing family, "wall rows only; partial: …", failed checks, and faults with their repeats. The kill in my run was listed.
- Finer-grid labels are printed. A held row's own labels are withheld until its release.
- The frozen scorer's text is inside unchanged, compared as a whole twice. Its hash is still 64b34a73…. SPEC, both row files and `bands.json` equal main.

## 3. RULINGS AND BLIND FILE: UPHELD, with findings 3 and 5
- "Accept" at shift 0.0999 is taken. At 0.1, 0.5 and "inf" it is refused. "Unconverged" at 0.05 is refused.
- After one added space in the record, the ruling is refused as "about another record".

## 4. REPEATS: UPHELD, with finding 4

## 5. GOOD RESULTS REFUSED?
- None in the end-to-end run. A row that never converged up to 25600 is accepted.
- Four cases to watch:
  - finding 2;
  - a failure recorded at grid 51200 (doubled domain) is refused, so the solver must record the checked grid, 25600;
  - new free-shear failure texts stop the part;
  - an exact tie in the ambient test is refused.

## TO SHOW WITH THE REAL SOLVERS, ALL OFF-ROW
1. `run_case` gives `newton_correction`, `newton_shift` and `failed_checks`. The shift is per solve, in step-2 limits, and covers accepted grids, check solves and finer grids. One solve is recomputed independently.
2. A failure forced on one grid goes on to the next grid and is listed: tight, sink ambient, sink domain; free level 0, ambient, domain, tight. For Delta U+, smooth and rough move together. Free finer grids are present after a failed step 3.
3. The same failure forced on every grid ends "unconverged" at grid 25600, and the adapter accepts it.
4. My last fault (outside `solve`, 400 only) ends the part, in both solvers.
5. No text in `failed_checks` or `attempts` contains a value.
6. The committed, tagged logs are read by `read_logs` unedited.
7. One unpatched pass of the real commands through to `scores.md`, with one case per wall flow and all three models. SST on the curved channel may be shown separately.
8. For free shear: the same on mixing r = 0.3 and perturbed jets and wake.

For the wall-only run, only the wall parts of this list are needed.

**MAY CLAIM:** saved-solve, disk and memory faults inside a solve no longer become a status; held rows cannot be released against their recorded shift; the published file holds the frozen tables unchanged.

**MAY NOT CLAIM:** that every machine fault is caught; that repeats cannot be hidden by someone who switches the list off; that the solvers meet the new SPEC text.

**NOT CHECKED:** two physical machines; the curved channel and injection end to end; free shear beyond the tests; the correctness of the Newton fields, which do not exist yet; version 1 beyond its tests. My worktrees and clones are removed; scripts `q1.py`, `q2.py` and `setup.py` remain in /tmp/claude-0/s/755704392552/scratchpad.
