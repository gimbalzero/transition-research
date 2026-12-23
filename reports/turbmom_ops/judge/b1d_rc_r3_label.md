JUDGE REPORT  mode=GATE  item=B1D side columns, R3 concave label  commit=bc50a667

VERDICT: OPEN WITH LABELS. The helper may make the one script change below, test it on invented records, commit it and open once, without a further round.
One-sentence reason: the record is an ordinary "unconverged" under SPEC. The fault was my label, which put both curved R3 rows under "one start has a pair" without checking them separately.

**1. THE LIST: CONFIRMED**
- I reran `tools/b1d_rc_pairs.py`: the output is identical to `rc_pairs.txt`, with 54 rows and one misfit.
- My own count, from the raw fields with my own limit test, agrees row by row in number:

| column, flow | starts with a pair: 2 | 1 | 0 |
|---|---|---|---|
| S-A-RC, all three flows | 27 | 0 | 0 |
| SST-VRC, rotating channel | 0 | 0 | 12 |
| SST-VRC, rotating pipe | 4 | 0 | 1 |
| SST-VRC, curved channel | 8 | 1 (R3 convex) | 1 (R3 concave) |

- All 32 record hashes still match the sealed list.
- From the listed attempts, R3 concave converged on 800 and 1600 intervals in both starts, and also on 12800 in start 2. The only successive pair, 800/1600, did not agree.

**2. THE CONCAVE ROW** (`curved_channel.Cf_concave.R3.Re87000`, SST-VRC)
- **SPEC status: "unconverged".** Section 4: a start is unconverged if no grid up to 25600 passes, and either start failing decides the row. Both fail here.
- **Printed:** status "unconverged"; no value, error or start values.
- **Exact words:** "Unconverged: no accepted pair in either start up to 25600 intervals. The iteration converged on some grids, but no two successive grids agreed."
- **Keep the other labels:** vorticity-production note, "solved with the matrix guard", "no Dean cells", "repeat; first attempt broke off", and any failed checks.
- **Do not use "possibly a coarse-grid state" here.** No start has an accepted state to name.

**3. THE CONVEX ROW: its label stands, unchanged**
- SPEC judges each row on its own quantity with its own limit, and says two walls of one case may differ in status. The same solves can agree for one wall and not for the other.
- The run list and the attempts put its one pair in start 2, on 800/1600.
- "Possibly a coarse-grid state" is well supported here. The list gives its finer-grid case as "moved, or no finer grid solved". Start 2 did converge on 12800, so by the code's rule the value must have moved beyond the limit there. This is an inference; I did not read the label.
- The script already prints the finer-grid label beside it. Keep that.

**4. WHAT ELSE RESTED ON "ONE START"**

I inferred it from the sign check's "3 of 3 solves", which counts the part, not each row. Corrections to my two reports:
- **First report, finding 2:** "one start has no accepted pair" holds for the convex row only.
- **First report, finding 4:** 14 of the 15 rows have no accepted pair in either start, not 13. "Possibly a coarse-grid state" fits one row, not two. For the concave row, too, "b yes" is empty.
- **First report, label "SST-VRC, curved R3 (2 rows)":** convex row only. The concave row gets the words above.
- **Second report, ruling 2:** I said the curved R3 labels printed right. My invented records gave both rows one pair, so that test could not find this.

Nothing else changes: not the integrity ruling, the sign ruling, the held row, the residual criterion or the free-shear ruling. The page's corrected sections 12, 13 and 15 are right.

**5. THE FIVE CHANGES AT 88eaac03: DONE**

| change | result |
|---|---|
| 1. release for one row, column and record hash, shift checked again | done; a wrong hash or a large shift is refused; other held rows still print "held" |
| 2. finer-grid case worked out without the hold; table and words | done, one small gap below |
| 3. "not confirmed by finer grids" on laminar rows | done |
| 4. start values only for turbulent rows with a value and for "not unique" | done |
| 5. sentence in section 14 | done |

- (minor) If the released row came out "unconverged" or "not unique" and its finer grids moved, the script would leave out "not confirmed by finer grids". The finer-grid label itself is still printed, and an unconverged row shows no value. This does not block opening. The helper may add the words in the same commit.
- (minor) For any "not unique" row the script adds "possibly a coarse-grid state". That is cautious and allowed.
- **A second refusal is unlikely.** The refusal came after the records, `breakdowns.json` and both score files had been read. The value-free list then ran the labelling step on all 54 rows, and only this one failed. What remains is formatting, which the tests cover. The 17 tests pass.

**THE ONE CHANGE**
- For SST-VRC, R3 concave, with a pair in 0 starts: status "unconverged" and the words of ruling 2.
- The "one start" label applies to the convex row only. Any other count for either row must still be refused.
- Test on invented records: concave with 0 pairs prints it; concave with 1 and convex with 0 are refused; convex with 1 is unchanged; no number is printed in any of these.
- Commit, then open once and publish what is printed. If the script refuses again, stop and come to me. After any value has been seen, nothing in the script may change.

WHAT THE RESULT MAY CLAIM for R3 with SST-VRC: this solver gives no converged answer for either wall.
WHAT IT MAY NOT CLAIM: that the model has no solution there, or two; that the concave row has a coarse-grid state; or that either row is a miss of some size.

NOT CHECKED: any value, status, correction or finer-grid label in the records; the table made from the real records; the change above, which does not exist yet. My count read values inside the script only to apply the limit test, and printed counts.
The worktree is unchanged and my scratch files are removed.
