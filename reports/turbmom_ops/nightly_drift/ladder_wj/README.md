# Wall-jet ladder cells on two machine classes (evidence for ladder v2, 2026-12-20)

`wj.py <rule>` runs the ladder's own wall-jet recipe (`turbmom_ladder.PRIMARY`, and `wj_dx` 0.0025 for its two-grid
check) for one rule and prints S and y_m/y_1/2 on both grids. The four outputs were made by the judge (ruling
`judge/R117_ladder_step3.md`) at commit fbf95d5 with single-threaded BLAS: `native_*` on AVX-512 (numpy X86_V4,
OpenBLAS SkylakeX), `avx2_*` under the AVX2 emulation (`NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
OPENBLAS_CORETYPE=Haswell`), `_lea` = principle_lea, `_p` = principle. Run it in a scratch copy (it imports the ladder).

| rule | class | y_m primary | y_m wj_dx 0.0025 | two-grid | S primary |
|---|---|---|---|---|---|
| principle_lea | AVX-512 | 0.118113 | 0.121563 | 2.84% (†x) | 0.069055 |
| principle_lea | AVX2 | 0.122244 | 0.121538 | 0.58% | 0.069036 |
| principle | AVX-512 | 0.117443 | 0.116831 | 0.52% | 0.069446 |
| principle | AVX2 | 0.121220 | 0.116746 | 3.83% (†x) | 0.069543 |

y_m on the primary grid moves 3.4% (principle_lea) and 3.2% (principle) between classes, and each rule's two-grid
mark flips; S moves at most 0.14%.
