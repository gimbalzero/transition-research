# Screen S-V2-3: the same linear dynamics in the real pipe. Plan

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

> **CLOSED 2026-12-22: undecided.** The N = 0 control failed line (c). Judge's ruling: this version is closed; it may only come back as a new, judged version, with nothing run at N > 0 before that. The corrections
> the ruling asks for are at the end of this page. The text above that section is kept as committed, including statements the ruling found wrong.

Written 2026-12-22, before any run on the pipe, N = 0 included. Script: `screens/screen_v2_3.py`. Screen-grade; diagnosis only.
**Nothing at N > 0 is run before the judge's yes.** The control (N = 0) is run after this page is committed.

**Question.** S-V2-1 failed with a homogeneous, point-by-point linear theory. Was *local homogeneity* the broken part? Everything else is kept; only the geometry changes.

**No rule or constant is tested, and nothing is adjusted.**

## What is computed
- The linearised Navier-Stokes equations about the simulated mean (U_z, V), for every (m, k_z), with walls, axis, viscosity and curvature exact.
- *Loss:* every eddy loses energy at the rate 1/T(r), T = 0.38 k/eps at that radius and that N. The value 0.38 is S-V2-1's.
- *Forcing:* white in time, isotropic and divergence-free. Steady covariance by one Lyapunov equation for each (m, k_z).
- *Its size cancels:* the covariance is linear in the forcing covariance and the mean is given, so every ratio below is free of the forcing's overall strength.
- *Taken from the simulations* (Re_tau0 1140 series, not a row): U_z, V, k, eps at each N; k and eps at N = 0 for one forcing shape. **So this is a consistency test, not a prediction,** and all these data had been seen.

**Forcing shapes, fixed from N = 0 or geometry, the same at every N.** Each has a strength g(r) and a von Karman spectrum with peak wavenumber K_e = 1.74/L.

| Shape | g(r) | L(r) |
|---|---|---|
| uniform | constant | 0.5 R |
| local k-eps | eps(r) at N = 0 | k^1.5/eps at N = 0 |
| wall distance | 1/y | 2.86 y (log layer, ledger #2) |

1.74 = 0.747/0.43: integral scale over peak scale in the von Karman spectrum, and integral scale over k^1.5/eps at high Reynolds number. Both are textbook values, from memory. They are chosen.

## Quantities (medians over r/R 0.3 to 0.7)
- **F** = coefficient |u_r u_z|/(u_r u_r |U'| k/eps) at N over the same at N = 0. This is the data's own definition: 0.86, 0.71, 0.51, 0.26, 0.21.
- **Net torque** <u_r u_theta> - nu r (V/r)' over |u_r u_z|. The mean momentum needs zero. It is computed at the simulated swirl and at V multiplied by r^(-0.15) and r^(+0.15), S-V2-1's tolerance on the exponent.
- |u_theta u_z/u_r u_z|: printed, no line, because its simulated values are from other Reynolds numbers.

## Lines

| Line | Holds if |
|---|---|
| **C control, N = 0,** for every shape | (a) coefficient over the simulated one, median 0.67 to 1.5; (b) its largest over smallest value in the band at most 1.35; (c) u_r u_z over r, which the momentum balance makes constant, largest over smallest at most 1.5 |
| **G1 stress** | F over data within 0.74 to 1.35 at all five N |
| **G2 swirl balance** | the torque is positive at exponent -0.15 and negative at +0.15, at all five N: the balanced swirl lies within 0.15 of the simulated one |

- *Numerics:* four settings: base; twice the radial cells; twice the k_z points with a finer set of m; twice the largest wavenumber. F must agree within 2%, and the torque signs must be the same. Otherwise that N is undecided.
- *An unstable mode* (growth rate above zero) means no steady state. G1 and G2 then fail at that N, reported as "no steady state".
- *Forcing:* a line counts as holding or failing only if **all three shapes** say so. Otherwise: undecided, set by the forcing.
- *If C fails for any shape,* the screen is undecided, whatever G1 and G2 would give, and N > 0 is not run without a new ruling.

## What each outcome means

| C | G1 | G2 | Reading |
|---|---|---|---|
| fails | - | - | undecided. The package can't describe the plain pipe well enough |
| holds | holds | holds | local homogeneity was the broken part, for this package. Point-by-point closures of this kind are out for the pipe; the layer form lives. The nonlinear part is not thereby shown right |
| holds | holds | fails | the stress comes right with a swirl that would not last: no support for either side |
| holds | fails | holds | geometry repairs the swirl, not the stress: A0 was part of it, something else is too |
| holds | fails | fails | geometry alone does not repair the package. **This does not prove the nonlinear part guilty:** the lifetime (0.38, local, rotation-blind), isotropic forcing and white-in-time forcing remain, and the screen can't separate them |
| any | undecided | or undecided | undecided |

In no case is a constant, shape or lifetime changed afterwards.

## What this adds after S-RENEW (`ideas/v2_rival.md`, branch `claude/b1d-v2-rival`, not run when this was written)
S-RENEW keeps local homogeneity, uses the simulated shear, and lets an eddy's life depend on its direction. Its printed control is equal lives at the simulated shear: S-V2-3 without the geometry. S-V2-3 minus that control is the effect of geometry alone.

| S-RENEW gives | Then S-V2-3 |
|---|---|
| all lines met | **is pointless:** the pipe is explained with local homogeneity, so A0 is not what broke. Not run |
| L4 alone fails (convex wall) | **is pointless** for the same reason: the pipe lines were met. Not run |
| its *control* inside the band at every N | **is pointless:** equal lives work at the simulated shear, so there is nothing for geometry to explain. Not run |
| L1, L2 or L3 fails, control outside | worth running: both local versions then fail, and A0 is the assumption they share |
| no verdict (grids, no root) | worth running: it uses neither the renewal law nor a root |

**So S-RENEW should run first.**

## Checks made before this page (`--test`, `--time`; made-up mean flows only)
- *Against homogeneous theory.* With small eddies and a uniform lifetime the middle of the pipe must give S-V2-1's theory at the local gradients. Largest difference in any stress, over the energy: 0.004 (axial shear),
  0.012 (with rotation), 0.005 (with rotation and swirl shear). The line was 0.02: PASS. No published forced-pipe number was available to me.
- *First version failed this test* (0.023): the forcing reached beyond the largest wavenumbers kept, which biased directions. Corrected; the line was not changed.
- *Weak spot:* the differences sit in the azimuthal stresses, about 5 to 10% of u_r u_z. A torque closer to zero than that is not significant.
- *Run time,* from a timed small case: 0.16 s for a mode pair with 4 mean flows. About 2 minutes for the base setting with all 16 mean flows, 10 to 15 minutes for all four settings.

**Expected, written now:** C holds for all shapes: 35%. If it does: G1 25%, G2 30%, both about 10%.

**Count for M:** control 3 (three shapes); the screen 30 (three shapes, five N, F and torque).

## Prior art
| Work | Status |
|---|---|
| Stochastically forced linear shear flow: Farrell & Ioannou 1993; Bamieh & Dahleh 2001; Jovanovic & Bamieh 2005 | from memory |
| Resolvent of turbulent pipe flow, no rotation: McKeon & Sharma 2010 | from memory |
| Eddy-viscosity linear models of channels: del Alamo & Jimenez 2006; Hwang & Cossu 2010; Zare et al. 2017 | in this repository's prior-art reports |
| Stability of rotating laminar pipe flow: Pedley 1969; Mackrodt 1976 | from memory |
| Forced linear theory of the turbulent *rotating* pipe | Müller et al. (JFM, online December 2024): resolvent analysis of a turbulent *swirling* pipe flow, inertial-wave-driven swirl fluctuations; abstract-level, from one search. No forced linear study of the stresses in the axially rotating turbulent pipe was found |

The method is published for other flows; nothing here is claimed as new.

---

## Control result (N = 0), run once after the lines were committed at 12f8cac

Output, unedited: `screens/screen_v2_3_control.txt`. Nothing at N > 0 has been run. No line, shape or number was changed.

**C fails, so by the plan the screen is undecided and stops here unless the judge rules otherwise.**

| Shape | (a) coefficient over simulated (0.67 to 1.5) | (b) its spread (max 1.35) | (c) spread of u_r u_z / r (max 1.5) | C |
|---|---|---|---|---|
| uniform | 0.89 to 0.92 | 1.08 to 1.09 | **3.3 to 3.7** | fails clearly |
| local k-eps | 0.89 to 0.91 | 1.09 | 1.28 to 1.42 | holds |
| wall distance | 0.88 to 0.89 | 1.03 to 1.05 | **1.39 to 1.56** over the four settings | fails in three settings of four |

(Ranges are over the four numerical settings. The most unstable eddy decays: growth rate -2.2.)

**What it shows.** The local stress coefficient, which is what F uses, comes out within 12% of the simulation, nearly flat across the band and nearly the same for all three
forcings. The *distribution* of the stress over the radius follows the forcing's strength g(r), which nobody has tied to the momentum balance. Line (c) tests that.

**A choice for the judge, seen after the numbers and therefore not mine to make:**
1. Keep the plan: undecided, stop.
2. Rule that (c) is not needed, because F is a local ratio that hardly depends on g(r) at N = 0. *Against:* it drops a line after it failed, and at N > 0 F's independence of g(r) is not known, though the three shapes would test it.
3. Require the momentum balance: for each spectrum, solve for the g(r) >= 0 that makes u_r u_z proportional to r at N = 0, and keep it at every N. No number is chosen, but "uniform" and "wall distance" then differ in eddy size only,
   and a non-negative solution may not exist.

I lean to 3, and to doing none of them before S-RENEW is in, since three of its outcomes make this screen pointless.

## Ruling and corrections

**Status: closed, undecided.** The three options above are settled: dropping line (c) is not legitimate; solving g(r) at N = 0 is legitimate only as a new version, with this failure reported and counted.

**Statements above that are wrong or too strong**

| Statement | Correction |
|---|---|
| "Only the geometry changes"; "S-V2-3 minus that control is the effect of geometry alone" | Viscosity, eddy size, the forcing's shape and the radial variation of T differ from S-V2-1 as well |
| G2 as a line | It does not survive the solver's accuracy. On made-up flows the azimuthal stress was off always the same way (u_r u_theta 0.055 against 0.062; u_theta u_z 0.095 against 0.107, and once with the wrong sign; the judge has withdrawn the swapped labels first given here), so four settings that agree do not reveal it. The judge estimates that a shift of 0.15 in the exponent moves the torque by 0.03, 0.05, 0.09, 0.17, 0.34 at N = 0.25 to 4: within that error up to N = 1 |
| "An unstable mode: G1 and G2 fail at that N" | As coded, G1 would fail also if only a *shifted* swirl were unstable |
| "S-RENEW passes: A0 is not what broke" | A pass shows that A0 *need not* have broken, not that it did not |
| "Its control inside the band makes the screen pointless" | Wrong: that control's torque is not zero at the simulated shear, and "the band" was not defined |
| "L1, L2 or L3 fails: A0 is the assumption they share" | Not the only one: isotropic rebirth, the rotation-blind rate and stationarity are shared too |

**Cause of the azimuthal offset, found afterwards:** part solver error, part a real effect of eddy size. With the old forcing the spectral operator gives 0.0603 for u_r u_theta: about 0.005 of the energy was grid error, 0.001 is real (judge). A spectral operator that removes the first is in [pipe_operator.md](pipe_operator.md). So the
test above counted a real effect as error, and its accuracy figure (5 to 10%) is not a measure of the solver.

**What a new version would have to fix before solving for g(r):** the equation (stress is quadratic in sqrt(g) as the script forces it), radial range, target, tolerance; regularisation from N = 0 only; several starts, a line counting only if
all acceptable g agree; no non-negative solution for any shape means stop; a new control quantity not used in the solve; g held as a strength over N. The shapes would then differ mainly in eddy size, so their agreement would show less.
No new version is written until S-RENEW is in (coordinator).
