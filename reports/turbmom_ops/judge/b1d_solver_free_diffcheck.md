JUDGE REPORT  mode=AUDIT difference check  item=B1D free-shear solver  commit=c6b4cb21

**VERDICT: UPHELD WITH LIMITS.** The false convergence is fixed. No k-omega row may be scored until the conditions below the table are met. S-A and SST stay upheld.

One-sentence reason: every false state I could reproduce is now refused, both starts reach one root in every case I tried, and the only errors I found run the safe way (right states refused on some fine grids).

I solved no scored row with an unmodified model. I compared nothing with a target.

## FINDINGS

**1. [decides] The new test catches the fault. The scaling did not hide a bad node in any case I ran.**
- I rebuilt the old solver's accepted states and put them through the new test (r = 0.3, 0.55, 0.65; plane jet C 0.92; plane wake C 0.92).
  - All states with k driven to zero are refused by a wide margin: scaled residual 0.06 to 0.3 (limit 1e-8), step 1e3 to 1e7 (limit 1e-6).
  - It also refuses plane-wake states where k looks normal but the equations do not hold.
- The scale is local (value plus ambient), not a field maximum. The Jacobian sum in the denominator could be inflated near a limiter switch, so I also measured k and w residuals against the physical terms at each node. In the solves I broke down (r = 0.3 and 0.65) the worst was 6e-6.
- For f and F the scale is |value| + 1, which is loose where f is near zero. There my f measure reached 1e-2. Solving to 1e-12 then moved S by at most 3e-11, so it does no harm.
- Off-row k-omega runs at the 0.1% limit: 54 of 55 end "turbulent". They cover r = 0.02 to 0.88 and plane jet, round jet and plane wake at C 0.70 to 0.95.

**2. [decides] One root, not several.**
- On the same grid the two starts agree to about 1e-15 at the last ambient level, on the doubled domain and on the finer grid. At ambient level 0 they agree within 6e-7.
- I also began from 8 randomly disturbed k and w fields each, on one grid, for round jet C 0.92, plane wake C 0.92 and r = 0.55. All 24 came back to the same S, within 4e-13.
- **Round jet:** the two starts differ by 1.9e-4 (C 0.92) and 9e-6 (C 0.80). This is not a second solution. Their domains differ by 0.34%, inside the 2% tolerance, so the nodes fall differently. Put on one grid they agree to 6e-16. It is inside the 1e-3 limit.

**3. [decides] S-A and SST are unchanged.**
- 26 off-row runs, old against new solver: every solve bit-identical, all under the new test (worst step 4e-11, worst residual 5e-15).
- [minor] The page says the same for the rows, but no committed log at c6b4cb21 shows it.

**4. [limits] Needless refusals exist, on fine grids only.**

| Case | Refused state | Effect |
|---|---|---|
| r = 0.55, n = 1600 | step 8e-6 (limit 1e-6), residual 9e-10 (passes). S agrees with the solver's other iterates to about 1e-9 | label "finer grid failed"; status stays "turbulent" |
| r = 0.55, n = 1500 (my own grid) | step 6e-6, residual 1e-9 | none |
| manufactured mixing r = 0, n = 3590, started from the exact fields | not accepted; I did not record which test failed | none |

- I saw none on any grid that decided a status at the 0.1% limit.
- **At the 2e-4 limit of `spec` and `compare` it costs time.** r = 0.55 skips n = 1600 and settles at 6400 after 19 minutes for one start. r = 0.65 takes 5 minutes. Expect the same near r = 0.6.
- r = 0.93 is "unconverged" at level 0 from both starts, in the old solver too, and never reaches the new test. That is not a needless refusal. It is close to the reported r = 0.9 row.
- [minor] `last_check` is not reset between solves. A failed solve can therefore be recorded with a step and residual from an earlier solve.

**5. Order of work: correct.** The criterion was committed at 88208e03 (07:45), the solver change at 7cef3b2 (07:58), the off-row log at c6b4cb21 (08:08). The two numbers in the code are those in the plan, and they were not changed.
- [minor] The committed off-row log runs the second start only at r = 0.3. My runs fill that gap but are not committed.
- `exact`, `mms`, `mms2`, `mms_limiters` and `mmsfine` replay OK at this commit. The 7 short tests pass.

**6. [limits] Second code.** With the new solver, plane wake C 0.92 and 0.80 and plane jet C 0.92 agree within 1.0e-4. I have no result for mixing layers or the round jet, because my run hit its time limit. The `compare` rerun must supply those.

## 7. WHICH MANUFACTURED LOG COUNTS (branch at 83867c2)

**The switch is legitimate.** The cause was found independently (my audit), and the plan (4435a78) precedes the run. The pass limits are the old ones, all six forms were rerun, and the 19 failures are printed. It would become log-picking if the adapter took whichever log passes line by line. One rule must hold for all flows:

| Sets | Log that counts |
|---|---|
| smooth fields, all models | `mms` |
| S-A "low", SST "low" | `mms_limiters` (no switch in the source, so 64 points are enough) |
| k-omega low, high, partial; SST "high" | `mms3`, for every flow, also where it is worse |

The older lines for those last sets stay visible, marked superseded.

**The 19 failing lines plus the 2 in `mms`:**

| Lines | Reading |
|---|---|
| SST high, plane wake f, S (2) | **Test.** Many-grid order 2.0; the single pair is noise |
| k-omega low, round jet k (1) | **Test.** Error 7e-7; noise |
| k-omega smooth, round jet k, w (`mms`, 2) | **Test.** Order 2; the grid is too coarse for the limit; passes from n = 3200 |
| k-omega partial: plane jet f, w; plane wake f, S; round wake S (5) | **Mostly test.** Fitted order 1.6 to 1.9; plane-wake S at errors below 1e-6 |
| k-omega partial, round jet, all four (4) | **Scheme, local.** Over 400 to 3600 the f order is 1.6; the switch position makes single pairs erratic |
| k-omega high, f on plane jet, round jet, plane wake (3) | **Scheme, local.** First order in f, with the largest error at one place in the inner part of the layer |
| k-omega high, round wake, all four (4) | **Scheme**, order 1.0 to 1.6. No effect on scoring: that flow has no k-omega value |

None shows a wrong equation or a coding fault. What matters for a score is the error in S, which no committed log prints for jets. I measured it on 20 grids per set, with 4096 points:

| Set | Worst S error, n 400 to 800 | n 800 to 1600 | n 1600 to 3200 | Order of S |
|---|---|---|---|---|
| plane jet partial / high | 1e-5 / 2e-4 | 3e-6 / 2e-5 | 9e-7 / 1e-5 | 2.0 / 1.9 |
| round jet partial / high | 1e-4 / 2e-6 | 5e-5 / 6e-7 | 2e-5 / 2e-7 | 2.1 / 1.5 |
| plane wake partial / high | 2e-6 / 8e-5 | 7e-7 / 2e-5 | 1e-7 / 8e-6 | 1.5 / 2.2 |
| plane wake SST high | 4e-5 | 1e-5 | 3e-6 | 2.0 |
| mixing r = 0 partial | 1e-4 | 3e-5 | 9e-6 | 2.0 |

At n = 800 and above, the lowest grid that can close a pair, this is at most 5e-5, a twentieth of the step-2 limit.

**Ruling.** SPEC section 8 asks for "the observed order of accuracy"; the 1.8 is the plan's number. A FAIL line in the logs that count does not by itself bar a row if a filed judge ruling names that line and its cause. This report is that ruling for the 21 lines above, and for no others. The lines stay printed as FAIL and are never turned into PASS. The adapter must read that fixed list. Any new or changed FAIL line gives "not run".
- One condition: a committed log must first show the error in S for the k-omega jets and plane wake, because my table is not in the repository.

## TABLE

| Flow | S-A | k-omega 2006 | SST |
|---|---|---|---|
| plane jet | may be scored now (a) | not run until A to E | may be scored now (a) |
| round jet | may be scored now (a) | not run until A to E | may be scored now (a) |
| plane wake | may be scored now (a) | not run until A to E | may be scored now (a), once the adapter takes the ruling on its 2 lines |
| mixing r = 0 | may be scored now (a) | not run until A to D | may be scored now (a) |
| mixing r = 0.6 | may be scored now (a) | not run until A to D | may be scored now (a) |
| round wake (reported) | now (a) | "unconverged", no value | now (a) |
| mixing r = 0.9 (reported) | now (a) | not run until A to D; may prove "unconverged" | now (a) |

(a) The solver's answer is good enough. The run still needs conditions A and B, and the `compare` replay must agree.

- **A.** The final solver file is fixed, with the later change for SPEC section 4 step 3 judged as a difference.
- **B.** The row runner works with the raw records, shown on r = 0.3.
- **C.** `spec` is rerun on that file with no false state: step and scaled residual printed for every accepted solve.
- **D.** `compare` is rerun and agrees within 0.1%. For mixing layers it must cover r on both sides of each scored row where the range allows.
- **E.** The S-error log of item 7 is committed, and the adapter uses the fixed list.

If C and D pass, I see no remaining solver reason to hold k-omega on the five scored flows.

**MAY CLAIM:** accepted k-omega states satisfy the discrete equations at every node; both starts reach the same root off the rows; S-A and SST are unchanged; S is close to second order in the manufactured tests.

**MAY NOT CLAIM:** that k-omega converges on the scored rows (not yet rerun); that the k-omega fields are second order at a limiter switch; that "finer grid failed" means no solution exists there; that all manufactured checks pass.

## NOT CHECKED
- `mms3` was read, not replayed. My own runs with 4096 points agree with it where they overlap.
- `offrow`, `spec`, `compare`, `roundwake` and `warm` were not replayed (`spec` and `compare` solve scored rows).
- Second code against the new solver on mixing layers and the round jet.
- r = 0.91. S error of the manufactured mixing r = 0.3 set and of the high mixing sets.
- 83867c2 beyond item 7, and the solver change still to come.
- Clean-up: my worktree is removed and I changed no repository file. The main checkout now shows three staged files (`reports/turbmom_ops/nightly_drift.md` and two haswell logs) that I did not touch. My scratch scripts are in /tmp/claude-0/s/755704392552/scratchpad/jwork/r2.
