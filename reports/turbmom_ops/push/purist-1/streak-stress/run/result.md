# Version 2.2's energy equation for small swirls in a steady streak on a shear (Gudrid, 1 January 2027)
Unjudged, one hand, an exact solution against the printed closure; no flow run.

## The equation for X holds
Small swirl linearised on U + a, k·u = 0, dk/dt = -A^T k: du_k/dt = L u_k - i sum_q a_q P_k[(k.e_x) u_m + e_x (q.u_m)], m = k - q. So V(k,q) as in the task (pressure included).
With k.e_x = 1: V = -i P_k (I + e_x q^T). <du_k u_k^H> at second order has two pieces: u_m perturbed by a_(-q) (gives G_m V(m,-q) R_k G_k^H) and u_k perturbed by a_q (gives G_m R_m V^H G_k^H),
with <a_q a_q^H> = D e_x e_x^T. Both carry V(k,q)(t) on the left: the task's X. The third term of a three-leg exchange (the swirls acting back on the partner) is absent because the partner is given.
In use: X = D sum_q int dr P_k(I+e q^T) G_m [R_m (I+q e^T) P_k - P_m (I - e q^T) R_k] G_k^T.
G: (3)-(8) reduce to form22's terms (C_q = D e_x e_x^T at all times; c_q(t,r) = D e_x (t-s)). The sign of (7)'s first term cancels between q and -q here. Checked against form22 at d = .25: answers agree to .005 (check.txt).

## Check at second order (second.txt): passes
(R(s) - R(0))/s^2, totals, closure minus exact, d = .001, time step extrapolated from 32 and 64 steps. Exact values at St = 4: E 1.61, F -.187.
| s | E miss St 1, 2, 4 | F miss St 1, 2, 4 |
|---|---|---|
| .1 | .00003, .0009, .0175 | .00002, -.0002, -.0089 |
| .05 | .00002, .0003, .0045 | .00000, -.0001, -.0023 |
| .02 | .00001, .0001, .0008 | .00000, -.0000, -.0004 |
Falls as s^2. In d (s = .02, 64 steps, E at St 4): .0055, .0023, .0015, .0013 at d = .1, .05, .025, .001, i.e. as d^2. In the step: .0026 (32), .0013 (64).

## Table: E and F over E(0), all waves
2.2 and s = 0 are each also given as a ratio to exact.
| s | St | E exact | E 2.2 | E s=0 | 2.2/exact | s0/exact | F exact | F 2.2 | F s=0 | 2.2/exact | s0/exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| .5 | 1 | 1.1659 | 1.1660 | 1.1330 | 1.0001 | .972 | .2636 | .2637 | .2647 | 1.0004 | 1.004 |
| .5 | 2 | 1.6409 | 1.6456 | 1.5196 | 1.003 | .926 | .4902 | .4885 | .5002 | .997 | 1.020 |
| .5 | 4 | 3.2355 | 3.3112 | 2.8600 | 1.023 | .884 | .7689 | .7314 | .8066 | .951 | 1.049 |
| 1 | 1 | 1.2618 | 1.2639 | 1.1330 | 1.002 | .898 | .2601 | .2605 | .2647 | 1.002 | 1.018 |
| 1 | 2 | 1.9709 | 2.0201 | 1.5196 | 1.025 | .771 | .4667 | .4462 | .5002 | .956 | 1.072 |
| 1 | 4 | 4.1753 | **no limit** | 2.8600 | - | .685 | .7016 | **no limit** | .8066 | - | 1.150 |

Of the streak's own effect (value minus s = 0) 2.2 takes: s = .5, St 2: E 104%, F 116%; St 4: E 120%, F 199%. s = 1, St 2: E 111%, F 161%.

## s = 1, St = 4: 2.2 has no d -> 0 value (main.txt, dsmall.txt)
| d | .5 | .25 | .125 | .0625 | .001 |
|---|---|---|---|---|---|
| E (64 steps) | 4.85 | 4.77 | 4.61 (32 steps 4.64) | 3.31 (32: 2.59) | anything from -1e18 to -88 |
| F (64 steps) | .368 | .426 | .534 (.509) | 1.60 (2.10) | same |
At finite d (.125 and above) the waves near y0 = 2, 4 are converged in z points, roughly in step. As d -> 0 the answer G itself grows without bound (y0 = 2, z = 0, G_yy at St 3: .35, 2.6, 8.1, 19 to 59 for d = .5, .25, .125, .001), faster with more z points. Earliest trouble seen: about St = 2.5 at y0 = 2. I read this as the d -> 0 equations being ill-posed in z there; that is a reading from these numbers, not a proof.
At s = .5 up to St = 4 and at s = 1 up to St = 2 the limit exists (d = .01 and .001 agree).
**R not positive.** At St 4 some waves have R with a negative eigenvalue: at s = .5, y0 2.8 to 3.3 (3 of 48), down to -1.7 against a trace of 30, at d = .001 (none at d = .125 in the three checked); at s = 1 many. None at St 1, 2. 1c's cap is not applied (the task's reading omits it); where it would act, 2.2 with the cap is not what was solved here.

## Method and errors
z on the whole line, z = a tan(theta), trigonometric collocation (49 to 129 points); z +- d read by interpolation, so d is free of the grid. y0 = 1.5 + 2.5 tan(phi), 48 points. Linear motion carried exactly, exchange by the trapezoidal rule, implicit in R. Exact: rays on a grid of starting waves, Gauss-Hermite in g, RK4.
Numbers in the table: 129 z points, 32 steps, plus the step correction (64-32, times 4/3) from 97 points (s = .5) or 49 (s = 1).
| Source | size (E, F) |
|---|---|
| time step after extrapolation (32/64/128 at s = .5: ratios 4) | < .0002 (s = .5), < .001 (s = 1, St 2) |
| z points, 97 to 129 | < .0002 |
| number of y0, 48 to 72 | < .000002 |
| d, .01 to .001 (s = .5; s = 1 up to St 2) | < .00001 |
| range | none cut: all waves; at s = 0 closure and exact agree to .00007 |
| exact: finer grids | < .0001 |
So ratios are good to about .0005 (.001 at s = 1).

## Choices
Totals over the whole (y0, z) plane, each side on its own grid. Exact's spectrum is taken at the current wave. No cap. (7) as printed (irrelevant, see above). Finite-d values at s = 1, St 4 are listed, none picked.
## Not run
A second program; the cap; streaks that sway or end; St beyond 4; whether s = .5 loses its limit after St = 4.

Programs: closure.py.txt, rays.py.txt, run.py.txt (`run.py main|second`), check.py.txt, zfine.py.txt, dsmall.py.txt. Copy to `.py` to run. check.py also needs form22.py and a closure_dbg.py (closure.py with `G=G,th=th` added to solve's last return).
