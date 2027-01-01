# The flow of 21 variables at g^2 = 3e-5 (runner: Liesel, 2026-12-31)

Run without sight of any prediction. Opened: the two task pages, `fewparts.c.txt`, `tools/run_resumable.sh`, the closed-files list.

## Table
128 copies, dt = .005, 15/g^2 dropped, then 80/g^2 per copy. Error = scatter over copies / sqrt(number); ratios by jackknife.
The last column is the step check: 32 other copies at dt = .0025.

| quantity | all (dt .005) | first half | second half | dt .0025 |
|---|---|---|---|---|
| <m> | 0.8176 +- 0.0042 | 0.8132 +- 0.0057 | 0.8221 +- 0.0056 | 0.8268 +- 0.0082 |
| <m^2> | 1.0489 +- 0.0082 | 1.046 +- 0.011 | 1.051 +- 0.011 | 1.069 +- 0.015 |
| <E_0> | 0.3826 +- 0.0015 | 0.3808 +- 0.0020 | 0.3844 +- 0.0024 | 0.3866 +- 0.0026 |
| <E_1> | 0.2070 +- 0.0009 | 0.2053 +- 0.0012 | 0.2086 +- 0.0013 | 0.2075 +- 0.0016 |
| <E_2> | 0.1052 +- 0.0005 | 0.1048 +- 0.0007 | 0.1057 +- 0.0007 | 0.1064 +- 0.0010 |
| <E_3> | 0.0571 +- 0.0003 | 0.0568 +- 0.0005 | 0.0574 +- 0.0004 | 0.0575 +- 0.0007 |
| <E_1>/<E_0> | 0.5410 +- 0.0015 | 0.5392 +- 0.0022 | 0.5428 +- 0.0022 | 0.5369 +- 0.0030 |
| <E_0^2>/<E_0>^2 | 1.343 +- 0.003 | 1.347 +- 0.004 | 1.339 +- 0.004 | 1.341 +- 0.007 |
| input g^2 f <m> (1e-5) | 4.906 +- 0.025 | 4.879 +- 0.034 | 4.932 +- 0.034 | 4.961 +- 0.049 |
| loss g^2 v1 sum k^2 5<E_n> (1e-5) | 4.910 +- 0.025 | 4.883 +- 0.034 | 4.937 +- 0.033 | 4.951 +- 0.048 |
| input / loss | 0.9991 +- 0.0009 | 0.9992 +- 0.0018 | 0.9990 +- 0.0014 | 1.0019 +- 0.0016 |

## Checks
- **Program against the equations:** read line by line, and 200 RK4 steps compared with a separate Python version written from the task page
  (`check_rhs.py.txt`, three settings of g^2, f, v1): largest difference 5e-14.
- **f = v1 = 0, T = 1e4:** largest relative energy error 7.7e-2 (dt .01), 2.6e-3 (.005), 4.7e-5 (.0025).
- **Numerical dH/dt over viscous loss**, forced runs: -9.0e-5 at dt .005 (worst single copy and block 6e-4), -3.0e-6 at .0025. Far below 1e-2.
- **Balance:** input minus loss = -4.3e-8 +- 4.3e-8 (dt .005). This is the stored energy's rate (-4.8e-8) less the numerical drift (-4.4e-9).
- **Halves:** no quantity moves by more than 2 of its errors at dt .005. At .0025 <E_0^2>/<E_0>^2 moves by -2.25 errors, the rest by less.
- **Step:** dt .0025 minus .005 is within 1.6 combined errors for every quantity, and within 2% in value. The check is limited by noise:
  its own errors are about 1% on <m> and 1.5% on <m^2>, so it can't show a smaller step effect.
- **Resume:** a run at g^2 = 1e-3 (32 copies, short), killed after block 5 and resumed, gave byte-identical raw and means files.

## What I chose, and what went wrong
- Nothing failed; no run was repeated or left out.
- Program: `../../few-parts/run/fewparts.c.txt` unchanged (sha256 starts 13f2bfca578c8a95), gcc 13.3, `-O3 -march=native`.
- Main run: seeds 31001-31004 (files `m1`-`m4`), 4 groups each. Step check: **4 processes of 1 group, seeds 52001-52004** (`h1`-`h4`),
  not one process with one seed, to use the 4 cores; still 32 copies of 80/g^2 each.
- Averages take every time step. <E_0^2> is the square of the five-part mean at one moment. The two ratios divide averages over all copies.
  Halves are blocks 0-4 and 5-9 of the averaging window.
- Not checked: whether a transient longer than 15/g^2 would change anything (block means of <m> show no trend); no second integrator;
  no other g^2.

Files: `m*.means`, `h*.means` (per copy), `m*.raw`, `h*.raw` (per copy and block), `analyse.py.txt` and its output `analyse.log`.
