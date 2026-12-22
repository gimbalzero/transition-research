JUDGE REPORT  mode=AUDIT difference check  item=B1D free-shear solver, final file  commit=2ffc6a8b

**VERDICT: UPHELD WITH LIMITS. No code change to `src/turbmom/b1d_free.py` is needed. The long logs can go on.**

One-sentence reason: the new rule does what SPEC section 4 step 3 says at every forced failure, machine faults always end the run, and nothing changes where no check fails.

## FINDINGS

**1. [decides] Bit-identical where no check fails: confirmed.** I ran c6b4cb21 against 2ffc6a8b on 9 off-row cases, both starts, 164 solves.
- The cases were S-A and SST on plane wake and plane jet with changed constants, SST at r = 0.3 and 0.65, and k-omega at r = 0.05, 0.3 and plane wake C 0.92.
- Every value, residual, step, change history, accepted pair, tight value and finer grid is equal.

**2. [decides] Forced failures (S-A, plane wake, cb1 = 0.15): as SPEC says.**

| Failing solve | On 400 only | On 400 and 800 | On every grid |
|---|---|---|---|
| level 0 | restarts, pair 800/1600 | pair 1600/3200 | "unconverged", last grid 25600 |
| ambient 0 | pair 800/1600 | pair 1600/3200 | not run |
| ambient 1 | pair 800/1600 | not reached | "unconverged" (b) |
| doubled domain | pair 800/1600 | pair 1600/3200 | "unconverged" (b); recorded at the checked grid |
| tight solve | pair 800/1600; the old 800 value is the coarse half | same (a) | "unconverged" (b) |

- (a) The tight solve first runs on 800 intervals, so this is one failure.
- (b) Run with the 25600 cap lowered to 1600, to save time.
- A failed solve appears in `raw()["solves"]` with stage, grid and start, and value None.

**3. [limits] `failed_checks` is not in this solver.**
- The row runner (branch `claude/b1d-row-runner`) builds it from `raw()["solves"]`, as text without a value. That belongs to condition B.
- Three gaps, none of which changes a status:
  - If a grid is rejected because "the domain did not settle at level 0", no solve failed, so nothing is listed.
  - If a doubled domain is kept, later domain solves are recorded at the original grid, although they check a grid twice as fine. If that happens at 25600, the grid checked would exceed the limit. The result is "unconverged" either way.
  - A solve that ends with a non-finite S would be recorded as failed with that value, not None.
- After a failed tight solve, `finer_grids` starts at the new grid. The coarse half is only in `pair`.

**4. [decides] Faults end the run: confirmed.**
- I raised MemoryError, OSError, RuntimeError, ValueError and an unknown exception at nine points each: factorisation (early and late), interpolation, S and length, residual, 1% distance, edge values, march, and acceptance test. All 45 left the run as the same exception. A MemoryError during an SST run did too.
- "Factor is exactly singular" becomes "unconverged", as intended.
- `spec`, `compare`, `roundwake` and `warm` no longer catch exceptions.
- [minor] The second code (`b1d_second_free.py`:517) still turns any RuntimeError into a failed step. This affects `compare` only.

**5. [decides] False states: still refused.** 27 of 27 old false states (r = 0.3 and 0.65, plane jet and plane wake C 0.92) are refused. The smallest scaled residual is 0.06, against a limit of 1e-8.

**6. [limits] Cost and path.**
- A start that really fails now repeats on up to seven grids. For r = 0.93 k-omega, capped at 1600, my run had not finished after 4.5 minutes. Round-wake k-omega in `spec` could take hours.
- Repeated passes get smaller march budgets on finer grids (stated in the plan before the change). "Unconverged" after a repeat therefore also depends on that budget.

**7. [minor] Scored flow in the tests.** The short tests solve plane-jet S-A unmodified, which is a scored row. They print no S. **I ran that test file in my last audit, so my statement there that I solved no scored row was wrong.** I saw no value. I did not run it this time.

## TABLE

| Flow | S-A | k-omega 2006 | SST |
|---|---|---|---|
| plane jet, round jet | may be scored once B holds and `compare` agrees | not run until B to E | as S-A |
| plane wake | as above | not run until B to E | as S-A, and the adapter uses the fixed list |
| mixing r = 0, r = 0.6 | as above | not run until B to D | as S-A |
| round wake (reported) | as above | "unconverged", no value, if `spec` confirms it | as S-A |
| mixing r = 0.9 (reported) | as above | not run until B to D | as S-A |

| Condition | State |
|---|---|
| **A.** Final solver file judged | **met at 2ffc6a8b**; any later edit to the file reopens it |
| **B.** Row runner works with the raw records, shown on r = 0.3 | open. I read its free-shear part but did not run it. If only the 25600 grid passes its checks, it can stop with "no grid solve recorded" |
| **C.** `spec` with step and scaled residual of every accepted solve | open, running |
| **D.** `compare` within 0.1%, r on both sides of each scored row where possible | open, running |
| **E.** S-error log committed; adapter uses the fixed list of 21 lines | a commit after 2ffc6a8b (0eb18de) names the log; I did not check it. Adapter open |

**MAY CLAIM:** the solver follows SPEC section 4 step 3 on failed check solves, and no machine fault becomes a status.

**MAY NOT CLAIM:** that k-omega converges on the scored rows; that "unconverged" after repeats proves there is no solution.

## NOT CHECKED
- Bit-identity for the round jet, S-A on mixing layers, and k-omega plane jet (stopped for time).
- Forced failures with SST or k-omega, and the every-grid cases (b) at the real 25600 cap.
- Commits after 2ffc6a8b, the long logs, and the short tests.
- Clean-up: my worktree is removed and I changed no repository file. My scratch scripts are in /tmp/claude-0/s/755704392552/scratchpad/jwork/r3.
