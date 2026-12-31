# Nine-mode flow, second code (Cyneburg). Number(err): standard error of the last digits over independent runs.
## Box B
| Re | 1e4 | 1e5 | 1e6 | 1e7 |
|---|---|---|---|---|
| runs used | 72 | 72 | 72 | 72 |
| <a1> | 1.09745(42)e-1 | 1.017588(70)e-1 | 1.003622(26)e-1 | 1.0007789(62)e-1 |
| <a9> | -9.89163(49)e-2 | -9.980474(87)e-2 | -9.995990(37)e-2 | -9.999141(10)e-2 |
| M | 7.657(33)e-3 | 1.3817(55)e-3 | 2.845(20)e-4 | 6.115(50)e-5 |
| E | 4.581(19)e-4 | 8.305(32)e-5 | 1.707(12)e-5 | 3.666(29)e-6 |
| <X^2>/<X>^2 | 1.4822(100) | 1.3040(38) | 1.2154(40) | 1.1849(39) |
| <a2^2> | 4.622(16)e-4 | 8.366(34)e-5 | 1.724(12)e-5 | 3.694(30)e-6 |
| <a3^2> | 3.796(17)e-4 | 8.047(41)e-5 | 1.686(14)e-5 | 3.631(30)e-6 |
| <a4^2> | 3.712(18)e-4 | 7.900(39)e-5 | 1.698(13)e-5 | 3.678(31)e-6 |
| <a5^2> | 5.336(24)e-4 | 8.979(50)e-5 | 1.756(14)e-5 | 3.698(32)e-6 |
| <a6^2> | 5.281(19)e-4 | 8.661(42)e-5 | 1.719(13)e-5 | 3.675(30)e-6 |
| <a7^2> | 5.081(31)e-4 | 8.674(50)e-5 | 1.728(17)e-5 | 3.675(31)e-6 |
| <a8^2> | 3.243(17)e-4 | 7.431(32)e-5 | 1.638(14)e-5 | 3.609(29)e-6 |
## Box A
| Re | 1e4 | 1e5 | 1e6 | 1e7 |
|---|---|---|---|---|
| runs used | 71 | 71 | 216 | 144 |
| <a1> | 1.10744(38)e-1 | 1.02345(12)e-1 | 1.005279(35)e-1 | 1.001149(11)e-1 |
| <a9> | -9.88050(42)e-2 | -9.97400(13)e-2 | -9.994132(50)e-2 | -9.998732(15)e-2 |
| M | 8.442(30)e-3 | 1.8419(92)e-3 | 4.148(28)e-4 | 9.023(85)e-5 |
| E | 6.851(23)e-4 | 1.5020(77)e-4 | 3.385(22)e-5 | 7.390(68)e-6 |
| <X^2>/<X>^2 | 1.3606(67) | 1.2894(60) | 1.299(13) | 1.302(18) |
| <a2^2> | 7.331(27)e-4 | 1.5902(88)e-4 | 3.524(23)e-5 | 7.564(74)e-6 |
| <a3^2> | 4.782(24)e-4 | 1.2079(81)e-4 | 2.866(17)e-5 | 6.489(52)e-6 |
| <a4^2> | 5.167(27)e-4 | 1.431(12)e-4 | 3.400(26)e-5 | 7.502(73)e-6 |
| <a5^2> | 1.0538(43)e-3 | 2.002(14)e-4 | 3.953(30)e-5 | 8.051(84)e-6 |
| <a6^2> | 8.286(32)e-4 | 1.6531(89)e-4 | 3.567(24)e-5 | 7.613(73)e-6 |
| <a7^2> | 6.413(37)e-4 | 1.4015(87)e-4 | 3.340(27)e-5 | 7.507(85)e-6 |
| <a8^2> | 3.974(25)e-4 | 1.1221(93)e-4 | 2.938(24)e-5 | 6.904(77)e-6 |
<a1^2..8>, <m^2> (m=(a1+a9)/sqrt2) are the eight parts of E. Laminar fall-backs: 0 in every run.
## Method and choices
- Own C code: two-stage Gauss-Legendre (implicit, 4th order), fixed step, fixed-point stage solve to residual <=1e-11 at every step (0 failures). Chosen as unusual for a chaotic non-stiff system.
- Coefficients: nine.py. Also rederived by exact trigonometric projection (coef.py): Q, V agree to 1e-13; energy conserving; equations 1 and 9 have the identical nonlinear term.
- 72 runs per file, 24 from each start: smooth flow + swirls 0.1; no mean flow + swirls 0.8; a1=-0.4, a9=0.3 + swirls 0.4. Averages: second half of each run, from stage values.
- Total time / step h: 1e4: 1.25e6/0.25; 1e5: 4.5e6/0.25; 1e6: B 1.05e7/0.25, A three files (1.05e7/0.25, 1.05e7/0.5, 3.75e7/0.5); 1e7: B 7e7/0.5, A 7e7/0.5 and 1.4e8/1.0 pooled.
## Checks
- Laminar: a=(1,0..) stays exactly; no-swirl decay error 6e-12. Manufactured solution: order 4 (error 6.0e-5, 3.8e-6, 2.4e-7, 1.5e-8 at h=0.4..0.05, box B).
- Box B M, h=0.5 / 0.25 / 0.125: 1e4 7.648(32) / 7.657(33) / 7.597(30) e-3; 1e6 2.853(22) / 2.845(20) / 2.852(27) e-4. 1e5 (0.5): 1.3889(56)e-3. 1e7 (h=1): 6.152(63)e-5.
- Box A M, h=0.5: 1e4 8.408(32)e-3, 1e5 1.846(11)e-3, 1e6 4.09(5)e-4 (h=0.25: 4.23(6)e-4).
- Three starts agree within errors (by-start lines in *.log.txt); they lie on both sides in the initial swirl and mean-flow size.
- V1(1-<a1>) = -V9<a9>: residual |.| <= 6e-5 (terms about 2), equal run by run to the end-point term d(a1-a9)/(nu T) to 4e-12. V1<a1> = sum V<a_i^2>: residual <= 3e-5 (end-point energy term).
- Other integrator (explicit RK4, numpy, coef.py), box B: 1e4 M 7.712(63)e-3, E 4.622(34)e-4; 1e5, 1e6 agree within its errors (5%, 24%).
- State: fluctuating, chaotic. Largest Lyapunov exponent, B 1e4..1e7: 9.5e-3, 3.9e-3, 1.7e-3, 7.8e-4; A: 6.2e-3, 2.4e-3, 1.2e-3, 5.0e-4.
## Odd things
1. Box A has a second lasting state: a large non-chaotic oscillation (Lyapunov about 0), <a1>=0.225, <a9>=-0.086, M=0.098, E=9.77e-3, the same at 1e4 and 1e5.
   1 of 144 runs entered it at 1e4 (early), 1 of 144 at 1e5 (late, t about 3e6), none of 216 at 1e6 or 144 at 1e7. Those runs are left out above (files A1e4, A1e5).
   With that one run in, M at 1e4 would be 9.7e-3 instead of 8.44e-3. Whether box A's fluctuating state is only a very long transient is not settled. Box B: none seen.
2. "3 viscous times" (3 Re/10) is too short a drop: the start's excess decays about 10x per 1.75e6 at 1e7, and at t=3e6 E is still several hundred times its final value. Half of each run was dropped.
3. In the lasting state a1 -> +0.1 and a9 -> -0.1, not to 1 and 0; M and E are small.
4. M/E is nearly constant (B 16.7, A 12.2-12.3). Energy balance with a slow a1-a9 gives about this: 0.9 sqrt2 V1 M ~ sum_2..8 V_i<a_i^2> + 5 V1<m^2> (approximate).
## Not done / limits
- tools/b1d_row_guard.py not opened or applied: it is outside my folder (closed by the task) and this is not a wall flow. claim.md not seen. No comparison with data or with any prediction.
- No sweep, no other Re. Errors are statistical only; step differences above are within about 2 sigma. Raw outputs: *.out.gz; rebuild: gen.py, run.c, go.sh.
