# Second program: pairs about a held streak (written from equations.md sections 2-4 alone)
**Method.** C++ (`streak.cpp.txt`, `g++ -x c++ -O3 -march=native -ffast-math -fopenmp`, 2 threads). (5) summed directly in heights n, three Cartesian parts; linear motion (2) by a per-column propagator (RK4, 4 substeps; 16 changes nothing to 1e-8), memory terms by Heun predictor and trapezoid corrector. Arguments: `K s h past tmax exchange frozen_net nsub`.
**Checks.** Sig, D against a python sum over single waves: differences <= 2e-14 (K = 3, 5). Energy traded by X: 1e-14 of terms ~100. Mean waves against swirls, (1) with (2): sum 7e-15. A = 0: off-diagonal in n exactly 0. Small t, net frozen at K = 6, s = .75, against 5200 exact draws (+-u0): energy leaving k^2 <= 3.2 at t = .1: exact -.015619 +- .000040, closure -.015641; streak-made push part vw1 at t = .2: 3.371e-4 +- .070e-4, closure 3.456e-4. Of 16 numbers the worst are N's total exchange (2.3 sigma, about 1 % of the energy transfer). Step: second order (`check_d.txt`).

**K = 8, s = .5, step .15, past 9** (past 6 agrees to 1e-5). E is half of <|u'|^2>.

| t | E | N | M | g | E, mean of last 1.5 | M, mean | E, step .075 | M, step .075 | g, .075 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 1.86141 | -.026936 | -.093074 | lags don't fit | 1.90256 | -.094830 | 1.87806 | -.097172 | |
| 6 | 1.62861 | -.018979 | -.105736 | lags don't fit | 1.68226 | -.103384 | 1.66189 | -.109157 | |
| 9 | 1.46256 | .000035 | -.115760 | .227237 | 1.49576 | -.114564 | 1.50021 | -.119095 | .229245 |
| 12 | 1.35331 | -.006437 | -.120129 | .203488 | 1.37453 | -.120419 | 1.39013 | -.123234 | .206274 |

Step .0375 (to 6): E 1.88146, 1.66847; M -.097946, -.109866. Differences shrink about 5 times per halving, so **step .15 is low by 1.1 % (t = 3), 2.5 % (t = 6) in E and about 5 %, 4 % in |M|**. **Not settled** by t = 12 (E still falls).

**K = 11, s = .75** (U_3 = i a3, V_3 = i b3)

| t | step | E | M | a3 | b3 |
|---|---|---|---|---|---|
| 1.5 | .15 | 2.07048 | -.095039 | -3.91681e-5 | 2.42142e-4 |
| 1.5 | .0375 | 2.07959 | -.103095 | -8.29648e-6 | 2.49776e-4 |
| 3 | .15 | 2.03729 | -.084453 | -3.55108e-4 | 1.91042e-4 |
| 3 | .075 | 2.06289 | -.089630 | -3.69648e-4 | 2.17148e-4 |
| 3 | .0375 | 2.06937 | -.091103 | -3.70520e-4 | 2.23119e-4 |

**Chosen (page silent or unclear).** (a) E = half of <|u'|^2>; the other reading doubles E and halves M/E. (b) k in M is the streak's wavenumber, 1. (c) Column (0,0) keeps ordinary random waves at every in-net height but +-1, the odd n >= 3 ones beside their mean; other reading: mean only. (d) Net membership is tested at grid times; a newcomer has no response to nudges from before it entered. (e) "Averaged over a net period": both instantaneous and the mean over (t-1.5, t] are given.
**Page fault.** "Every number below is real" holds for C and G but not for U_n, V_n, which are pure imaginary.
**Failed / not done.** No settled-state run, no C6 comparisons (pairs4, cosine, energy account with streak work), no longer times, no step .0375 beyond t = 6.
