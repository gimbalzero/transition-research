# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

This session owns all free-shear files. **The solver file is final at 2ffc6a8b** (the judge is checking the difference).
Do not edit `b1d_free.py`: every log names its sha256 in line 1.

Done: acceptance criterion (judge's fault), SPEC step 3 check solves, adapter tags; logs exact, mms, mms_limiters, mms2,
mms3, mmsfine, serr regenerated and accepted by the adapter's parser.

Running (detached, `scratchpad/chain.sh`; logs go to the scratchpad, copy into validation/ when done):
chain A spec, offrow, warm; chain B compare, roundwake. Caches `validation/*.cache.json` resume finished cases.

Next: copy logs; check compare with the adapter's parser; `verify_logs.py --jobs` on both processor types
(NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell); page; report (under 150 words).
