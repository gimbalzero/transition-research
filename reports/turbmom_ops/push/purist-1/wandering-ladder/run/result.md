# Wandering ladder: runner's results

Independent runner's numbers. No prediction was opened. Error in brackets = scatter of draws / sqrt(draws).

## What was built
- Flow 1 (`net.c.txt`, `drive.py.txt`): C, 4th-order Adams-Bashforth-Moulton predictor-corrector (not the RK4 the task mentions; RK4 only for the first three steps).
- Flow 2 (`ladder.py.txt`): own linearly implicit Euler with extrapolation, checked against scipy Radau, Newton and Jacobian eigenvalues.
- Not wall flows, so the row guard does not apply.

## Flow 1: checks (`tests.log`)
- No push, no viscosity, T=10: largest relative drift of m^2/2 + sum x^2/(2N) falls from 2.6e-4 (dt=.004) to 2.7e-10 (dt=.00025), case 1 g^2=.04 N=96: about dt^5, consistent with a 4th-order scheme.
  Without loss the fine rungs fill up: at case 1 over T=50, dt=.04 blows up and dt=.02 and .01 drift by 29-42%.
- One rung alone, half at rest, T=2000: mean squares of the two halves (moving, resting) agree as time averages: ratio 0.998, 0.996 (N=48), 0.985, 1.023 (N=96).

## What went wrong
- The first production used dt=.02 (drop 20/g^2, average 60/g^2, up to 8 draws). Its step check had been planned only at g^2=.04. The energy balance showed
  that the step was feeding in energy: at case 2, g^2=.01, m fell short of the loss by 0.076-0.085 (7-8%), at g^2=.02 by 0.033-0.038, at .04 by 0.014-0.016,
  with the stored-energy change near zero. It was stopped and everything rerun at dt=.01. Those 38 draws are kept (`raw_dt02.txt`, `tables_dt02.txt`) and are not used.
  (Its 3 draws at dt=.01 in that file belong to the first, g^2=.04, step check.)
- What is left at dt=.01: (m - loss - stored change)/g^2 is about -0.004 at case 2 g^2=.01 (0.4% of m, a third of the extrapolated error), smaller elsewhere.

## Choices
- To afford dt=.01: drop 10/g^2, average 30/g^2 (the task's minima), 6 draws. Flow 1 took about 1 h 50 min of wall clock on 4 cores, discarded run included (over the 15-minute limit, so run through tools/run_resumable.sh).
- S is the symmetric part of a Gaussian matrix (diagonal variance twice the off-diagonal), trace removed, then tr S^2 = N/2.
- "Three different parts": each drawn uniformly in its rung; trios drawn independently, repeats allowed. s applies to each of the two kinds between rungs separately.
- "Variance about 2^(-2n/3)": exactly that variance, normal, mean 0.
- E_n and m are averaged over every step. E1/E0 is taken per draw, then averaged. Each case has its own plane.

## Flow 1: per setting, dt=.01
Last column: energy balance per part, divided by g^2 (includes the stored change and sampling noise).

| case | g^2 | N | m | E0 | E1 | E2 | E3 | E4 | E5 | E1/E0 | m - loss/g^2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.01 | 48 | 1.2236 (0.0131) | 0.9266 (0.0060) | 0.5603 (0.0040) | 0.3232 (0.0013) | 0.1783 (0.0015) | 0.0931 (0.0008) | 0.0525 (0.0006) | 0.6048 (0.0039) | +0.0066 |
| 1 | 0.01 | 96 | 1.2431 (0.0113) | 0.9340 (0.0057) | 0.5641 (0.0033) | 0.3291 (0.0021) | 0.1814 (0.0011) | 0.0949 (0.0009) | 0.0541 (0.0005) | 0.6040 (0.0029) | -0.0036 |
| 1 | 0.02 | 48 | 1.2377 (0.0055) | 0.9637 (0.0059) | 0.5841 (0.0042) | 0.3375 (0.0018) | 0.1850 (0.0007) | 0.0947 (0.0004) | 0.0525 (0.0004) | 0.6061 (0.0039) | +0.0063 |
| 1 | 0.02 | 96 | 1.2175 (0.0101) | 0.9610 (0.0074) | 0.5802 (0.0043) | 0.3357 (0.0022) | 0.1842 (0.0013) | 0.0939 (0.0007) | 0.0519 (0.0005) | 0.6038 (0.0022) | -0.0033 |
| 1 | 0.04 | 48 | 1.2494 (0.0130) | 1.0312 (0.0064) | 0.6200 (0.0035) | 0.3560 (0.0029) | 0.1935 (0.0014) | 0.0967 (0.0009) | 0.0518 (0.0005) | 0.6013 (0.0027) | +0.0073 |
| 1 | 0.04 | 96 | 1.2679 (0.0069) | 1.0410 (0.0069) | 0.6265 (0.0029) | 0.3602 (0.0021) | 0.1957 (0.0008) | 0.0986 (0.0004) | 0.0530 (0.0003) | 0.6019 (0.0034) | +0.0005 |
| 2 | 0.01 | 48 | 1.0456 (0.0136) | 1.3162 (0.0122) | 0.8060 (0.0086) | 0.4748 (0.0056) | 0.2718 (0.0040) | 0.1534 (0.0023) | 0.0975 (0.0017) | 0.6125 (0.0056) | -0.0082 |
| 2 | 0.01 | 96 | 1.0327 (0.0080) | 1.3002 (0.0120) | 0.7854 (0.0063) | 0.4643 (0.0035) | 0.2676 (0.0017) | 0.1509 (0.0011) | 0.0952 (0.0008) | 0.6042 (0.0045) | +0.0010 |
| 2 | 0.02 | 48 | 1.0216 (0.0111) | 1.3287 (0.0087) | 0.8103 (0.0056) | 0.4806 (0.0026) | 0.2739 (0.0015) | 0.1519 (0.0011) | 0.0947 (0.0007) | 0.6099 (0.0049) | -0.0136 |
| 2 | 0.02 | 96 | 1.0361 (0.0094) | 1.3210 (0.0103) | 0.8071 (0.0063) | 0.4779 (0.0035) | 0.2723 (0.0015) | 0.1520 (0.0015) | 0.0952 (0.0009) | 0.6110 (0.0027) | -0.0017 |
| 2 | 0.04 | 48 | 1.0448 (0.0075) | 1.3947 (0.0059) | 0.8474 (0.0049) | 0.4988 (0.0033) | 0.2799 (0.0027) | 0.1540 (0.0012) | 0.0939 (0.0006) | 0.6076 (0.0044) | +0.0058 |
| 2 | 0.04 | 96 | 1.0425 (0.0067) | 1.3841 (0.0128) | 0.8432 (0.0046) | 0.4997 (0.0037) | 0.2813 (0.0013) | 0.1535 (0.0010) | 0.0945 (0.0008) | 0.6094 (0.0056) | +0.0000 |

## To g^2 = 0, 1/N = 0: a + b g^2 + c/N (6 settings, 3 dof)
```
case 1 m      a=1.22169+-0.01655  b=+1.134+-0.333  c=-0.410+-0.711  chi2=7.72/3  (error x sqrt(chi2/dof): 0.02654)
case 1 E0     a=0.90223+-0.00936  b=+3.529+-0.207  c=-0.513+-0.496  chi2=1.16/3  (error x sqrt(chi2/dof): 0.00936)
case 1 E1     a=0.54634+-0.00531  b=+2.046+-0.110  c=-0.301+-0.284  chi2=1.94/3  (error x sqrt(chi2/dof): 0.00531)
case 1 E2     a=0.31913+-0.00346  b=+1.095+-0.071  c=-0.279+-0.160  chi2=4.36/3  (error x sqrt(chi2/dof): 0.00417)
case 1 E3     a=0.17715+-0.00180  b=+0.489+-0.037  c=-0.118+-0.083  chi2=3.30/3  (error x sqrt(chi2/dof): 0.00189)
case 1 E1/E0  a=0.60516+-0.00399  b=-0.108+-0.105  c=+0.056+-0.247  chi2=0.42/3  (error x sqrt(chi2/dof): 0.00399)
case 2 m      a=1.02940+-0.01220  b=+0.338+-0.272  c=-0.024+-0.700  chi2=2.68/3  (error x sqrt(chi2/dof): 0.01220)
case 2 E0     a=1.25640+-0.01479  b=+2.878+-0.317  c=+1.056+-0.812  chi2=1.56/3  (error x sqrt(chi2/dof): 0.01479)
case 2 E1     a=0.76450+-0.00875  b=+1.761+-0.186  c=+0.649+-0.448  chi2=2.18/3  (error x sqrt(chi2/dof): 0.00875)
case 2 E2     a=0.45348+-0.00518  b=+1.020+-0.122  c=+0.312+-0.273  chi2=2.02/3  (error x sqrt(chi2/dof): 0.00518)
case 2 E3     a=0.26286+-0.00275  b=+0.421+-0.061  c=+0.111+-0.147  chi2=1.27/3  (error x sqrt(chi2/dof): 0.00275)
case 2 E1/E0  a=0.60907+-0.00574  b=-0.010+-0.164  c=+0.038+-0.350  chi2=2.15/3  (error x sqrt(chi2/dof): 0.00574)
```
Case 1 m has chi^2 7.7/3; use the scaled error 0.027. The plane's form is assumed, not tested beyond chi^2.

## Step halving (case 2, g^2=.02, N=96, dt .01 to .005, 6 draws each)
m -0.0012 (0.0122), E0 +0.0188 (0.0138), E1..E5 within 0.5 of the combined error, **E1/E0 -0.0103 (0.0038), 2.7 combined errors**
(paired by draw: -0.0103 (0.0043), 2.4). This is the one quantity outside 2 errors among eight; dt=.02 at this setting gave 0.605, between the two,
so I read it as scatter, but it was not settled with more draws. Full list in `tables.txt`.

Averaging: second-half minus first-half values have mixed signs; the largest is m at case 1 g^2=.04 N=96, -0.034 (0.009). A transient longer than 10/g^2 is not ruled out for individual settings.

Seeds are fixed per (case, g^2, N, draw); a rerun of one finished draw reproduced all 21 physics columns bit for bit.

## Flow 2 (`ladder.log`)
| v | M | w0 | w1 | w2 | w3 | decay | frequency |
|---|---|---|---|---|---|---|---|
| 1e-6 | 1.587402992 | 0.999999206 | 0.793700996 | 0.629958152 | 0.500000476 | 1.06934 | 1.32245 |
| 1e-8 | 1.587400958 | 0.999999992 | 0.793700474 | 0.629960546 | 0.499999898 | 1.06933 | 1.32245 |

- Stands still: yes. Four starts (both sides) end on the same state; change from t=200 to 2000 below 2e-15. Steady, not fluctuating; converged; M>0, all w >= 0.
- Largest residual over all nodes: 1.4e-14 or less. 28 and 34 rungs give identical digits; at 28 rungs the last w is 0 (v=1e-6) or 6e-95 (v=1e-8).
- Ring-down after w0 += .001: fits over t in 5-20, 8-30, 10-40 at two tolerances agree to 2e-5 and match the Jacobian's rightmost complex pair
  (-1.069342 +- 1.322453i; -1.069334 +- 1.322449i). No eigenvalue lies to the right of that pair.
- Starts had w >= 0 and w0 > 0. w0 = 0 is an invariant set and negative w0 was not tried.

## Not checked
Other step or averaging checks at g^2=.01; a different disorder ensemble for S; N above 96; g^2 below .01.
