# UNFINISHED. Card: stir the spin, second version

GROWER REPORT  idea=stir the spin  commit=e78898e (packet)  first version: d937d15. Grower: Freya.

Stopped on request before the second round was complete. All numbers are screen-grade. No rule here has passed any test.
**The main open failure, first:** the law I put forward does not yet give a grid-converged velocity profile when solved.

**Exposure.** The second seed's author had read simulations of a spinning channel, and the seed quotes them. The seeds quote a rough-wall channel where zero
stress and maximum speed separate. No constant was set on such flows. This round I had the archive's facts and one line each from four colleagues (Maya);
I borrowed one element, from Ines: an eddy's push is turned by the mean flow and pressure, and the stress is the tilt that survives (section 6).

## 1. Core and what the exact budget forces

Momentum changes only by a flux of spin: -d<uv>/dy = <v om_z> - <w om_y> (parallel mean flow; checked symbolically). Parcels do not keep their spin in 3-D,
but the mean spin is conserved exactly, so this is an identity. The content must be in how the flux depends on the flow.

- **The two streams are not free.** J = D S' + V S must be the derivative of a stress that vanishes at walls, so V = D' and J = (D S)'. The balance sets the
  shape of the profile; the size of D sets the steepness.
- A scalar spin diffusivity f = -curl(D om_abs) makes torque out of solid rotation. The symmetric completion is div(2 D S), where the frame spin cancels.
- "Zero absolute spin, no transport" is not a law: shear-stress production is <vv>(S - 2 Om) + 2 Om <uu>.

**What is left of the core after this:** spin decides how long an eddy lasts, and so how far it reaches. Stiff spin (a strong spin gradient inside the eddy)
means a shorter eddy.

## 2. The form put forward: F5, a carried ball of spin

Parallel flow; S = dU/dy, K = turbulence energy, d = distance to the nearest wall (infinite where there is none), nu viscosity.

    size      1/r² = 1/d² + <S²>_r / (c_t² K(x0))       <.>_r : average over the ball of radius r centred at x0  (solve for r; r <= d)
    viscosity nu_t(x0) = a r sqrt(K) f,                  f = 1 - exp(-sqrt(K) d / (nu A))
    source    F(x0) = nu_t <S>_r                         (in general flows: ball average of the strain S_ij)
    stress    tau(x) = sum over balls that cover x of F(x0)/volume(x0)       (spread back by the same ball)
    energy    dK/dt = tau S - eps + div((nu + nu_t) grad K),   K = 0 at walls
              eps = C_e K^(3/2)/r * f_e + 2 nu K/d²,      C_e = a c_t²/1.55

In a slab the ball average has weight 3/4 (1 - s²), s = (y - y0)/r. Three versions of f_e: **F5** f_e = 1; **F5b** f_e = f; **F5c** f_e = 1 - exp(-sqrt(K) d/(115 nu)).
**F5w** is the same law with a soft-edged ball (Wendland weight (1-rho)^4 (4 rho + 1), support 1.732 r, capped at d) for gathering and spreading.

| Constant | Value | Set by | Kind |
|---|---|---|---|
| a, A | 0.268, 56.8 | channel stresses a priori, Re_tau 547 to 4179; ranges set before the fit: a 0.05 to 1, A 5 to 300 | fitted |
| c_t | 0.312 / a = 1.166 | plain shear without walls: b12 = -a c_t/2 = -0.156 | fitted there |
| 1.55 (in C_e) | plain-shear production over dissipation | homogeneous shear | read from data |
| A_e (F5c only) | 115 | channel Re_tau 1000 dissipation budget, a priori | fitted |
| d = nearest wall (factor 1), ball weight, both damping shapes, diffusion factor 1 | - | - | assumed |

**Chosen after sight:** the size rule (after F3 failed in the boundary layer), sqrt(K) in the damping (after F1a), factor 1 on d (a free fit gave 0.85 to 0.90),
f_e and A_e (after the F5 solve failed).

**Answer to "what ends an eddy where nothing stands".** Its life. Reach = speed x life, speed sqrt(K), life 1/(rms spin over the eddy itself). The rms holds
the mean spin and its gradient: where mean spin dominates r = c_t sqrt(K)/|S|; where spin passes through zero r goes as (sqrt(K)/|S'|)^(1/2), a Rhines length that
was not put in by hand. In plain shear r is finite. **In decay without walls there is no spin, r is infinite and no dissipation is defined: one carried size or
rate is missing.** A wake was not tested.

**Sign of stiffness.** With the speed carried, spin can only act on the life, so stiffness must lower transport. A priori, in the channel core the rms spin
(with stiffness) beats the mean spin: rms ln error 0.071 against 0.133 above y/h 0.6, and 0.092 against 0.198 above 0.85.

**Prior art, said plainly.** In a shear layer F5 reduces to tau = 0.31 K, Bradshaw's relation; the SST limiter has nu_t = a1 k/spin; lengths from sqrt(k)/shear and
Rhines lengths are old. Not checked against the literature this round. What I have not seen is the ball that gathers and spreads; the archive has relatives only.

## 3. A priori results (measured S and K in, stress out; error = rms of ln(model/data), y+ 5 to y/h 0.97)

| Channel Re_tau | 547 | 934 | 2003 | 4179 | all |
|---|---|---|---|---|---|
| F5 | 0.12 | 0.072 | 0.070 | 0.115 | 0.097 |
| F5, second code (pchip, Gauss, root finder) | 0.124 | 0.077 | 0.067 | 0.111 | - |
| F5w (soft ball) | 0.119 | 0.074 | 0.062 | 0.103 | 0.092 |
| **control: same law, no ball** (local, same constants) | 0.26 | 0.27 | 0.26 | 0.29 | 0.27 |

Second code on other simulations: Bernardini 1000 and 4100: 0.069, 0.104; Lee-Moser 1000: 0.065.

| Control or ablation (channel, all) | error |
|---|---|
| tau = a1 K, damped (2 constants) | 0.36 |
| smaller of a1 K and mixing length (3) | 0.21 |
| harmonic sum of the two (3) | 0.25 |
| capped mixing length, no K (3) | 0.45 |
| mean spin in the life (no stiffness) | 0.11 |
| no room d (life only) | 0.13 |
| no life (room only) | 0.15 (and 3.9 to 4.5 times too high at the boundary-layer edge) |
| viscosity spread, strain taken at the point | 0.15 |
| size from the spin at the centre only | 0.15 |
| size from a carried rate eps/K (Re_tau 1000 only) | 0.19 free, 0.32 tied |
| a x1.5 and /1.5 | 0.41, 0.42 |
| c_t x1.5 and /1.5 | 0.29, 0.35 |
| A x1.5 and /1.5 | 0.21, 0.18 |
| factor on d /1.5 | 0.19 |

**Boundary layer, never fitted**, model/data at y/d99 = 0.05, 0.2, 0.4, 0.6, 0.8, 1.0:

| Re_tau | F5 | rms ln to 0.9 |
|---|---|---|
| 359 | 0.89 0.77 0.84 0.91 1.00 1.27 | 0.17 |
| 1272 | 0.97 0.94 0.98 1.02 1.08 1.32 | 0.06 |
| 1990 | 1.03 0.97 1.00 1.06 1.10 1.41 | 0.09 |

The control without the ball: 0.17 to 0.21. The first version's F3 was up to 25 times too high at the edge.
**Caveat:** this is with measured K. K does much of the work at the edge.

## 4. Solves (smooth channel and pipe; momentum solved linearly with sizes frozen, then sizes and K updated)

Channel, bulk velocity integral in u_tau units (compared between my forms only):

| Re_tau | F1 | F3 | F3c | F5 | F5b | F5c |
|---|---|---|---|---|---|---|
| 750 | 19.5 | 19.4 | 18.8 | 45.8 | 23.4 | 18.7 |
| 1500 | 21.5 | - | 20.7 | - | 25.6 | 20.8 |

- F5 laminarises the buffer layer: its eps counts the wall twice (model/data 4.5 at y+ 10, a priori). F5b: 1.85. F5c: 1.28 (rms ln 0.15 for y+ 3 to 600).
- Bulk values converge (F5b, F5c: 0.1% or better over three grids). **Point values of S do not**: 7 to 15% between grids, with grid-scale rises.

Pipe, R+ = 3327.5 (data pack's open condition; guard clear before each solve). U+ at y/R = 0.0106, 0.025, 0.057, 0.133, 0.31, 0.73:

| | U+ | state |
|---|---|---|
| F5, grids 81 to 161 | 16.8 19.8 22.4 25.0 27.7 30.3 | bulk steady to 0.4% |
| F5c, grid 101 | 13.37 15.51 17.72 20.24 22.93 25.89 | iteration converged; large rises in S |
| F5c, grid 121 | 13.38 15.51 17.71 20.21 22.88 25.50 | converged in one run, **failed to converge in a second, gentler run** |
| F5c, grid 161 | - | **diverges** (two tries) |
| data pack | 13.71 15.77 17.78 20.07 22.52 25.51 | |

**No F5c pipe number is converged, so none is a result.** The grid-121 closeness to the pack must not be quoted as agreement. F5 is far from the pack.

## 5. Is it well posed

- **With sizes and viscosities frozen: yes.** The spread is the adjoint of the gather, so the momentum operator is nu + A^T D A with D >= 0: symmetric positive
  definite, one solution, |change in S| <= |change in stress|/nu. Its condition number at the Re_tau 750 solution is 61.
- A uniform ball's Fourier transform has zeros (first at k r = 4.49), where only viscosity holds a ripple. The soft ball's transform is positive (numerically, k R < 40).
- **With sizes depending on S: not shown, and the runs say no.** With the size frozen at 0.4 d the profile converges (0.9% between the two finest grids, soft ball).
  With the size from the ball's own spin it does not. Tried: finer size search; soft ball; mean-spin size (worse); point-spin size (diverges); size averaged
  over the eddy's own ball (3 to 20%). This is the feedback to break, and I have not broken it.

## 6. Turning frame: an eddy with a life is lopsided

Born isotropic, turned by mean flow and frame (no pressure), dying at random with mean age T = x/S: R - T (M R + R M^T) = isotropic, M = -(grad U + 2 Om x).
In parallel flow the shear stress is multiplied by **1/(1 + 4 Ri x²), Ri = R(1 + R)**, R = 2 Om/S. No constant beyond x, set by plain shear. Ri is Bradshaw's number;
corrections of this shape exist in print (from memory, not checked). It gives nothing new at R = 0, and it is exactly symmetric about R = -1/2.

**Blind prediction** (homogeneous; isotropic start; x = 0.6073 from late b12 = -0.156; eps = 0.201 K S). The given S k/eps = 18 and Taylor Reynolds number do not enter:
this form has no dissipation of its own, a real weakness. Checked by matrix exponential.

| R | K/K0 at St 2, 4, 6, 8, 10, 14 | at St 8 with x /1.5 to x1.5 | late b11, b22, b33, b12 |
|---|---|---|---|
| 0 | 1.12 1.40 1.74 2.18 2.71 4.23 | 1.27 to 3.48 | .118 -.059 -.059 -.156 |
| -1/2 | 1.19 1.75 2.61 3.89 5.79 12.8 | 1.62 to 10.6 | .036 .036 -.072 -.200 |
| -1 | as R = 0 | as R = 0 | -.059 .118 -.059 -.156 |
| -3/2 | 0.96 0.90 0.85 0.80 0.76 0.67 | 0.76 to 0.70 | -.088 .124 -.035 -.086 |
| +1/2 | as R = -3/2 | | .124 -.088 -.035 -.086 |

The other model I have (F4, a standard isotropisation-of-production stress model, constants from plain shear and decay; uses S k/eps = 18) disagrees strongly:
K/K0 at St 8 is 11 (R=0), 31 (-1/2), 18 to 24 (-1), 1.7 to 3.5 (-3/2), 1.35 to 1.5 (+1/2). Treat the spread between the two as the honest uncertainty.
Without pressure my normal stresses are too weak in plain shear (b11 .118 against .212).

## 7. The integral constraint (the law I had not built)

tau = integral from the wall of (D S' + lambda beta S), lambda fixed by tau = 0 at mid-channel, D = k y(1-y/2) sqrt(K) f, beta = sqrt(K) f (the return is now independent).
lambda comes out 0.62 to 0.65 at all four Reynolds numbers, but the stress goes **negative** in the lower channel (error 17.7; local control D S with the same two constants: 0.19).
The constraint fixes one number, while the wall needs the two streams matched height by height. In Couette flow both integrals vanish by symmetry and lambda is undefined.
**Only one shape of beta was tried**, so this closes that form, not every integral law.

## 8. A layer between two walls with unequal stress (prescribed profiles, no solve, no data)

Zero stress lies beyond the velocity maximum, toward the weakly stressed wall. Eddy-viscosity laws say 0.

**Prediction (F5): at wall stresses 4 : 1, offset 0.027 H** (gap H), range 0.023 to 0.037 over three shear profiles and an assumed K profile; 2 : 1: 0.014 H (0.012 to 0.020).
The core asks for the nearest wall (the ball must fit in the fluid). **Against it: below 0.01 H, above 0.06 H, or the other sign.**
First version: F3c gave 0.09 H and F3 0.008 to 0.021 H. The number has moved with every definition of size; the sign has not.

## 9. The first version's forms (kept)

All a priori on the four channels unless stated; definitions in the first card (commit d937d15).

| Form | What it is | error | main fault |
|---|---|---|---|
| F1 | point: nu_t = (k d f)² Q, Q = sqrt(S² + (c k d S')²), damping by sqrt((nu+nu_t)Q) d/nu; k .3512, A 21.89, c .639 | 0.34 | poor fit. It is Prandtl's extended mixing length |
| F2 | carried K, Rhines length | 0.16 | solve far from F1/F3; needs coupled Newton |
| F3, F3c | ball gathering and spreading, size from d only | 0.092, 0.084 | fails in the one-wall outer layer; c_r x/1.5 gives 0.2 to 0.4 |
| F4 | stress model for the turning frame | - | standard; misses its own calibration |

Dropped before: spreading only; tau = D(S - 2 Om); -curl(D om_abs); pure spin-over-gradient length; F1 with damping from the spin alone.
Dropped or set aside now: integral-constraint law (7); F5p, point-spin size, carried-rate size (3).

## What would kill each form, and the core
- **F5:** no discretisation that converges its profile; or, once converged, channel or pipe rows missed by more than the standard models miss them.
- **The ball:** a no-ball law with the same constants fitting channel and boundary layer as well (tried five: none).
- **The core** (stiff spin shortens eddies): a solved or measured flow where the mean-spin life does as well as the rms-spin life in the region of strong spin gradient.

## QUESTIONS FOR THE LIBRARIAN
1. Has any law with an eddy size solved from a window average of the shear been solved here, and how was the size feedback kept stable?
2. Has a 1/(1 + C Ri) rotation factor been tried, with what C?

## DONE, OPEN, UNCHECKED
**Done:** one-wall size rule derived and tested a priori (channel, boundary layer); controls and x1.5 runs for F5; sign of stiffness a priori; integral-constraint law tried;
rotation factor and blind table; frozen-problem well-posedness; offset for F5; second code for F5 a priori and for the blind table.
**Open:** a convergent F5 solve (channel profile and pipe); decay (needs a carried size); a wake; F5 pipe against channel; the soft ball inside the size rule itself;
F5 in tensor form for curved and 2-D flows (only the pipe's parallel case is coded); a dissipation that uses its own history for the blind case; prior-art check.
**Unchecked numbers:** the F5 offset (second code: finer points only); pipe solves (one code); ablations, controls and x1.5 runs (one code); the integral-constraint fit
(one code); the boundary-layer rows (one code); condition number and ball transforms (one code); "Bradshaw", "SST", "in print" statements (from memory).

## Files, solves, comparisons, slips
**Files:** as in the first version (packet, seed files, datapack, row guard head, channel data, one paper), no new ones; no new paper read.
**Solves:** 28 in the first round, about 62 in this one, all smooth channel (Re_tau 750, 1500) or pipe (Re_D 1.4458e5) through the guard, unconverged ones included.
**Comparisons with data:** not counted one by one; roughly 40 laws or variants against four channels and about 15 against three boundary layers, so of order 200
law-times-flow comparisons, plus two pipe rows in section 4.
**Slips.** (1) I compared solved pipe profile points with the data pack's (a calibration flow); the packet says "a priori only" for the channel and I am not
sure it did not mean the pipe too. F5c's A_e was set before that solve, from the channel budget, and nothing was changed after it except the iteration's relaxation.
(2) I pushed nothing during this round until now. (3) A second-code script first carried the old x in three of four places; fixed, and a third method agrees.
(4) First round: one paper read through a web helper.
