JUDGE REPORT  mode=AUDIT difference check  item=B1D version 1 solver  commit=210b34fc

**VERDICT: UPHELD WITH LIMITS.**
The Corenflos fault that decided the last verdict is closed, and I could not break the new search. The solver may be used on every coded flow. One new adapter fault stops reference-only documents (N1); it does not touch any version 1 number.

## THE SMALLEST LIST

| Item | State |
|---|---|
| 1. Corenflos search | **closed** |
| 2. Curved-channel mean | **closed** |
| 3. Grids to 3200 with labels | **closed** for version 1; adapter fault N1 is open |
| 4. Text of `v1_solver.md` | **closed**, small leftovers in N4 |

## FINDINGS 1 TO 7 OF THE LAST REPORT

| Finding | State | Evidence |
|---|---|---|
| 1. Missed roots | closed | below |
| 2. Bulk mean | closed | below |
| 3. Coarse pair passes, finer fails | closed as SPEC asks | CPQS form at Re 4500, P between the 400- and 800-grid band edges: accepted on [200, 400], failed at 800, 1600 and 3200, labelled "finer grid failed", status unchanged |
| 4. Empty second start | closed | supersonic has a real root scan; free shear is stated as empty in `v1_solver.md` and beside the score |
| 5. Domain doubling | closed in `v1_solver.md` ("not a test") | the note is not printed beside the score (minor) |
| 6. Separate derivation not committed | closed | `v1_mean_equations_derivation.md` is in; its equations match the page |
| 7. Minor points | partly closed | failures go to the next grid, check E covers r = 0.02 and 0.8, passes are split automatically; the catch is too wide (N2) |

## YOUR SEVEN QUESTIONS

**1. Corenflos: holds.**
- I tried 136 cases at Re_q 4300, 5600, 8200 and 15000, on n = 200 and 800, with start u_τ 0.03, 0.05 and 0.08 and both start numbers.
- Distances from the band edges ran from 0.1 down to 1e-5 in Re_w/Re_q, on both sides, plus five points inside the band.
- None was wrong. Every existing solution was found, independent of the start, with residual below 1e-6 in the flow's own two equations. Every point inside the band was reported as no solution.
- Seven cases far from the band (ratios 0.3 to 3.0) agree with the second code to about 5e-6 or better.
- **Range:** wall stress 1e-8 to 1 is wide enough. It also held for the pipe at Re_b 9000 and 2·10⁷, Couette at 2500, Cheng, KKH and CPQS.
- **Remaining blind spot, by reading:** two roots inside one scan step would be missed. I saw no sign of this.
- **Minor:** inside the band the message is "no root in the search range", not the jump. The status is right.

**2. Curved channel: right.**
- The scored value uses ∫u r dr/(r_c H). The gap mean is solved at the accepted grid and printed only.
- Both agree with the second code, to 8.4e-6 for the scored mean at R = 2, 4 and 30, and to about 7e-6 for the gap mean at R = 2.
- At R = 4 the two means differ by 0.39% in convex C_f.
- If the gap-mean solve fails, the value is dropped without a word (minor).

**3. "Moved" against the accepted value: the right reading.**
- The label qualifies the score, and the score is the accepted value. It also catches a slow drift that a comparison between neighbouring grids would miss.
- It can miss two later grids lying on opposite sides within the limit, but every grid value is printed.
- SPEC's sentence does not name the reference value, so the reference columns must use the same reading.

**4. Supersonic second start: real now.**
- At Mach 3.4 and 1.2 I sampled 400 points over the range. There was one sign change, no undefined point, and ends near −0.99 and +4.7 or +7.5.
- Five off-row cases agree with the second code to 8.4e-7, whatever the start.
- The scan has 25 points, so two roots inside one step would be missed.

**5. Can a programming error be hidden as "unconverged"? Yes, for some error types.**
- I put a shape mismatch into the length function, then a misspelt flow name. Both gave eight failed grids and an ordinary "unconverged" record.
- TypeError, KeyError and AttributeError still stop the run.
- The error text stays in `attempts`, and the frozen scorer prints it as the reason, so it is visible when every grid fails. It is lost when only some grids fail, and for finer grids.

**6. Narrowed search in the manufactured one-wall cases: acceptable, and stated** in the script and in `v1_solver.md`.
- Without the narrowing I find exactly one extra root, at 0 to 1e-4 of the case's own wall stress. The known root is found as well (1.00002).
- The extra root comes from the added stress, not from the rule.
- The narrowing is reset before every task. The two-wall and supersonic cases are not narrowed.

**7. Passes and wording: right.**
- On invented records the text reads: "104 of 117, final check not run; 13 of the 117 cannot run; 50 are calibration rows, 54 passes outside them."
- Passes on rows a reference fails are listed when references are in the document. Otherwise the text says "not available".
- Every non-pass status except "not run" counts as a reference failure, and the text says how "not run" is treated.

## NEW FINDINGS

- **N1 [limits; decides for reference-only documents].** `tools/b1d_adapter.py`, `main`: when any record carries `finer_grids` and version 1 is not among the models, the adapter calls `beside_text`, which looks up the version 1 column.
  - I ran it: `KeyError: 'principle-c1 (version 1)'`, and nothing is written.
  - SPEC now asks for these grids from the reference models too. If their records use these fields, their own 119-row document cannot be made with this adapter.
  - It fails loudly. Without the fields, or together with version 1, it works.
- **N2 [limits].** The wide catch of question 5.
- **N3 [minor].** On one-wall flows the first grid cell still depends on the start u_τ. The effect at n = 1600 is below 1e-6, and it is stated.
- **N4 [minor].** The page and the text beside the score still say the mixing-layer reference is "for the judge to accept or not". It was accepted in the last report.

## REPRODUCTION
- `tools/verify_logs.py`: both logs OK.
- Version 1 and adapter tests: 54 passed, 6 skipped. The golden hashes for the reference models are unchanged.
- In a joint document the reference answers equal those of the reference-only document.
- `tools/b1d_score.py` is unchanged against `main` (64b34a73…9f99d).

## WHICH ROWS MAY BE SCORED
This applies once the three reference columns are in and judged. No flow is "single-code".

| Flow | Rows | Status |
|---|---|---|
| channel 5, pipe 12, open channel 6, annulus 12 | 35 | yes |
| plane Couette | 6 | yes |
| Couette-Poiseuille: KKH 6, CPQS 5, Cheng 2, Corenflos 5 | 18 | yes; "unconverged" is a legitimate outcome in the no-solution band |
| rotating channel 12, rotating pipe 5 | 17 | yes |
| curved channel | 10 | yes; print the gap-mean value |
| supersonic channel 4, pipe 3 | 7 | yes |
| sink flow | 6 | yes |
| plane jet, round jet, plane wake | 3 | yes; print the other branches |
| mixing layer r = 0, 0.6 | 2 | yes; r = 0 itself is untested |
| fully rough 7, transitional 6 | 13 | cannot run |
| injection/suction | 2 | not run, held back |

That is 104 rows solved, 13 "cannot run" and 2 "not run".

## STILL OWED
1. **Before the reference-only document is made from records with grid values:** N1.
2. **Before any version 1 "unconverged" is accepted as a result:** read its reason. A ValueError about shapes or names is a code fault, not a verdict. Closing N2 in the code would remove the need.
3. The reference columns must use the same reading of "moved".
4. The wording leftovers in N4.

None of these needs another audit of the solver. If `b1d_v1.py` changes, its logs must be replayed.

## WHAT THE RESULT MAY CLAIM
- Off-row, the solver solves the frozen page on every coded flow and agrees with an independent code within 0.1%.
- For Corenflos the start no longer decides whether a solution is found.

## WHAT IT MAY NOT CLAIM
- Uniqueness in free shear.
- That the doubled free-shear domain is a test.
- An exact-solution check for the mixing layer.

## NOT CHECKED
- Any benchmark row or distance from a target; mixing r = 0; jets and wake without the source term.
- Injection/suction. Its data and the vault stayed closed.
- The reference solvers, and which field names their records will use.
- Files brought in by the merge from `main`.
- A full Corenflos record. I ran single solves to n = 1600.

**Housekeeping.** I used my own worktree, `judge_v1_diffcheck`, and removed it. My scripts and outputs are in `/tmp/claude-0/s/755704392552/scratchpad/jv1d`. The check script starts its own pool of 4, so I went over the 2-process limit while it was replayed.
