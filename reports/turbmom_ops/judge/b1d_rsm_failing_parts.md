JUDGE REPORT  mode=AUDIT  item=B1D SSG/LRR-omega two failing parts  commit=65a64bc2
(third part added at d64eaca4: sink/supersonic part 7)

VERDICT: NOT UPHELD as "resting on solved states" for Couette-Poiseuille CP3 (2 rows) and sink K = 1.5e-6 (2 rows). The rotating pipe row's accepted grids are not touched by its failing solve. All five rows stay pending, and counts stay withdrawn, until the value-free check under question 3 is done **for every part**.

One-sentence reason: off the rows, the same signatures belong to converged but false coarse-grid states with a hole of collapsed turbulence; their outputs are wrong by percents to factors, most pass the residual reading, and one passed the 100/200 pair test.

FINDINGS

1. (decides) **The nodes sit in a hole, not at a wall or a zero crossing.** "Terms" is a node's |J||q| over the column's largest.

| part | terms at the failing node, committed | same place, normal off-row state | off-row false state |
|---|---|---|---|
| rotating pipe, node 88 of 100 | 1.1e-11 (R13) | 0.6 (R13) | 4e-11 (R13), k/k_max 8e-12, residual 5e-6 |
| CP3, node 56 of 100 (mid-gap) | 2.1e-9 (R22), 1.2e-9 (R33) | 0.5 | 1e-8 at the lowest node (55), R22 |
| sink, node 178 of 200 (89 %) | 1e-11 (R22) | 1e-4 | 5e-12 to 3e-11 on 100 cells, at 83 to 87 % |

   - Sink: this is the outer edge of the layer. In the off-row hole I examined, k is 1e-4 of the ambient value and omega is 5e-3 against 10 outside. That is the same region as k-omega's false states, but here every variable is positive, so the sign check cannot see it.
   - That the rows' own states are such holes is an inference from the committed diagnostics. I opened no record.

2. (decides) **Such states are wrong, and "the quantity moves by 1e-13 %" does not test for them.** Newton simply converges further onto the same false state.
   - Couette-Poiseuille (Re_w 3000, P 0.0014 and 0.00126, own-wall starts): a hole on 100 or 200 cells in 6 of 12 grid sequences. The fixed wall is off by about 10 %, the moving wall by a factor of 3 to 5. Three sequences still had it at 200 cells, none at 400.
   - Sink (K 1.44, 1.55, 1.6e-6, tenfold start): 6 of 15 sequences on 100 cells, with H up to 9 % and Re_theta up to 12 % off. None at 200 cells, whereas the row's failing solve is at 200.
   - Rotating pipe (Re_b 1.3e5, N 0.35, tenfold start): one case on 100 cells; lambda changes by 78 % on going to 200.

3. (decides) **The pair test can accept one.** At P 0.00126, start 1, the false states on 100 and 200 cells differ by 1.3e-4 and 4.1e-4. The pair limit is at most 1e-3, and tighter if w/5 is smaller. The residual was 3e-11 or less. At 400 cells the values jump by 14 % and 81 %.

4. (decides) **The residual reading does not detect holes.** Most of those I found have residuals of 4e-9 or less, and the sink ones have held corrections of 1e-8 or less. The three parts were caught by chance, so a part that passed is not cleared either.

5. (limits) **Corrections to earlier statements.**
   - My ruling at 8ae82193 that three parts "rest on solved states" holds only in the residual sense. It did not test for this.
   - `baseline_rsm.md` section 17 says "No false convergence", yet the same section reports a state that "exists on the coarse grid only" with residual 8e-12.

ANSWERS

**1. Solved or not**
- **Size of the correction:** yes, the step tolerance allows it. The test divides by |q| + 0.1 u_tau², so in a hole it says almost nothing about the local value. In my off-row pipe hole it would allow 6e11 times the local stress.
- **Rotating pipe case 31:** the 100-cell field only starts the 200-cell solve. By the code it is not in the pair (200, 400), the tighter solve or the held correction. Its value is only printed in the grid list. The row does not rest on it.
- **CP3, both rows:** not shown. `accepted_pair_cells` is a union over both rows and both starts, so it does not say whether start 1 used 100 cells. If it did, its 200-cell partner is probably false too.
- **Sink, both rows:** not shown. The 200-cell solve of start 2 is in the accepted grids. The list does not say whether it is the coarse or the fine half.

**2. Status**
- All five stay pending. None is declared "unconverged" now, and none is solved again.
- The failed reading stays on the page for all three parts.
- No family or total count until the check below is in for every part.

**3. Rule for all parts, including 032, the long ones and those that passed**
It changes no threshold and uses only what SPEC section 4 already records. For each row, print yes or no, without values:
- (a) both starts have an accepted pair, and their values agree within the step-2 limit;
- (b) neither start carries "finer grid moved more than the limit" or "finer grid failed", with grids up to 3200.

Then:
- **(a) and (b) both yes:** the row stands with its SPEC status, even if a coarser solve fails the residual reading, provided |R| is at most 1e-9 of the column and the failing solve is not on the finest grid. The failure stays listed. No new ruling is needed.
- **(a) no:** SPEC's own status applies ("not unique", "unconverged" or "laminar"). The row is named as possibly a coarse-grid state, and is not described as the model having two solutions.
- **(a) yes, (b) no:** comes to me without values.
- **A failure on the finest grid, |R| above 1e-9 of the column, a non-positive node, or a record not reproduced:** comes to me.
- **An accepted pair already ending at 3200 or finer:** say that no finer grid tests it.

Counts may be published once this is printed for all rows and no row is waiting for me. It cannot exclude a false state shared by both starts on every grid to 3200; I saw none beyond 200 cells.

WHAT THE RESULT MAY CLAIM: the replayed parts reproduce their records with no non-positive node; three parts fail the reading; coarse-grid false states exist for this model off the rows.

WHAT IT MAY NOT CLAIM: that a small residual, held correction or quantity change shows the right solution; that the parts which passed are free of holes; that these five rows are solved, or that the model fails them.

## K-EPSILON FREE SHEAR, 1010fa1b

**The joining step: UPHELD. It is what condition 2 asked for.**
- `tools/b1d_ke_join.py` refuses any reference answer whose text it cannot find literally in the input. It writes answers in the same form, and only to a new file.
- Jets and wake stay "single-code", and the "unknown" line stands beside each F7 heading. Its three tests pass.
- (minor) Byte identity covers the answers. The `columns` entries are carried as parsed, not compared.
- (minor) A reference file that also holds wall rows is refused. That is safe, but the published files must then be free-shear only.
- Conditions 1 (the three replays) and 3 (zero non-positive nodes) still apply before opening.

**Mixing momentum reading 1: harmless.** I checked one mixing layer (r = 0.3) with the frozen solver:
- 386 of 799 nodes read above 1e-4. There f is within 7e-13 of its free-stream value, and |R| is at most 6e-15 of the equation's largest term.
- Where f differs from the free stream by more than 1e-10, the ratio is at most 2.8e-8.
- It is rounding divided by rounding. The page should keep saying so beside the number.
- I did not re-measure the 8.2e-11 for k and eps. My earlier bound was 2.2e-8.

NOT CHECKED
- Which start and row uses which pair, the labels, and whether starts agree: these are in the records.
- The rows' own fields, and parts not yet replayed.
- Holes in the other flows of this column, or in other models' columns.
- The true start scales of the rows. They come from reference values, so I scanned a range.
- The join on the real published files. Other mixing ratios, jets and wake for the momentum point.

DISCLOSURES
- No record, target, band or score was opened. All solves were off the rows.
- For the Couette-Poiseuille neighbours at Re_w 2900 to 3200, one script used my own 3 % guard on P instead of the repository's. I then ran the repository's guard on every case, and it allows them all. They are close neighbours of a row (P about 5 % away), so their outputs resemble its answer. I give only ratios here.
- My sink scan printed off-row Re_theta and H at K 1.44, 1.55 and 1.6e-6, which bracket the row. **The row's approximate model value can be interpolated from that output**, so I have in effect seen it. I repeat none of it.
- I read `frozen_inputs.json` (inputs only). I read part 7's lines and code at d64eaca4 from git; my solves used the source at 65a64bc2, and no `src` file differs.
- Both worktrees and my scratch scripts are removed. Nothing in the repository was changed.
