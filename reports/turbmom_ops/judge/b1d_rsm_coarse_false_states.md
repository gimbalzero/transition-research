JUDGE REPORT  mode=AUDIT  item=B1D SSG/LRR-omega solver finding  commit=fb4b8c30 (with trace 38e07a35)

**VERDICT: UPHELD WITH LIMITS. The 100-cell pipe state is false, but the 0.37 is not what shows it. The published column stands: nothing is withdrawn or re-marked.**

The fault is a converged coarse-grid root of the discrete equations. No residual limit would exclude such roots. In this case the grid pair did exclude it.

I re-solved the stand-in on both processor classes, 100 to 3200 cells, both starts. My values and residuals match trace 38e07a35 in every printed digit I compared.

## 1. Is it a false state, and why does it pass?

**1.1 (decides) False by its value.** Tenfold start, 100 cells, emulated AVX2: lambda 0.0092598. The other start on the same grid gives 0.0208467, and both starts give 0.0208227 on 200 cells. It is 56% low.

**1.2 (decides) 0.37 does not measure falseness.**
- It sits in R_rθ and R_θz, which symmetry makes zero. They are about 1e-30 in size. My earlier ruling (`b1d_rsm_residual_replay.md`) already covers such components.
- The **correct** states of the same start show the same signature:

| Cells (AVX2, start x10) | All equations | Without symmetry-zero | State |
|---|---|---|---|
| 100 | 3.7e-1 | 1.4e-6 | false |
| 200 | 2.4e-2 | 6.4e-15 | right |
| 400 | 7.9e-3 | 1.0e-16 | right |
| 3200 | 1.3e-4 | 1.1e-14 | right |

**1.3 (decides) A tighter residual limit would not help.**
- I set the symmetry-zero components to zero and solved on to 1e-12. The ordinary residual fell to 1.4e-11 and lambda stayed at 0.00925984. It is a root, not an unfinished solve.
- So 1.4e-6 being just above the 1e-6 line is luck.

**1.4 (decides) The AVX-512 reference has false states too, with residuals at round-off.** The page and `nightly_drift.md` miss this.

| Off-row case | Class | Cells, start | False value | Right value | Residual |
|---|---|---|---|---|---|
| Annulus stand-in, Cf_inner | AVX-512 | 100, x1 | 0.00547 | 0.00906 | 1.9e-16 |
| Same | AVX-512 | 100, x10 | 0.00855 | 0.00906 | 4.8e-15 |
| Same | AVX2 | **200**, x1 | 0.00666 | 0.00906 | 1.6e-14 |
| `walls_near_zero`, fixed wall | AVX-512 | 100, both | 95.3 / 95.1 | 109.05 | 4e-16 or less |
| Same | AVX2 | 200, x10 | 92.90 | 109.05 | 4e-16 |
| Same | AVX2 | **400**, x10 | 92.69 | 109.05 | 2.9e-5 (0.31 with symmetry-zero) |

This also extends my earlier statement that I had seen none beyond 200 cells. One exists on 400.

**1.5 Why acceptance passes it.** `Solver.solve` tests only the size of a Newton step at a large time step. At a root that step is zero. The held correction is 1.95e-6, under its 1e-5 line.

**1.6 Would the other rules have caught it?**
- **Pair rule: yes.** 100 and 200 cells differ by more than a factor of two. The accepted pair is 200/400 for both starts, and the starts agree there to about 5e-14 or better. The value and its labels are untouched.
- **Second start: yes**, on 100 cells.
- **Yes/no row check: it would say "stands", correctly.** It tests the accepted value, not each solve.
- **`walls_near_zero`: the pair rule rejects it.** 200 and 400 cells differ by 0.23% and 0.66%, against a limit of at most 0.1%. From 800 cells it is right.
- **Not a guarantee.** My earlier ruling records a false 100/200 pair that agreed to 1.3e-4. There the finer grids are the protection.

**1.7 (limits) The page wording is wrong.** "Accepted solve" should be "converged solve". This script stops at 200 cells, and the pipe has no accepted pair by then (start 1's two grids differ by 0.115%). "The same kind of false state as on the replayed rows" must go: the 0.37 signature on those rows was harmless symmetry round-off.

## 2. The published column

- **All 15 passes stand.** For each, both starts agree and no finer grid to 3200 moves the value. Each part was replayed identically, with no non-positive node.
- **Their largest node residual is on record:** 4.3e-10 (Corenflos moving wall), otherwise 2.2e-12 or less. Superpipe 11f is by the symmetry reading.
- **Coverage.** The replay list now holds 100 of 105 parts. It gives one figure per part, not per row or grid.
- **Not shown:**
  - Run 1 parts 027, 028, 032, 033 and per-wall part 016. All their rows are unconverged.
  - The 13 rough rows, which have no record.
- **(minor) The README is stale.** It still lists per-wall 017 as pending. That replay is in: identical, no converged solve.
- **(limits) All records and row replays I know of are AVX-512.** Nobody has shown that row statuses are the same on AVX2.

**Add to `rsm_column/README.md` (exact text):**

> **Converged is not the same as right on a coarse grid.** Off the rows this solver converges, on both processor classes, to false states on coarse grids (seen on 100 to 400 cells), some with a node residual at round-off. A small residual therefore does not show that a value is right, and a large one in a component that symmetry makes zero does not show that it is wrong. The published values rest on the grid pair, the two starts and the finer grids to 3200 cells: for all 15 passes the starts agree and no finer grid moves the value. A false state shared by both starts on every grid to 3200 is not excluded. The records were made on AVX-512 processors; whether each row has the same status on AVX2 has not been tested.

**Replace the bold sentence and what follows it in `baseline_rsm.md` section 20:**

> On the emulated AVX2 class one **converged solve** of the pipe stand-in (tenfold start, 100 cells) is a false state: lambda 0.00926 against 0.02082. It is not an accepted value: the accepted pair is 200 and 400 cells, from both starts. Its node residual of 3.7e-1 is in symmetry-zero components and does not show the fault, since the correct 200-cell state has 2.4e-2 there. In the other equations it is 1.4e-6, and it falls to 1e-11 on solving further with the value unchanged. On AVX-512 the annulus stand-in has false states on 100 cells with residuals of 5e-15 or less. This figure measures how well the discrete equations are solved, not whether the state is right.

In the same section, "at every accepted solve" becomes "at every converged solve". Correct the `nightly_drift.md` entry to match.

## 3. The other columns

**Yes, S-A, k-omega and SST share the weakness in kind.** They also stop on a small change, with no residual test.

| Column | Evidence on record |
|---|---|
| S-A, k-omega, SST | `turbmom_b1d_published_grids.log`: 240 starts each, none without a pair. Starts differ by at most 0.010%; finer grids move by at most 0.032%. |
| k-omega, SST | My earlier replay on both classes. False states: three KKH CP3 coarse solves, below the accepted pairs, plus one k-omega sink part on AVX2. Published values valid. |
| S-A | Not scanned on AVX2. |
| k-epsilon | Residual test of 1e-4 on every solve. It rejects unfinished solves, not coarse roots. Pairs and finer grids clean (at most 0.030%). Not re-solved on AVX2. |
| Version 1 | Algebraic, so it has no collapsed turbulence field. It has its own coarse-pair window, recorded in its solver audit; the finer-grid label shows it. |

No change to any of these columns.

## 4. The class log

- **It may hold the state.** A reference log records what the solver does. It may not call the state "accepted", or leave it unexplained.
- **Do not print "accepted, residual above limit: false state".** That would condemn the correct states on 200 to 3200 cells and still pass the annulus ones.
- **Do not make the script fail on this figure**, for the same reason.
- **Honest form:** no threshold changes, and the present figure stays. The script must:
  - say "converged solves", and state that "ok" means the case ran without an error;
  - print separately the residual of the ordinary equations and the size of the symmetry-zero components;
  - name every converged solve whose value differs from the case's accepted value by more than the pair limit, as "converged, false coarse-grid state, not an accepted value", with start and cells;
  - where the case has no accepted value within its grids, say so.
- **(limits) The replay comparison is blind here.** `verify_logs.py` ignores differences below 0.1. A residual rising from 1e-15 to 5e-2 would pass unnoticed. "2 of 28 lines differ" therefore hides the 200-cell annulus state. Agreement of these logs is not evidence that residuals agree.

## 5. What must be in place

**Before merging `claude/b1d-baseline-rsm`:**
1. The corrected page and `nightly_drift.md` text, and the README text above.
2. The stale 017 line corrected.

The script's new output may follow the merge, but must come before version 2 is solved. No row is solved again.

**Before version 2 is solved with this solver.** As it stands, the solver does not meet SPEC's "valid states only" rule, which binds solver versions made after 2026-12-23. The acceptance test must contain, frozen and judged first:
1. **Every solve:** k, each normal stress and the omega variable positive at every interior node, on unclipped unknowns.
2. **Every solve:** a node residual per ordinary equation on unclipped unknowns, with its limit fixed beforehand. Symmetry-zero components are named from the inputs and tested by size. The page must say this test does not detect coarse-grid roots.
3. **Every value:** accepted only from a pair in both starts that agree, with finer grids to at least 3200. A "moved" or "failed" label goes to the judge before opening. SPEC now says labels never change a status, so making them count needs a judged amendment. A pair that ends at 3200 or finer is named.
4. **Stored cases:** the pipe (100), annulus (100 and 200) and near-zero-wall (200 and 400) states above. The row procedure must not return their values.
5. **Both processor classes:** the off-row set is run on each and compared on accepted values and statuses, not on residuals. A difference is reported before any row is solved.

**MAY CLAIM:** the 15 passes rest on values that agree across starts and hold on finer grids; the false pipe state never reached an accepted value.

**MAY NOT CLAIM:**
- that a small residual shows a right state, or that 0.37 shows a wrong one;
- that false states occur only on AVX2;
- that row statuses do not depend on the processor.

**NOT CHECKED:**
- any scored row on AVX2, or a real AVX2 machine;
- the AVX2 annulus beyond 200 cells;
- the sink and supersonic stand-ins, and the injection stand-in (skipped);
- S-A, k-epsilon and version 1 re-solved;
- `verify_logs.py` was not run; I used my own trace instead.

**DISCLOSURES**
- All my solves were off the rows.
- I saw published row values in `column.md`. No sealed file was opened, and no injection or suction result was printed.
- My worktree and scripts are removed. Nothing was committed or pushed.
