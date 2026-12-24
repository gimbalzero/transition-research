JUDGE REPORT  mode=AUDIT comparison  item=B1D accidental run 110057307d49 against run 1  commit=4b37dd1

**VERDICT: UPHELD. The two runs agree exactly; no row becomes "pending".**

**Fixed before opening:** any unequal number, grid, label, status, input or solver hash counts as a difference, sized against the step-2 limit. Times, run id, commit and runner hash are only listed.

**Seal**
- The tar's hash matches the list. That list is identical at c949fc6 (11:59, before launch), f093d80 and b6a8a2c.
- The tar holds only plain files and folders, with no unsafe paths. All 72 file hashes match.

**24 finished parts**
- 1080 numbers were compared: every grid, both starts, tighter solves, finer grids, corrections, inputs, centres and bands. **There are 0 differences**, so the largest is 0 step-2 limits.
- My own status calculation gives 0 changes.
- The run-list lines equal the first 52 official lines.

**Code**
- `b1d.py`, the row map, `rows.json` and the pinned package list are identical in both runs.
- The runner differs only by the permission lock (62 lines), which solves nothing.

**Expected differences:** commit, runner hash, run id, times, and processor label.

**4 unended parts**
- S-A Superpipe 11f left six saved solver files. I did not open them, because they are Python pickles. They probably hold intermediate solutions.
- S-A Superpipe 8f, k-omega pipe Re1972 and k-omega open channel Re541 left only a start line and an empty lock.
- None left a record.

**Could a value have been seen?** Not from the shard logs. I read all four in full: they hold the command line, "written" lines and a numerical warning. Their last lines match the session's statement. The records did hold values, and only the session's statement says they were not opened.

**Findings**
1. **[minor]** The processor label differs: 2.10 GHz then, 2.30 GHz in the official run. The Python path differs too. The results are still identical.
2. **[minor]** The four unended parts cannot be compared.

**MAY CLAIM:** the official run repeats the accidental one exactly on all 24 finished parts.
**MAY NOT CLAIM:** that this independently confirms the solver, since it is the same code; or that nobody could have read the records.

**NOT CHECKED:** the pickle contents; the session's displays beyond these files; installed package versions in either run.

No row was solved, no repository file changed, and my temporary directory is removed.
