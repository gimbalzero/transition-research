# Flow of 21 variables: measured long-time averages

Program `fewparts.c.txt` (C, RK4, 32 copies, 8 per vector register), analysis `analyse.py.txt`, right-hand-side check `check_rhs.py.txt` (run beside the built binary). Written from `../task.md` only; no predicted value was seen or derived.

## Averages
Errors: scatter of copies / sqrt(copies); for the two ratios, jackknife over copies (ratio of pooled means). dt = .005. Each copy drops 15/g^2 and averages 80/g^2.

| g^2 | 3e-3 | 1e-3 | 3e-4 | 1e-4 |
|---|---|---|---|---|
| copies | 32 | 32 | 32 | 64 |
| <m> | 1.697 +- .017 | 1.269 +- .009 | 1.010 +- .009 | 0.884 +- .006 |
| <m^2> | 3.57 +- .06 | 2.126 +- .028 | 1.462 +- .022 | 1.174 +- .012 |
| <E0> | 0.629 +- .005 | 0.521 +- .004 | 0.446 +- .003 | 0.4076 +- .0025 |
| <E1> | 0.361 +- .004 | 0.292 +- .002 | 0.245 +- .002 | 0.2210 +- .0015 |
| <E2> | 0.205 +- .002 | 0.1576 +- .0011 | 0.1277 +- .0012 | 0.1130 +- .0007 |
| <E3> | 0.128 +- .0014 | 0.0932 +- .0007 | 0.0719 +- .0007 | 0.0621 +- .0005 |
| <E1>/<E0> | 0.574 +- .003 | 0.561 +- .003 | 0.549 +- .004 | 0.542 +- .002 |
| <E0^2>/<E0>^2 | 1.402 +- .009 | 1.365 +- .006 | 1.347 +- .006 | 1.333 +- .005 |
| g^2 f <m> | .01018 +- .00010 | .002539 +- .000018 | .000606 +- .000006 | .0001769 +- .0000012 |
| g^2 v1 sum k^2 5<E> | .01017 +- .00010 | .002544 +- .000018 | .000606 +- .000006 | .0001768 +- .0000013 |
| (in - out)/in, per-copy error | .0015 +- .0020 | -.0021 +- .0014 | .0005 +- .0018 | .0003 +- .0010 |
| numerical dH/dt over dissipation | -1.1e-5 | -1.1e-5 | -1.7e-5 | -3.3e-5 |

## Checks
- Conservation (f = v1 = 0, g^2 = 1e-4, 8 copies, max relative energy error at T = 100): dt .01, .005, .0025, .00125 give 8.6e-5, 3.1e-6, 7.9e-8, 2.7e-9 (about 32 per halving).
  Long runs are less tidy: at T = 20000, dt .01, .005, .0025 give 1.0e-1, 1.7e-2, 8.3e-5. The unforced state is not the forced one; in the forced runs the drift is the last table row.
- The C right-hand side against a separate Python transcription integrated by DOP853 to T = 20 (g^2 = 3e-3 and 0.1): the difference falls about 15 to 19 times per halving of dt (2.4e-4 and 2.8e-5 at dt .005).
- Step halving at g^2 = 1e-4 (independent seed, 32 copies, dt .0025), against dt .005 with 64 copies: <m> .885 +- .009 / .884 +- .006; <E0> .4069 +- .0029 / .4076 +- .0025;
  <E1> .2186 +- .0023 / .2210 +- .0015; <E3> .0623 +- .0007 / .0621 +- .0005; <E1>/<E0> .537 +- .004 / .542 +- .002; <E0^2>/<E0>^2 1.335 +- .005 / 1.333 +- .005.
- Stationarity: first and second half of the averaging window agree within 2 standard errors (m, E0, E1).
- Restart: a run killed part way and resumed gives bit-identical files.
- The balance is close to automatic for a stationary run with small drift; it checks bookkeeping and stationarity, not the averages.

## What went wrong
- dt = .02, my first guess, loses energy badly (17% by T = 2000 unforced). No result uses it.
- At g^2 = 1e-4 the first 32 copies gave an error of <m> of 1.02%. I added 32 copies of the same length (seed 301) and pooled all 64.
- The first restart test was faulty (the output pipe killed the program); repeated correctly.
- Total wall time was about 18 minutes with 2 processes. I did not use `tools/run_resumable.sh` (my estimate before the extra copies was about 13); the program saved its own state after each tenth.

## Choices
- Initial x[n][i]: variance 0.4 * 4^(-n/3), independent normals; m = 1. Seeds 101 (1e-4), 201 (halved), 301 (extra), 102, 103, 104 (3e-4, 1e-3, 3e-3).
- Samples every step, after the transient. E_n is the five-part mean square at one moment, averaged in time.
- Drift = change of H = m^2/2 + sum x^2/2 minus the RK4 integral of (g^2 f m - viscous loss).
- Step halving was done at the smallest g^2 only.

## Files
`means_g*.txt` per-copy means; `raw_g*.txt` per-copy tenths with drift. `_half` dt .0025; `_more` the extra copies; `g1e-4_pooled` = `g1e-4` + `g1e-4_more` (the table's last column).
Rebuild: `gcc -O3 -march=native -x c fewparts.c.txt -o fewparts -lm`; arguments are in the source header
(`run g2 0.005 4 2560 raw means checkpoint seed`).
