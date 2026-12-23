JUDGE REPORT  mode=GATE  item=B1D k-epsilon free shear  commit=7d320420014d

**VERDICT: FROZEN WITH LIMITS.** The five rows may be solved once at 7d320420014d and sealed. They may not be opened until the three conditions at the end are met.

**FINDINGS**

**(a) Solver and model: yes (decides).**
- `src/turbmom/b1d_free.py` is byte-identical to 6b64fb3e (sha256 f6d1676b...). The second free-shear code, its scripts and its logs are identical too.
- I derived the k and eps convection terms for jets, wakes and mixing myself. They match `src/turbmom/b1d_ke_free.py`. The constants are 0.09, 1.44, 1.92, 1.0 and 1.3, with no correction.
- The altered constants cannot reach a scored run:
  - `--altered --run-rows` is refused (I tried it).
  - The altered path solves only rows named "altered.".
  - The normal path stops if C_mu or C2 is not the published value.
  - The reader rejects altered records.
- Solving rows without the permission file is refused (I tried it).

**(b) Acceptance: meets the 2026-12-23 rule (decides).**
- Positivity is counted on the stored unknowns after every accepted Newton solve. With that count at zero the `max(…, 1e-300)` guards cannot act, so the residual is that of the actual unknowns.
- Acceptance needs four things: the frozen step test, the frozen scaled residual, the new residual and positivity. It does not rest on the correction alone.
- `limits`: the new residual has a floor of 1e-6 of the equation's largest term. In the accepted states I examined, that floor exceeds the local terms at 65 to 70% of nodes, so in the free stream this test alone is weak. Without the floor, the largest k and eps residual I measured is 2.2e-8 (r = 0.3 and the three altered flows), so nothing is hidden there. The page does not mention the floor.

**(c) Second code: a real check of the mixing layer, not of its free stream (limits).**
- In the first code's accepted r = 0.3 state, k never falls below 0.997 k_e and eps never below 1.002 eps_e. Floors at half those values should therefore never act. That they act at 235 points suggests the second code's own free stream undershoots (my inference).
- The 0.008% agreement supports S at r = 0.3. It does not support the free-stream treatment, the ambient rule or r = 0 and 0.6 directly.
- The reduced-floor runs did not settle and are not evidence of insensitivity.

**(d) One document with the reference columns: the reading is right (decides).**
- SPEC section 8 asks for every other flow to be covered "with at least one model", and marks a pair without a second code "single-code". The scorer does the same.
- The committed comparison log passes S-A and SST on both jets and the plane wake.
- `limits`: no tool here makes the joint document. `build_free` writes this column alone, where jets and wake read "not run". The joining step must be committed and checked before opening, must leave the reference answers unchanged, and must keep the "single-code" label.

**(e) Altered-model runs: good evidence, with a boundary (limits).**
- They were fixed at 046bc89, before the committed log. They show that the starts, grids, runner and reader work on these flows. By themselves they do not show the equations are right.
- I therefore tested the accepted states against my own equations, using integral balances with spline derivatives:

| Flow (grid 800 to 3200) | Momentum | k | eps |
|---|---|---|---|
| Plane jet, altered | 2.3e-4 to 3.2e-5 | 1.7e-4 to 2.0e-5 | 7.0e-5 to 4.5e-6 |
| Round jet, altered | 2.2e-4 to 3.2e-5 | 1.6e-4 to 2.0e-5 | 7.7e-5 to 4.8e-6 |
| Plane wake, altered | 7.7e-4 to 1.1e-4 | 8.6e-4 to 1.3e-4 | 2.7e-4 to 2.0e-5 |
| Mixing r = 0.3, published | 1.6e-3 to 2.3e-4 | 3.7e-4 to 5.0e-5 | 1.8e-4 to 1.4e-5 |

- All shrink with the grid. This checks the equations and the accepted states. It is not a second code and does not count as one.
- Neither shows that the published constants converge on jets and wake. "Unconverged" remains possible and would stand.

**(f) Fixed text (limits).**
- The SPEC section 13 paragraph is verbatim, and "unknown" is the right calibration label.
- The frozen scorer's own F7 heading names only other models as calibrated on these flows. The published page must say beside it that this column's calibration is unknown.
- `baseline_ke.md` section 8 already states the expected outcome for the round jet, plane jet and wake from general knowledge. The result may not be called blind or a prediction.
- `minor`: the page cites the valid-states rule as "SPEC section 11". It is in section 12, on the other branch, and is absent from this commit's SPEC.

**(g) A stopped part solved again from its start: accepted.**
- No intermediate solve is reused, so the residual table stays complete.
- `minor`: the reader lists only failures and declared repeats. A part killed without an error leaves a second "start" in the run list but reads "none listed". State any such attempt by hand.

**(h) Starting before the final replays: allowed.**
- This matches my k-omega ruling: full replays are needed before publication, not before launch.
- If a replay changes `b1d_free.py`, this run is void.

**WHAT I RAN**
- `tools/verify_logs.py` on the manufactured-solution, status and altered scripts: all OK.
- The three k-epsilon test files: 23 passed.
- r = 0.3 through the runner and reader: turbulent from both starts, provenance names this commit and these hashes.
- Difference check: scorer, runner, adapter, row files and `b1d.py` equal those on `claude/upbeat-ptolemy-prz23u`.

**CONDITIONS**
- *Launch:* detached checkout of 7d320420014d. The permission names that checkout, commit, `ke` and a fresh `--out`. Use `--free --run-rows` without `--altered`. Any source or tool change needs a new check.
- *Before opening:*
  1. The `spec`, `compare` and `roundwake` replays finish with `b1d_free.py` unchanged, and S-A or SST still passes on jets and wake.
  2. The joining step in (d) is committed and checked.
  3. The records show zero non-positive nodes.

**MAY CLAIM:** converged scores of the published model on five calibration-type flows, with jets and wake single-code.

**MAY NOT CLAIM:** a blind test or prediction; accuracy; a second-code check of k-epsilon on jets or wake; that the second code checks the model page.

**NOT CHECKED**
- `spec`, `compare` and `roundwake` were not replayed: they solve row flows, and their final runs are unfinished.
- `turbmom_b1d_ke_second_floors.py`, `turbmom_b1d_ke_second_free.py` and the frozen solver's exact-solution log were read, not replayed.
- The published model on jets, wake, r = 0 and r = 0.6 was not solved.
- The AVX2 processor class and `check_repo` were not run.
- The 1974 paper was not read.

**DISCLOSURES**
- I first tried to write an independent solver for the altered jets and wake. It never converged, so it gives no evidence for or against. The integral balances replaced it.
- I solved the altered model on three row flows and printed no spreading rate. The r = 0.3 value I displayed is off-row and already committed.
- No sealed record, target or band was opened. The rows' names and inputs were loaded by the committed tests and the refusal checks.
- My worktree and scratch scripts are removed by exact path. The repository is unchanged.
