EXAMINER REPORT  mode=EXAMINE  commit=6cd8e3ba95e6d174481825d50b4d812ab678594b (lines committed at 3530c16)

Thorgerd. All numbers are screen-grade, my own code, under run_b/c1..c6. Lines not moved.

| Card | Form | Verdict | Line | Number |
|---|---|---|---|---|
| 6 | F1 moving table | FORM DEAD | miss >30% of (laminar-full), or swirls die | 38-54% and 68-82%, still growing; uv dies |
| 6 | F2 resting state | FORM DEAD | resting mean misses F1's line | heads to laminar; wavenumber prediction not tested |
| 6 | F3 stress account | NO DECISION | fail >0.5 of production over half the gap; pass <0.25 | median 0.51-0.56, sd 0.03 |
| 5 | F1 instant break-even | FORM DEAD | kappa outside 0.35-0.44; laminar forbidden | 0.6244; forbids Couette above Re 20.66 |
| 5 | F2 no growth | FORM DEAD | all modes decay | max rate -0.289, -0.267 u_tau/h |
| 5 | F3 self-made drain | FORM DEAD | kappa; within 2% of F1 | 0.5919; 5.3% below F1 |
| 4 | F1 size equation | PARKED AS EMPTY | names no forbidden field | identity |
| 4 | F2 random stack | not killed | fail >10% and 3 SE; pass <5% | -3.9%, -3.5%; 5/sqrt3 confirmed |
| 4 | F3 count | PARKED AS EMPTY; Gaussian reading not failed | 0.05 | f - arccos(c)/pi = 0.009, 0.0001 |
| 3 | F1 mean-pressure crowd | FORM DEAD (conceded by card) | no steady state with G != 0 | confirmed |
| 3 | F2 age, q=0 | FORM DEAD (see caveat) | max q / max dU >0.3 | 19.1 |
| 3 | F3 edge fan | FORM DEAD | a lasting fan strictly inside stable set | Gaussian, forced Stokes |
| 2 | F1 local law | FORM DEAD; CORE HIT | a,b >0.1 (core >0.25); >1% blow-up | a=-0.286, b=-0.400; 100% |
| 2 | F2 ball momentum | FORM DEAD (as written) | laminar stress non-zero; 0.2-0.8 | r^2 U'^2/5 non-zero; rate 0.600 S passes |
| 2 | F3 crowd | FORM DEAD | |<Q>|/<|Q|> >0.1 | 0.26-0.30 |
| 1 | F1 pair ledger | NO DECISION | factor 2; N-body >3 SE | mu=.001: 1.7 SE |
| 1 | F2 lane-swapping gas | not killed | factor 3; trend sign | D=0.09-0.15 against 0.114; rises with mu |
| 1 | F3 locked pair | FORM DEAD (first line) | exact non-zero, form zero | 0.400 against 0; second test passes (<0.1% of peak) |

Ideas: card 6 PARKED, core hit (numerical). Card 5 PARKED, core untouched. Card 4 PARKED. Card 3 PARKED, core untouched. Card 2 PARKED, core hit. Card 1 ALIVE (not tested beyond these), core untouched.

## Card 6
Waleffe flow, box 1.75pi x 2 x 1.2pi, grids 24x32x24 and 32x48x32, mean over x and z. Solver checked: laminar residual 5e-17; nonlinear term against an independent advective form 5e-16. Fact 1 holds (work of dropped term 1e-17, both codes).
- Re 400 was unusable: full turbulence lasted on the coarse grid and relaminarised on the fine one. Decided at Re 1000: full turbulence lasts 1200 units on both grids, block spread 3-4%, profiles differ 1.8% between grids.
- QL started from a full turbulent state: |QL-full|/|laminar-full| = 0.68 then 0.82 (coarse), 0.38 then 0.54 (fine) in successive windows. The QL numbers are transients, not converged values; both exceed 0.30 and grow, and max |uv| falls (coarse to 2e-6; fine 20-fold). At Re 400 QL went to laminar, also from random starts and in 2Lx, 4Lx.
- F3: two writings of the dropped term agree. Fraction of interior heights above 0.5: 0.67/0.73 (coarse, sd 0.10), 0.61/0.65 (fine, sd 0.15). Median excess over the line is below the spread. Not a pass either.
- Core: order-one miss in one minimal box at one Re. Evidence against, not exact; not CORE DEAD.
- Worth another look if: in a larger box or at higher Re, where full turbulence lasts, the same code without swirl-on-swirl sustains uv with a mean within 30%.

## Card 5
- F1: no-slip pushed to ln y=-64, steps 0.02/0.01 agree to 1e-5, 1/L extrapolation 0.6244 (card 0.624). Margin 0.18 above the fail line. Rotation: threshold blind (reported only). Worth another look if: the drain is not the scalar mean viscosity in the energy norm and gives 0.38-0.41.
- F2: Cess mean, kappa 0.40, B about 5.0; Re_tau 1000 (N=128,192) and 5000 (256,320), agreeing to 1e-5; same sign with B about 5.8. Solver reproduces Re=10000 Poiseuille c=0.23753+0.00374i. 640 trial-mean eigen-solves plus 4 checks. Worth another look if: another drain makes this mean marginal.
- F3: 0.5919 (card 0.5919). M dv/dt=-kappa A v checked by hand only. Worth another look if: an exact self-viscosity equals the break-even value and both lie near 0.40.
- Core: F1 and F3 share one shape and reason, F2 fails differently. Untouched.

## Card 4
- F1: dw/ds+3w=r^2 lap u_r holds to 1e-15 on a mode; it forbids no field.
- F2: decaying DNS 48^3, 64^3, nine snapshots of one run each (so SE is understated), skewness -0.41. Turn program matches the exact Gaussian lambda within 1.3%. Mean over r=0.3-0.9 is inside 5%; the two small radii alone are -6 to -9% (between pass and fail), none reaches 10%. No inertial range at this Re, so the card's own kill (2.89) is untested.
- F3: homogeneous shear S=3, St 2-4, both grids.

## Card 3
- F1: particles give mean u = G t; in a y^4 well u'v' mixes to zero. Excludes every non-arcsine cross fan. Worth another look if: the pressure is per realisation (that is F2).
- F2: Re 5772.22, alpha 1.02056, N=100,140; momentum/T equations and the q wave agree, 19.14 (N=100) and 19.16 (N=140); identity q=u-G T to 6e-10; 2 eigen-solves. CAVEAT on the line: the Reynolds analogy, which works to 10-20% in turbulent wall flows, would also fail this TS test, so the line's known-model check does not hold. Run as written; the form claims q=0 exactly. Worth another look if: q=0 is claimed only as a turbulent-flow approximation with a stated reason and tested there.
- F3 (by hand): Stokes flow under weak Gaussian forcing is steady, Gaussian, strictly stable, with no interior minimum. Read vacuously the condition admits it and then excludes nothing. Worth another look if: restricted to unforced nu=0 states and derived there.

## Card 2
- F1: synthetic field 32^3, 64^3: a=-0.258,-0.290, b=-0.418,-0.409; Wick quadrature: -0.286, -0.400 (-2/7, -2/5; the published values, from memory). Restricted Euler: all 10^4 starts exceed 1e3 |A0| (two step sizes). Core hit per the line. I do not call CORE DEAD: the exact result is for a Gaussian crowd of independent swirls (the card's own argument), not a Navier-Stokes solution. Worth another look if: in computed turbulence the conditional deviatoric Hessian is small beside the local terms. The 2-D report-only item was not run.
- F2: out on the laminar line only because the card leaves the mean inside A. Worth another look if: a stated rule removes it.
- F3: <Q>/<|Q|>=-0.29 (no shear), -0.29 (S=.5), -0.26 (S=1) at t=1/rms|A|; 2e5 and 8e5 samples, two steps; <A12> keeps S. Worth another look if: the closure keeps <tr A^2>=0.

## Card 1
- F1: N=60, band H=20, meeting time L/(S Y_s) = 7.4, 46; starts closer than 0.3 Y* excluded (my choice). mu=.01: ratio N-body/pairs 0.89 (N-body 3.9 SE; 1164 starts; smaller-step run too noisy, 1.9 SE). mu=.001: ratio 0.98 but 1.7 SE (293 starts). Needs about 4x the starts.
- F2: single pair invariant exact; z from trajectories 2.63, 1.84 (formula 2.63, 1.76). mu=.01: D=0.146-0.150 (t=50-100), 0.09 (t=200); mu=.1: 0.34-0.60 (t=4-16); band-edge saturation later. Steps differ 0-5%, within sampling. D includes non-swap wandering.
- F3: 0.400 by moments and Monte Carlo (2e5, 8e5). Out as a general momentum rule; the card says itself it vanishes in plain shear. Worth another look if: claimed only for flows with mean vorticity gradient, with another carrier for plain shear.

## Cost, conduct, not checked
About 70 core minutes, over the brief's 60. At most 2 processes. I stopped two of my own point-vortex processes (stuck on close pairs). A first Couette energy routine (c5/other.py) was wrong (13.3); couette.py replaces it (20.66). No benchmark row, scored flow, closed file or repository change; 0 benchmark wall solves. I opened none of the barred folders.
Not checked: card 6 at another box at Re 1000, other forcing or a wall flow; card 4 inertial range; card 1 in 3-D; literature (all from memory).
