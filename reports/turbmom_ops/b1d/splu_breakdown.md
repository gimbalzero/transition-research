# SuperLU's "failed to factorize matrix" in the free-shear solves: cause and a proposed guard

**Status: proposed, not accepted. The judge rules before it is merged.** No frozen solver file is edited.

## What happened

CI run 51263130921 (gate, `8f14182c`, Xeon 6975P-C) and run 51265402635 (EPYC 9V45), both class `x86v4-skylakex`:
`turbmom_b1d_solver_free_offrow.py` ended with `RuntimeError: failed to factorize matrix ... dpanel_bmod.c` out of
`Layer.newton` (march). `b1d_free.singular()` knows only "singular", so it re-raised. On the development container the
same script runs through.

## Cause (scipy 1.18.1 source, `_dsolve/SuperLU/SRC`)

- The message is SCIPY_FIX's guard `if (nsupr < segsze)` before `dtrsv` (`dpanel_bmod.c` 225 and 410, the same in
  `dsnode_bmod.c`): the factor's structure is inconsistent. It is not a memory-allocation message (those say Malloc or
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

## The same message check elsewhere

Only "singular" is accepted in: `b1d_free.py` (`singular`), `b1d.py` (`numerical_failure`), `b1d_second_free.py`,
`b1d_ssglrr_layers.py` (two), `b1d_ssglrr_rows.py`, `b1d_ssglrr_layer_rows.py`, `b1d_v1.py`. Already handled:
`b1d_rc.guarded_splu`, `b1d_ke.newton`. Catch every RuntimeError: `b1d_rsm_screen.py`, `b1d_ssglrr_tmr_sim.py`. No
handling at all: `b1d_rsm.py`, `b1d_ssglrr.py`, `b1d_ssglrr_second.py`, `b1d_second.py`. Only the free-shear solves are
changed here.

## Proposal: `b1d_splu_guard.py`, installed by the free-shear scripts

As `b1d_rc.guarded_splu` does for `b1d.py`: the module's `splu` is wrapped; no solver file is edited.
1. A matrix with a column that has no entry both nonzero and not NaN is not handed to SuperLU; it is raised as singular.
2. "failed to factorize matrix" from any other matrix is raised as singular (a pivot can also vanish by cancellation).
3. Every other exception (MemoryError, disk, Malloc texts, unknown) goes through. Tests:
   `tests/test_turbmom_b1d_splu_guard.py`.

**Bit-identity.** Step 2 is reached only after an exception. Step 1 replaces a call that could only raise or crash (no
such matrix factorized in the trials; `dpivotL` sets info > 0, which scipy raises). A matrix with an infinite entry, or
a NaN beside other entries, is handed over as before. So a run that did not raise is unchanged. Checked by replay here:
residual and rowlimit identical; offrow and positivity (see below). **Not checked:** on the two runner CPUs; CI is that
test.

**What it touches.** No hash in any log tag changes (tags name `b1d_free.py`, the constants and the second code), so no
log, saved solve, scored-run guard or published record changes; `tools/b1d_run_rows.py` does not install the guard, and
the published runs stand as recorded. The alternative, widening `singular()` in `b1d_free.py` itself, would change its
sha256: every free-shear log's first line, the adapter's source check and the tie to the published records; it would also
not prevent the segfault. Not recommended.

**For the judge:** (a) may a matrix with a dead column be refused before SuperLU, and the abort be read as singular, in
the free-shear verification scripts; (b) is a wrapper installed from outside an acceptable way to do it beside frozen
files; (c) whether a later scored run of any free-shear flow must install it (the published ones did not raise).
