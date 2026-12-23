JUDGE REPORT  mode=AUDIT  item=B1D run 3, version 1  commit=ee8a370
VERDICT: UPHELD WITH LIMITS
The scores are right and are the rule's own. The limits are on what the 11 other passes mean and on ranking the models.

**1. Counts: all rebuilt with my own scorer**
- 29/110, 18/45, 11/65; edition 1 26/112; 23/104 and 5/63.
- Answers equal records, except the two ruled rows. The scorer's tables reproduce.

**2. README table: every cell is right.** The calibration split is fair as worded.

**3. Order: correct**
- The ruling was committed at 18:43:44, and the one publish call came at 18:43:57.
- All 83 record hashes match the run list.
- First attempt: 104 rows have identical contents. The other eight are rotating-channel rows that had no solve.

**4. Own solver, written from version1_statement.md**
- Within 0.0003% of the finest grid on: channel 186, pipe 82,500, Superpipe 18f, annulus 0.5 and 0.99, curved R3, Couette 21,333, KKH CP1 (moving wall), CH15C, sink K 2.5e-6 (Re_θ).

**5. The four unconverged rows: fairly charged; none hides a pass**
- CPQS C12000a: the rule has no solution. The velocity difference jumps from 1.991 to 2.119, and 2 is needed. At the jump Re_τ is 0.6% low; the limit is 0.5%.
- Corenflos intermediate, fixed wall: no solution either. The bulk velocity jumps from -7.4% to +0.3% where the moving wall's stress vanishes. On the +0.3% side Re_τ is 7% high; the limit is 1%.
- Annulus 0.99, both walls: a fault of the correction test. My solver confirms the recorded values, which are 4.1% and 4.0% high; the limits are 1.7% and 1.5%.

FINDINGS
1. [limits] The README ranks version 1 "behind S-A and SST" on the 65, while page.md says "No ranking on small differences". The 65 include 13 rough rows it cannot run. On the 52 it can: version 1 11, S-A 14, k-omega 9, SST 11. The gap to SST is entirely rough walls.
2. [limits] Most of the 11 other passes are weak tests:
   - six Superpipe rows, all 1.3-4.4% low, limits 2.9-5.5%
   - one sink row, limit 18%
   - one Corenflos row, 4.8% off, limit 5.6%
   - only the three KKH passes have limits below 1%
3. [limits] "5 of 63" and "23 of 104" are mostly calibration rows: 4 of the 5 and 18 of the 23. page.md doesn't say so.
4. [limits] page.md explains only the annulus rows. It should not be read as if the two no-solution rows were numerical; those are failures of the rule's mid-gap switch.
5. [minor] The annulus sentence "not evidence that the rule misses" was right when blind. The opened values do miss.
6. [minor] `present` does not reproduce page.md: the annulus sentence was added afterwards. I found no note of this in launch3.md or the run README.
7. [minor] scores.md still prints "S-A: not finished" and the same for the other two. Three launch3.md boxes are unticked.

WHAT THE RESULT MAY CLAIM: "Version 1 passes 29 of 110 wall rows (S-A 26, k-omega 25, SST 18), but 18 of its passes are on its own 45 calibration rows; on the other 65 it passes 11, against 20, 12 and 14, and it cannot run 13 of those."
WHAT IT MAY NOT CLAIM: better than any standard model; blind or predictive; any success with rotation or curvature (0 of 27, as for all three models); a complete score.

NOT CHECKED: injection/suction and the sealed set (closed); free shear; the adapter was not rerun; full SHA256SUMS list (I saw only its first mismatches: files replaced after the ruling, and lock files not committed); limits and centres; own solves of rotating flows, open channel, Cheng and supersonic pipe. My worktree is removed.
