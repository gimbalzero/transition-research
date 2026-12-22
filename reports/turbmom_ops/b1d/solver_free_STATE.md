# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

This session owns all free-shear files. **The solver file is final at 2ffc6a8b** (the judge is checking the difference).
Do not edit `b1d_free.py`: every log names its sha256 in line 1.

Done: acceptance criterion (judge's fault), SPEC step 3 check solves, adapter tags; logs exact, mms, mms_limiters, mms2,
mms3, mmsfine, serr regenerated and accepted by the adapter's parser.

Running after a container restart (detached, `scratchpad/chain2.sh`): off-rows rows'-limit check and k-omega residual (in
a second worktree), then the round-wake sweep and the full replays without cache of `spec` and `compare`. Caches
`validation/*.cache.json` resume finished cases; `scratchpad/wt` holds the replay worktree.

Next: commit those logs with their scripts; `verify_logs.py` on the other processor type
(NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell); page; report.
