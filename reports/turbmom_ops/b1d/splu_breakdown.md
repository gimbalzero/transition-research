# SuperLU's "failed to factorize matrix" in the free-shear solves: cause and the guard

**Status: ruled GO WITH CONDITIONS** ([`judge/b1d_splu_guard_gate.md`](../judge/b1d_splu_guard_gate.md)). No frozen solver
file is edited.

## What happened

CI run 51263130921 (gate, `8f14182c`, Xeon 6975P-C) and run 51265402635 (EPYC 9V45), both class `x86v4-skylakex`:
`turbmom_b1d_solver_free_offrow.py` ended with `RuntimeError: failed to factorize matrix ... dpanel_bmod.c` out of
`Layer.newton` (march). `b1d_free.singular()` knows only "singular", so it re-raised. On the development container the
same script runs through.

## Cause (scipy 1.18.1 source, `_dsolve/SuperLU/SRC`)

- The message is SCIPY_FIX's guard `if (nsupr < segsze)` before `dtrsv` (`dpanel_bmod.c` 228 and 413,
  `dsnode_bmod.c` 110): the factor's structure is inconsistent. It is not a memory-allocation message (those say Malloc or
  SUPERLU_MALLOC).
- How it gets there: `dpivotL` finds no pivot in a column (all zero, or all NaN since no NaN compares greater than 0),
  returns "singular" and, with SCIPY_FIX, takes `diagind` as the pivot row if the column has no rows left. `dgstrf` only
  records the number and **factorizes on**. What follows depends on what the structure holds: "Factor is exactly
  singular" at the end, the abort above, or a segfault.
- Reproduced on the development container with random block-banded matrices that have such columns, about 110,000 trials:
  **none returned a factorization**; about 4 % aborted with this message, 37 runs of a batch ended in a segfault, the
  rest said "singular". So which of the three comes out is not fixed by the matrix's mathematics.
- The solves do hand SuperLU such matrices: watching `splu` through the eleven off-row `offrow` cases (all run through
  here), plane jet (limiter 0.8) and both round-jet cases passed 1, 3 and 5 matrices with a dead column (up to 4 with
  non-finite entries). Here each gave "singular". **Which case aborted on the runners is not known** (the traceback does
  not say); it is one that meets these matrices.
- The three segfaults of the replays of 2026-12-23 (page section 11; all in `dcolumn_bmod`) fit the same path. Not
  shown: their matrices were not captured.

The matrices come from Newton attempts that have run away (|f| of 1e58 to 1e118 in the plane jet, limiter 0.8, and both
round-jet cases); the differenced Jacobian then has columns that are zero or NaN. The attempt is dropped and the state
restored, as for any singular matrix. The guard does not remove every segfault: a pivot that vanishes during elimination
still reaches SuperLU. A segfault stays a machine fault and is never a status. (The runaway finding is the judge's;
broken factorizations also make BLAS print "On entry to DTRSV/DGEMV" on stdout, which could enter a log.)

## The same message check elsewhere

Only "singular" is accepted in: `b1d_free.py` (`singular`), `b1d.py` (`numerical_failure`), `b1d_second_free.py`,
`b1d_ssglrr_layers.py` (two), `b1d_ssglrr_rows.py`, `b1d_ssglrr_layer_rows.py`, `b1d_v1.py`. Already handled:
`b1d_rc.guarded_splu`, `b1d_ke.newton`. Catch every RuntimeError: `b1d_rsm_screen.py`, `b1d_ssglrr_tmr_sim.py`. No
handling at all: `b1d_rsm.py`, `b1d_ssglrr.py`, `b1d_ssglrr_second.py`, `b1d_second.py`. Only the free-shear solves are
changed here.

## The guard: `b1d_splu_guard.py`, installed by the free-shear scripts

Like `b1d_rc.guarded_splu` for `b1d.py`, the module's `splu` is wrapped and no solver file is edited. It differs on
infinities: that guard refuses every non-finite entry; this one hands infinities over, on which SuperLU returns.
1. A matrix with a column that has no entry both nonzero and not NaN is not handed to SuperLU; it is raised as singular.
2. "failed to factorize matrix" from any other matrix is raised as singular (a pivot can also vanish by cancellation).
3. Every other exception (MemoryError, disk, Malloc texts, unknown) goes through. Tests:
   `tests/test_turbmom_b1d_splu_guard.py`.

**Bit-identity.** Step 2 is reached only after an exception. Step 1 replaces a call that could only raise or crash (no
such matrix factorized in the trials, here or the judge's; `dpivotL` sets info > 0, which scipy raises). A matrix with an
infinite entry, or a NaN beside other entries, is handed over as before. So a run that did not raise is unchanged.
**Not checked:** on the two runner CPUs; CI is that test, and an `offrow` log that differs there goes back to the judge
(no class log for it).

**Replays with the guard installed** (`tools/verify_logs.py`, development container, AVX-512):

| script | result |
|---|---|
| `offrow`, `positivity`, `residual`, `rowlimit` | identical (at `92a113a3`) |
| `exact`, `serr`, `mms`, `mms_limiters` | identical |
| `mms2`, `mms3`, `mmsfine`, `residual_detail`, `residual_kw` (get the guard through an imported script) | identical |
| `second_high_r` | run with the guard; its print changed (below); every other line as before |
| `spec`, `compare`, `roundwake` | **not replayed** with the guard (hours each). They are in `long_jobs.txt`, so CI does not replay them either |

`second_high_r` also stops printing the residual and step of the r = 0.85 solves, which leave by the laminar threshold and
are not solutions: unsettled values are one machine's.

**What it touches.** No hash in any log tag changes (tags name `b1d_free.py`, the constants and the second code), so no
log, saved solve, scored-run guard or published record changes; `tools/b1d_run_rows.py` does not install the guard, and
the published runs stand as recorded. The alternative, widening `singular()` in `b1d_free.py` itself, would change its
sha256: every free-shear log's first line, the adapter's source check and the tie to the published records; it would also
not prevent the segfault. Not recommended.

**The scripts that install it** (directly or by importing one that does): `offrow`, `positivity`, `residual`,
`rowlimit`, `exact`, `serr`, `mms`, `mms_limiters`, `mms2`, `mms3`, `mmsfine`, `residual_detail`, `residual_kw`,
`second_high_r`. The log tag does not name it. The logs are identical with and without it wherever SuperLU did not abort
or crash. `spec`, `compare` and `roundwake` install it too and have not been replayed with it, so that is not shown for
their logs.

**Rule for later free-shear scored runs (C5):** the reservation names the guard, the runner installs it for every model
alike, and each record carries the guard's sha256 and the number of times each step fired. It is not added to a run
already started, and no published part is repeated because of it. The wall solvers are not covered; a wall guard needs
its own gate.
