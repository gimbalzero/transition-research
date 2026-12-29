# Card 3B, "The wall never waits" (Godeleva; screen-grade; a51e7c99)

**1. Core.** The wall layer is renewed at the earliest age at which some disturbance, of any size and shape, can hand itself on through renewal without dying. False if a wall layer is seen to keep renewing younger than that age, or if it doesn't sit at it. Each sweep wipes the slate; the next waits until the new layer can breed its wiper.

**2. Forms.**
**A (best): renewal map.** Wall frame. At t=0, u = U e_x + w0 (w0 divergence-free, zero on the wall, no x-z mean). Full Navier-Stokes, mean included, to t=T. Renewal keeps the fluctuation and resets the x-z mean to U: life map P_T. "Reproduce": P_T(w0) = w0 shifted by (sx,sz). Shifts are forced by symmetry; renewal fixes t=0.
In a box: N+2 equations for w0,sx,sz; branches in T. Birth = fold (add null vector): 2N+5 unknowns and equations; least over Lx,Lz: 2N+7 and 2N+7. No constant.
Momentum, exact: u_tau^2 T = integral (U - mean u(y,T)) dy = D. So friction includes the disturbance's stress, the deficit goes outward at renewal, and T+ = D/nu.
**Which family?** T* = least T at which P_T has a non-zero invariant set with energy per area: any repeat count, chaos, no box. A search only gives T_found >= T*. A floor covers all: erf is exact, so the energy of u - U erf(y/2 sqrt(nu t)) changes only by production on erf's shear less dissipation, at any amplitude; renewal only removes energy. Lives shorter than T_E (first positive energy eigenvalue) let nothing survive.
**Computed:** U delta/nu = 29.923 (delta = 2 sqrt(nu t), three resolutions), rolls, beta delta = 0.887: **R_E = U^2 T_E/nu = 223.85**. With D = (1+m) 2U sqrt(nu T/pi): T+ = (1+m) 2 sqrt(R/pi), U+ = (pi R/4)^(1/4)/sqrt(1+m). m, the disturbance's share, isn't computed. Floor T+ >= 16.9(1+m).
**B: energy ledger.** Renew at T_E. Done; it says "can gain", not "reproduces".
**C: linear hand-on.** Multiplier of linearised P_T reaches 1; would cap T* if growth saturates. Frozen erf layer: critical U delta/nu = 2968.5, alpha delta = 0.426, R = 2.2e6. The whole-life multiplier **did not converge** (step size, round-off): no ceiling yet.
**D: event ages.** A life ends when disturbance energy returns to its birth value; ages follow a map, floor >= T_E. Keeps chaos; the measure is free.

**3. Choices.**
| Choice | Status |
|---|---|
| first state, shear | no slip under uniform stream; complete renewal assumed (**free**) |
| reproduce, up to what, when | same fluctuation at renewal, up to x,z shifts (symmetry) |
| disturbance start | what renewal keeps |
| box, outer condition | none; quiet stream; boxes numerical |
| which birth point | least age with energy per area (an isolated spot adds no friction) |
| what renewal carries | **free**: all fluctuation, no mean. Main assumption |
| one age or many | claimed one, T*; **not forced** by Navier-Stokes |
| disturbance stress | forced, momentum |
| arriving speed to mean above | **free, open**: U+ is output, its height isn't |
| outward repetition | **free** |
| rotation, curvature | forced, through disturbance and laminar start |

**4. Limits.** U=0: nothing. No survivor: the layer ages into the geometry's laminar solution. No shear: no production. Common uniform motion changes nothing. Spanwise spin: Coriolis does no work, so the floor is the same on both walls at any rate; T* may differ, no switch. Channel, Couette, pipe: same equations, their own start solution. **No logarithm, no slope:** T = c y/u_tau has free c, and page.md section 3 shows exact stretched copies give no speed gain. Outward law PARKED. 2-D/3-D needs a local U from outside.

**5. Finer motion.** Only the disturbance's own wall-unit scales; at large y+, none.

**6. Surprise.** A renewing patch has a hard youngest age, not a short tail: none below U^2T/nu = 223.85, under any disturbance and any spanwise spin. And its life in wall units is its deficit Reynolds number. Tests must follow one patch.

**7. Cost (estimate).** Newton-Krylov fixed points, about 48x49x48 points, to the fold, then over boxes: 200-600 core hours; a search can't certify T*. Re_tau 180 or 5000: same solution, but no profile without an outer law.

**8. Weakest point.** Nothing makes the fluid renew at the earliest age: a fold is one edge-like orbit, and above it many disturbances can renew later. Renewal is imposed: a strictly periodic flow under a quiet stream has nothing to supply wall drag. Only a floor is in hand.
**Nearest work.** Homsy 1973, energy onset for diffusing profiles (abstract only). Kreilos and others 2013, edge states, long bursting orbit in the suction layer (excerpts). Surface renewal (memory). No published value of 223.85 sought.
**Kills.** A: fold age drifts with box without limit, or no fold under C's ceiling. D: ages depend on the energy measure. Core: renewal lives routinely below T*, or turbulence whose wall layer is never wiped.

**Forms tried: 9.** A-D kept. E, small disturbance on an erf layer held exact (mean changes). F, energy gain >= 1 as "reproduce" (shape differs next life). G, Navier-Stokes renewing itself (no drag supply). H, waves on a layer frozen at T (both age together). I, outward T = c y/u_tau (free c), parked.

**Comparisons**. B floor T+ 16.9, U+ 3.64 (m=0) against T+ about 100: below, tests nothing. C frozen T+ 1675 (m=0) against record's "about 520": differs threefold. Code check, exponential profile 47126 against 47047 (memory). Knowing T+ 100 could have steered "no box", "any repeat", "keep all fluctuation"; vary the last.
