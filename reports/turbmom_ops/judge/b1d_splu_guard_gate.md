JUDGE REPORT  mode=GATE  item=b1d_splu_guard (solver-side, no physics)  commit=92a113a3
VERDICT: GO WITH CONDITIONS (C1 to C4 before merge, C5 before a later scored run)

The abort can only follow a column where SuperLU found no pivot. That is the breakdown SuperLU itself reports as "singular", so SPEC section 4 is obeyed and no factorization that returned is changed. The conditions concern disclosure, one dangling claim, incomplete coverage and traceability.

**1. CAUSE: right, and stronger than the page claims** (I read scipy v1.18.1 `_dsolve/SuperLU/SRC`)
- "failed to factorize matrix" occurs at three places only: `dpanel_bmod.c` 228 and 413, `dsnode_bmod.c` 110. Each fires when the supernode has fewer rows than columns.
- `dpivotL` accepts a pivot only from a remaining row. While every column has had a pivot, rows >= columns and the check cannot fire. So the abort implies an earlier `pivmax == 0`, for which `dgstrf` sets `iinfo > 0`, and scipy would have raised "Factor is exactly singular" at the end.
- Memory failures have other texts (SUPERLU_MALLOC, superlu_malloc) or become MemoryError.
- What remains: corrupted memory, or a BLAS or threading fault that writes NaN, could also remove a pivot. "Exactly singular" has had that same weakness all along, so the guard adds no new hole. This is my reading of the source, not a formal proof.

**2. STEPS 1 AND 2: obey section 4**
- *Step 1 never refuses a matrix SuperLU factorizes.* A zero/NaN column stays zero/NaN under every update (0*inf is NaN), so `iinfo > 0` is certain. Column permutation does not change a column's entries. `splu` does not equilibrate, and the solver passes no options.
- *My trials, dead columns:* about 9,000 random matrices, some with infinities elsewhere. None returned; some aborted; one batch segfaulted.
- *Edge cases:*

| matrix | guard | SuperLU |
|---|---|---|
| 1x1 zero, 1x1 NaN, empty column, duplicates 0+0 | refused | singular |
| 1x1 denormal, 1x1 infinity | handed over | returned |
| duplicates 1-1, duplicates NaN+1 | handed over | singular |

- *Step 2 is needed.* Matrices with no dead column did abort: 29 of about 2,170 sparse integer matrices, each run in its own process. 4,500 well-conditioned random matrices all returned.
- *Bit-identity holds* for every run that ended. Where SuperLU said "singular", the frozen code takes the same branch. In `accepts()` that branch gives step = inf, so the guard can never cause an acceptance.

**FINDINGS**
1. **limits.** The page does not say why such matrices arise. I watched `splu` in three offrow cases, with the guard off:

| case | splu calls | dead-column matrices |
|---|---|---|
| plane jet, limiter 0.8 | 4,451 | 1 |
| round jet, limiter 0.92 | 64,033 | 3 |
| round jet, limiter 0.8 | 64,437 | 5 |

   The counts match the page. All nine came from Newton attempts called by `solve_march` (`b1d_free.py` 684 and 710) that had already run away: max |f| from 1e58 to 1e118, cfl at its floor of 1e-3. The differenced Jacobian then loses columns or overflows. It is a runaway iterate, not a wrongly assembled matrix. The frozen code drops the attempt, restores the state and goes on; all three cases ended "turbulent". "Failed attempt" is therefore the honest reading and no defect is hidden, but it must be written down.
2. **limits.** The segfault is only partly closed. `dcolumn_bmod` has no check, and step 1 stops only columns dead on entry. A pivot lost during elimination still reaches SuperLU. I saw no segfault from such a matrix in about 2,170 trials, but the source allows one. The page faults the alternative for not preventing the segfault and does not state its own remainder.
3. **limits.** "offrow and positivity (see below)" (`splu_breakdown.md` 50) points to nothing. The commit message says both replayed OK; the page does not. For spec, compare and roundwake, also edited, no replay is reported anywhere.
4. **limits.** Coverage is incomplete. `second_high_r`, `exact`, `serr`, `mms` and `mms_limiters` also run the frozen solvers and do not install the guard. They can stop CI in the same way.
5. **limits.** The guard is invisible in the logs. The tag described as "what made it" (`tools/b1d_free_tag.py`) names neither the guard nor whether it fired.
6. **minor.** "As `b1d_rc.guarded_splu` does" is inexact: that one refuses every non-finite entry, this one hands infinities over. The difference is right here, because SuperLU returned on many matrices with an infinity.
7. **minor.** Line numbers 225/410 should be 228/413 (the error text itself says 413).
8. **minor.** Broken factorizations make BLAS print "On entry to DTRSV/DGEMV" on stdout, which could enter a log.

**3. DOES IT HIDE A DEFECT?** No (finding 1). No test is loosened: no test, tolerance or log is changed, and the 11 new tests check that memory, disk and unknown errors still go through.

**4. THE AUTHOR'S QUESTIONS**
- **(a)** Yes, both steps are allowed in the free-shear verification scripts.
- **(b)** Yes, a wrapper beside frozen files is acceptable; `b1d_rc` is the precedent. Its presence is not visible in the logs, hence C3.
- **(c) Later free-shear scored runs:** they must install it (C5). Without it an abort leaves no record; that is "not run", never a false status.
- **(c) Wall solvers:** not covered by this ruling and not required now. An abort there also ends the part without a record. A wall guard needs its own gate.
- **(c) Published scores:** nothing to do. In the run lists I read, every free-shear start has a "written" event, and the only three "failed to factorize" events are in `rc_runs.jsonl`, already ruled on. An unhandled abort would have left no record.

**5. CONDITIONS**
- **C1 (before merge).** Add to `splu_breakdown.md`: "The matrices come from Newton attempts that have run away (|f| of 1e58 to 1e118 in the plane jet, limiter 0.8, and both round-jet cases); the differenced Jacobian then has columns that are zero or NaN. The attempt is dropped and the state restored, as for any singular matrix. The guard does not remove every segfault: a pivot that vanishes during elimination still reaches SuperLU. A segfault stays a machine fault and is never a status."
- **C2 (before merge).** Replace "offrow and positivity (see below)" with the actual `verify_logs` result for each of the seven edited scripts, or "not replayed". After the merge CI must replay all seven. An offrow log that differs on the runner class comes back to the judge; it does not become a class log under this ruling.
- **C3 (before merge).** State in `splu_breakdown.md` and `solver_verification_free.md`: "These seven scripts install `b1d_splu_guard`; the log tag does not name it. The logs are identical with and without it wherever SuperLU did not abort or crash." List only scripts for which C2 shows it.
- **C4 (before merge).** Install the guard in the scripts of finding 4, or list them on the page as unguarded with the reason. Replace "PROPOSED, not yet ruled on" and the "proposed" comments with a reference to this ruling.
- **C5 (before any later free-shear scored run).** The reservation names the guard, the runner installs it for every model alike, and each record carries the guard's sha256 and the number of times each step fired. It is not added to a run already started, and no published part is repeated because of it.

**WHAT I RAN**
- `test_turbmom_b1d_splu_guard.py`: 11 passed. The singular/fault tests of `test_turbmom_b1d_free.py`: 8 passed.
- `verify_logs.py --jobs 2`: residual OK, rowlimit OK. A first attempt was cut off by my own time limit and gave no result.

**MAY CLAIM:** the abort is a pivot breakdown; reading it as singular changes no solve that returned.
**MAY NOT CLAIM:** that segfaults are gone; that the three earlier segfaults had this cause; that the CI failure is repaired, until CI shows it.

**NOT CHECKED**
- The two runner CPUs. The CI log was not available because the run was still in progress, so I did not confirm the traceback or which case aborted.
- Full replays of offrow, positivity, spec, compare and roundwake. In three offrow cases I compared only the final status, by eye.
- The page's 110,000 trials and its "4 %" (my abort rate for dead columns was under 1 %, on different matrices).
- The page's list of message checks in other modules, beyond `b1d.py`, `b1d_free.py`, `b1d_second_free.py`, `b1d_rc.py` and `b1d_ke.py`.
- No injection/suction or sealed file was opened. My search of the run lists skipped file names containing "inject" or "suction"; it counted events and printed no values.

I committed and pushed nothing, and removed my worktrees.
