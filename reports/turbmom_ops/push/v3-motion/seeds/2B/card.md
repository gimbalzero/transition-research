# Card 2B, "The uninvadable community" (Eadric)

Picture: wave lengths are species grazing one streaky mean. Carried: wave shapes and amplitudes. Given up: waves acting on each other.

## 1. Core (could be false)
Mean flow and friction are those of the state where waves act only through the x-averaged flow and every streamwise length may enter. False if that mean differs from the real flow's.
The test is no extra law: a long run of this restricted model with every length seeded applies it. It removes the hand-picked wave. **The published result misses:** at Re_tau 940 the six survivors give slope constant 0.77, one hand-kept wave 0.53, full simulation 0.40 (Farrell et al., arXiv:1512.06018, opened; box length pi h).

## 2. Forms (no constants; plain shear sets nothing)
**A, moving.** x-averaged U(y,z,t), three components: Navier-Stokes plus wave stresses. Each u_k: d u_k/dt = L(k;U) u_k. All k, box L_x -> infinity.
**B, steady.**
(V.grad)U = -grad P + nu lap U + F - 2 Omega x U - sum_r a_r Re div<u_r u_r*>/2, div U = 0;
s_r u_r = L(k_r;U) u_r; Re s(k) <= 0 for all k; per resident Re s = 0, d(Re s)/dk = 0, Im s = frequency.
Unknowns: U, P, and per resident a shape and (a_r, k_r, frequency): three scalars, three conditions. Residents are where Re s(k) touches zero.
**C, energy.** No shape of any length can gain energy. Convex, so one mean, whoever came first. But it allows shear only of order nu/y^2: no logarithm (dropped).

Toy of C (invented profile): residents are isolated lengths; 3, 4, 6 at Re 100, 316, 1000; mean gain stalls near 7.3.

**Existence, uniqueness, neighbours.** Laminar (empty) is uninvadable in Couette and pipe: **not unique**, and "non-empty" is a choice. Uniqueness among non-empty states is unknown for A, B. In B neighbouring lengths generically can't both live. In A they do: in long Couette boxes (Thomas, Farrell et al., arXiv:1501.02369, opened) all harmonics from 8 pi d/3 to 16 pi d coexist; estimated limits 2 pi d to 32 pi d. So **A has a band, not one resident per factor of Re**. My arithmetic for its short edge in wall units: 420-490 (Re_tau 940), 470 (Re_tau 56, long box), 235 (box 4 pi d). There, which single wave is kept moves Re_tau from 53 to 70 (all waves: 56).

## 3. Choices
| Choice | Status |
|---|---|
| invaders, resident lengths | forced: all k |
| L_x, span L_z, resolution, averaging time | numerical; convergence not shown |
| viscosity on waves, rotation | forced |
| start, attractor, community | **free** |
| steadiness (B) | **free** |
| no wave-wave action | **the physical assumption** |

## 4. Limits
Laminar: empty community. No shear: waves decay, no stress. Uniform speed: exponents unchanged. Zero viscosity: singular, no claim. Spin: Coriolis in both equations, no switch. Channel, Couette, pipe: same equations. 2-D, 3-D: same split along a homogeneous direction; flows without one aren't covered.
Far law: if the residents scale with y and viscosity drops out, U' = u*/(kappa y), kappa an output. Not derived.

## 5. Where the heat goes
The x-averaged streamwise velocity is exactly a passive scalar carried by the rolls, source -v dU/dy (plus wave stress). No wave-wave term is needed to make it fine. Time-varying rolls of size y, speed u*, wind it down to l = sqrt(nu y/u*), so |grad u|^2 = u*^2 y+/y^2: what page.md section 3 demands. Toy (`toy_stir2.py`): diffusivity down 16 times, heat 0.274 to 0.282, gradient variance up 16.4 times.
B's steady rolls lack this route (heat falls with viscosity, from memory): **B can't carry a logarithm with one roll size per height**.

## 6. Surprising prediction
In A at fixed outer y/h, if rolls stay smooth at scale y: the spanwise spectrum of u goes as k^-1 down to sqrt(nu y/u*), and u variance **rises with Re**, as u*^2 (heat coefficient / stirring coefficient) ln y+. Toy: +1.3 to +1.5 per halving of diffusivity. Stirring coefficient not derived. My memory of measurements: outer variance hardly moves with Re and the spectrum is steeper. So this likely counts against A. (A's u variance at 940 is already far above full simulation.)
Cheaper test: on the streaks of a friction-matched one-wave state, some other length has a positive exponent.

## 7. Cost (estimates)
First decisive run (passive waves on a one-wave state, Re_tau about 180): 10-50 core hours, not run. Channel at 180: about 20. At 5000: A 1e5-1e6; B 1e2-1e3 if it converges.

## 8. Weakest point; nearest work
The set the test picks has been computed, and its slope constant is nearly twice too high.
Nearest: those two ("natural support"); Michel & Chini and Ferraro, Chini & Schneider (arXiv:2403.13971, summary read): marginal modes that must be fastest over all wavenumbers. B's condition is theirs.

**Kills.** A: long-box, high-Re mean still off, or two non-empty attractors. B: no solution with Re s(k)<=0, or two. C: already no logarithm. Core: the all-length restricted mean stays wrong as L_x, L_z, resolution converge.

**Forms tried: 5.** A, B; C (dropped: no logarithm, which I judged knowing one is wanted); one shared scalar resource (keeps one wave; not from the equations); waves invading waves-plus-mean, to drop the assumption (becomes full Navier-Stokes; no smaller closure-free form found). Fixed toy error: one stress sign gave negative mean gain.

**Known values compared (none set anything):** slopes 0.77, 0.53, 0.40, 0.41 (Bretheim's tuned wave, a fit, second hand); C's missing logarithm; A's variance trend.
