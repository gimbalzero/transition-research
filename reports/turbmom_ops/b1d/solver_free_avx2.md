# Free-shear logs on the second machine class (AVX2)

**Emulated**, not real AVX2 hardware: numpy without its AVX-512 kernels and OpenBLAS Haswell
(`NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell`, class `x86v3-haswell`), on an
AVX-512 processor. `tools/verify_logs.py`, comparison unchanged. **Not a full replay:** no solve of a scored row in `spec`
or `compare` (plane jet, round jet, plane wake, mixing r = 0 and 0.6 are left out), and no round wake in `compare`.
The round-wake sweep is not in the list.


| log | result |
|---|---|
| exact, serr, mms, mms_limiters, mms2, mms3, mmsfine, rowlimit | identical (within the comparison's tolerance) |
| residual | only "largest value and where" lines; counts and statuses the same. After the print floor (section 12 of the verification page) one line differs (a measure (1) maximum, 1.4e-6 against under 1e-7, limit 1e-4); class log |
| second_high_r | identical |
| offrow, positivity | identical |
| residual_detail, residual_kw | k-omega measure (1) verdict flips in 4 of 94 accepted solves (1 fail to pass, 3 pass to fail), with node counts and largest values; run and solve statuses the same; class logs committed |

## Off-row cases of spec and compare (case by case, tools/b1d_free_case.py)

spec mixing r = 0.9 (3 blocks) and compare sweep r = 0.05 to 0.85 (96 lines): 99 of 99 done, 99 identical.

**Done.** No run or solve status differs between the classes in any log or case here; the one verdict that changes is
k-omega measure (1), above. The scored rows' own replay on this class was not run.
