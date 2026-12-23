GROWER REPORT  idea=middleman  commit=d582d75

HEAD was d582d75 when I started and 442262a when I finished: others committed meanwhile. I edited, committed and pushed nothing. The working-tree packet (12 superpipe conditions only) was the version I followed. All numbers are screen-grade. "Calibration" below always means the calibration list.

# CARD

## Core, in my words
Two populations carry the momentum.
- **Eddies** are short-lived, born without a preferred direction, sheared for one life, then broken up.
- **The middleman** is streamwise-constant motion: a streak u with a cross-flow roll s. It lives longer than an eddy.

It has two incomes, and they feed different parts of it.
- The mean flow feeds the streak directly (lift-up).
- In plain shear the mean flow gives the cross-flow exactly nothing. All of the cross-flow's income is what leaning eddies return.

So the return is small in energy but indispensable. In the log layer of F1 it is 0.15 of the direct income, and 100% of the income of the cross-flow. This answers the seed's worry that a dominant direct income dissolves the ecology.

The middleman starves the eddies by flattening the profile. Total rotation decides whether it is a growing roll or an oscillating wave.

**Everyday picture.** A tenant farmer (the streak) is paid by the landlord (the mean flow), but only while a small stream of water (the return) reaches him from the labourers (the eddies) he is squeezing.

**What is given up.** "Stress = eddy viscosity x shear" for one population, and the idea that every part of the stress takes energy from the same source.

**What must be true in nature.** Eddies must have less energy along the gradient than across the span (vv < ww). Streamwise-constant cross-flow must receive net work from the eddies, not lose it.

**Sharpened, and one half not supported.** The seed says that on the calm side the return feeds flat bands. I computed the eddies' response to bands (u varying along the gradient only) for R from -1.5 to 2 at S tau 0.5, 1 and 1.5. It was damping in every case, so bands are never *fed*.
- Their friction does drop. At S tau = 1 the coefficient goes from 0.207 at R = 0 to 0.067 at R = 0.5 and 0.039 at R = 1, so bands become long-lived.
- What the leaning eddies feed on the calm side is an oscillating roll (a wave) that carries little momentum.
- My version is therefore "rolls, or waves plus long-lived bands", not "rolls or fed bands".

## Exact parts (no constant)
**Notation.** U = S y, frame turning at Omega about z, R = -2 Omega/S. k0 = birth energy, tau = life, St = S tau. Roll wavevector along z with size K; p = K^2 k0 tau^2.

**X1. Roll without eddies.** du/dt = -(1+R) S s; ds/dt = R S u. Hence sigma^2 = -R(1+R) S^2.

**X2. Eddy stress.** Rapid-distortion solution for an isotropic birth, averaged over lives exp(-t/tau)/tau.
- First order: uv = -(4/15) k0 St, for every R.
- Second order, times k0 St^2: uu 8(5+7R)/105, vv -8(2+7R)/105, ww 32/105 (sympy).

**X3. Return, from turning the shear direction (R = 0).** Streak friction = K^2 E_uv/S. Return torque = K^2 (E_vv - E_ww)/S. Checked to 4 digits against a finite-difference response.

**X4. Mirror.** At second order the return to the roll is p(4/105)(12+7R) and the return to the streak is p(4/105)(5-7R). These swap under R -> -1-R. At zero absolute vorticity rotation drives the roll, and the leaning eddies feed the *streak* instead, at the rate they feed the roll in plain shear. The mirror is exact only at second order.

**X5. Ceiling.** Eddies alone reach at most -uv/k = 0.228 with random lives (at St 1.8) and 0.281 with equal lives. The calibration flows show 0.28 to 0.33. The middleman fills the gap.

**Response table.** E(St,R) and D(St,R) come from solving a parameter-free linear problem, so they need no data.
- Packet equations: dk_i/dt = -G_ji k_j; du_i/dt = -(G+C)_ij u_j + k_i k_m (2G+C)_mj u_j/k^2; C_ij = 2 Omega eps_i3j.
- Start from the isotropic projector with trace 2 k0.
- D is the change of (E_uz, E_vz) per added gradient (dU/dz, dV/dz), divided by k0 tau.
- Two codes (Gauss product grid with RK4; Fibonacci directions with DOP853) agree on E to 0.001 and on D to 0.0015. The exception is D_us at R = 0, St 2.1: -0.063 against -0.074.

| R | St | uu | vv | ww | -uv | D_uu | D_us | D_su | D_ss |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.5 | .761 | .640 | .730 | .131 | -.261 | -.049 | -.181 | -.229 |
| 0 | 1.3 | 1.266 | .572 | .951 | .303 | -.233 | -.014 | -.292 | -.109 |
| 0 | 2.4 | 2.465 | .498 | 1.282 | .468 | -.193 | -.119 | -.326 | +.076 |
| -1 | 1.3 | .572 | 1.023 | .986 | .223 | -.622 | -.326 | +.071 | -.034 |
| .25 | 1.3 | 1.061 | .499 | .851 | .158 | -.146 | -.032 | -.239 | -.067 |

## Common ingredients
- **Wall length.** L = 1/(4<1/s>), with s the distance to a wall averaged over all directions. It gives y at one wall and y(2h-y)/2h between two. It works in any shape and has no constant.
- **Eddy life.** 1/tau = sqrt(k0)/(aL) + 2 nu/L^2. The viscous term is the exact k ~ y^2 no-slip limit, not a fit.
- **Dissipation.** phi sqrt(k0) k_e/(aL) + 2 nu k_e/L^2.
- **Roll.** K = x/L. Break-up rate b = beta K sqrt(m), with m the roll energy.

| Constant | Value | Set on | Status |
|---|---|---|---|
| phi (share of an eddy's energy lost at break-up) | 0.428 ± 4% | fit below | fitted |
| a (eddy path over L) | 0.809 ± 1.3% | fit below | fitted |
| x (K L) | 1 | chosen | see below |
| beta | 1 | chosen | see below |
| C_e1 (free homogeneous flow only) | 1.56 | plain-shear P/eps | fitted, one number |

**The fit.** Pipe profiles at R+ 3328, 19778 and 127920 for y+ > 40; log-layer uu, vv, ww; homogeneous b11, b22, b12, P/eps and S k/eps. The free state St came out at 1.97. Chi^2 is 17.7 for 46 residuals and 3 free numbers.

**x and beta are constants and should be counted.** An earlier fit of F2b with all four free gave x 0.71 ± 27% and beta 1.35 ± 18%. For F1 the four are nearly degenerate along x a = 0.75 to 2.6. The better fits lie at the high end (chi^2 6.4 against 10.5), where the roll is no longer larger than the eddies and the derivation is not valid.

## F1: local algebraic law
Given local total stress tau_t, L, R:
1. Roll matrix per life: A = [[pD_uu, -(1+R)St + pD_us], [R St + pD_su, pD_ss]], p = (xa)^2. Lambda = largest real part.
2. m/k0 = [max(Lambda,0)/(a x beta)]^2. Roll stress C = m c, with c = -2 Re(u s*)/(|u|^2+|s|^2) of that eigenvector.
3. tau_t = -E_uv + C.
4. tau_t S = phi k_e/tau.
5. sqrt(k0) tau = aL.

Solve 3 and 4 for St by root finding; the rest is explicit. If Lambda < 0 the roll is absent. That is a threshold, not a flow switch.

**Homogeneous growing state** (energy growth rate lambda per life):
- Use St' = St/(1+lambda) in the table; Lambda is reduced by lambda/2.
- Energy balance: 1+lambda = (1-phi)(k_e/k0) + C St/k0 - lambda m/k0.

**Results**, final constants:
- Log layer: kappa 0.427, uu 3.56, vv 1.39, ww 2.05, -uv/k 0.286, roll share of the stress 35%.
- Plain shear (fit values): b 0.226, -0.175, -0.139 (measured 0.212, -0.157, -0.156); P/eps 1.49; S k/eps 5.4; roll share 30%.

## F2: carried quantities (F2c is the working version)
Carry k_e and three roll moments: A = <uu>, B = <ss>, C = -<us>.
- a11 = pD_uu/tau - nu K^2 - b; a22 = pD_ss/tau - nu K^2 - b
- a12 = (-(1+R)S + pD_us/tau) g_r; a21 = R S + pD_su/tau
- dA/dt = 2 a11 A - 2 a12 C + diff; dB/dt = 2 a22 B - 2 a21 C + diff; dC/dt = (a11+a22) C - a12 B - a21 A + diff
- dk_e/dt = (-E_uv g_e + g_r C) S - dissipation + diff; k0 = k_e/khat(St), khat = trace(E)/2k0
- diff = d/dy[(nu+nu_e) d/dy], nu_e = -E_uv g_e/S
- Momentum: (nu+nu_e) S + g_r C = tau_t. For S < 0, D_us and D_su change sign with S.
- Wall factor on v: g = (1/eta) integral_0^eta erf, eta = L/(2 sqrt(nu T)). T = aL/sqrt(k0) for eddies (g_e), 1/b for rolls (g_r). This is continuity applied to a Stokes layer, with no constant.
- Wall: k_e = A = B = C = 0. Axis: C = 0, zero gradient for the others.
- **Start the rolls from a non-zero value.** Zero rolls is a second solution (F2b, pipe R+ 3328: U_b+ 32.5 against 21.8). Starts at 1e-2 and 1e-4 of the final level reach the same answer. A start at 1e-8 stopped early at 22.12.

**Free flows.** Carry the eddy length: d ln l/dt = [(3/2 - C_e1)P + (1/3)eps]/k, capped at aL, with K = x a/l. The 1/3 is Saffman decay, n = 6/5, inside the measured 1.18 to 1.36. Not run on the wake.

**Smooth pipe, F2c.** The guard cleared all 12 conditions.
- U_b+ errors: +1.3, +1.0, +0.7, +0.6, +0.6, +0.4, +0.5, +0.6, +0.3, +0.7, +0.9, +0.7% for R+ 3.3e3 to 5.3e5. Three of these profiles were in the fit.
- Centreline within 1.2%. Profile errors between -0.82 and +0.48 wall units; worst at y+ 23 to 35, R+ 3328 (-0.8).
- 160 against 320 cells: U_b+ moves by at most 0.05%.
- Near the wall -uv ~ y^3.6 to y^4.1 and k ~ y^2.0.

**Channel, a priori (measured gradient put in): this is F2c's weak side.** At Re_tau 2004:

| y+ | 5 | 15 | 30 | 100 | 400 | 1002 | 1603 |
|---|---|---|---|---|---|---|---|
| -uv measured | .120 | .658 | .879 | .926 | .794 | .496 | .200 |
| -uv form | .283 | 1.172 | 1.056 | .807 | .899 | .742 | .390 |

The rms error above y+ 50 is 0.12 at Re_tau 547, 0.16 at 934 and 2004. Stress is about twice too large in the buffer layer and 50 to 95% too large in the outer half. ww is also too large there (1.54 against 0.99 at mid-height).

**Low Reynolds number.** The turbulence only fades near Re_tau 25 (max -uv 0.27 at Re_tau 40, 0.05 at 25). From general knowledge a real channel relaminarises at a clearly higher value.

## F3: integral over the layer (F3b is the working version)
Rolls are eigenmodes of the whole layer, with v = kz psi cos(kz z), w = -psi' sin(kz z), u cos(kz z):
- u_t = -(S-2 Omega) kz psi + ((nu+nu_y)u')' - kz^2 (nu+nu_z) u
- (psi''-kz^2 psi)_t = (D^2+kz^2)[(nu+nu_s)(D^2+kz^2)psi] - 4kz^2((nu+nu_s)psi')' + (Q kz u)'' + kz^3 Q u - kz(Q' u')' + 2 Omega kz u
- Q = (ww-vv)/S and Q' = d(ww-vv)/dS of the eddies; nu_z = -E_uv g_e/S, nu_y its derivative with S, nu_s = -D_ss k0 tau, each limited to >= 0. psi = psi' = u = 0 on every wall.
- Amplitude: beta kz sqrt(m) = growth rate, m = energy where the mode lives (energy-weighted mean).
- C(y) = sum over modes of d(ln kz) m (-u v). Eddies as in F2.
- **x disappears**: the walls set the roll size. Constants phi, a, beta. Not refitted.

**Results** (channel, Re_tau 1300, constants of F2c):
- A near-wall peak of uu, 4.9 to 5.2 at y+ 15 to 30.
- Roll energy nearly equal per unit of ln kz between kz h 8 and 200, with weak maxima at kz h 8 to 12 and 90 to 135. This spectrum was not put in.
- **Starvation shows directly.** Lowering beta from 0.80 to 0.65 (break-up law 34% weaker in energy) raised the roll stress only about 12% and changed U_b by 4%.
- Grid 90 to 130 and halving the kz step move U_b+ by 0.2%. Four modes per kz instead of two: 0.9%.
- The iteration stalls at a residual near 1e-2, so F3 is not converged to the standard of F2c.
- Weak side: U+ is about 1.7 too low at y+ 100 and the slope y dU/dy rises to 3.3 in the outer layer.

## Exact limits
| Limit | F1 | F2c | F3b |
|---|---|---|---|
| Wall | no viscous layer | -uv at least y^3, total stress exact | no-slip modes; exponent not measured |
| Zero stress | C = 0, k = 0 where S = 0 | k and C cross by diffusion | rolls cross |
| No shear | rolls get nothing and decay | same | same |
| No viscosity | log law | log law | log law expected, not run |
| Steady motion of the frame | only gradients enter | same | same |
| Turning frame | S and 2 Omega enter together; isotropic births unaffected by spin | same | same; not run with Omega |
| Low Reynolds number | not included | laminar near Re_tau 25 | not run |

**Terms that vanish in plain shear.** The rotation terms R S and 2 Omega. No constant multiplies them, so the list doesn't set them; it doesn't test them either. phi, a, x and beta all act in plain shear.

## Turning homogeneous shear (F1, final constants)
"eq" = the state with plain shear's P/eps; "max" = that P/eps isn't reached, highest available shown.

| R | -uv/k | roll share | b11, b22 | lambda/S |
|---|---|---|---|---|
| -1.10 max | .126 | .23 | -.171, .146 | -.09 |
| -1.00 eq | .206 | .29 | -.201, .184 | +.076 |
| -0.20 eq | .419 | .35 | .152, -.087 | +.17 |
| 0 eq | .276 | .29 | .233, -.180 | +.10 |
| +.05 eq | .153 | 0 | .263, -.244 | +.06 |
| +.10 max | .120 | 0 | .235, -.241 | +.02 |
| +.15 max | .101 | .00 | .213, -.232 | -.01 |
| +.50 max | .047 | .03 | .146, -.167 | -.13 to -.20 |

- **R = -1:** turbulence survives and grows (packet condition 2: energy x4.4 by St 14, i.e. 0.106 per unit St).
- **Upper end:** growth ends at R = +0.13 ± 0.03, below +1/2 as condition 3 requires but far below the "+0.35" reading. With the roll size at the other end of the valley (x a = 2.6) it ends near +0.28.
- **R = +1/2 decays too fast:** at best -0.125, so 0.37 of the energy is left after St 8, against 0.60 in the packet.
- **-0.9 < R < -0.3:** the eddy sum diverges at St' = 1/(2 sqrt(-R(1+R))). The oldest eddies are then rolls. Rule by hand: pin St' there and give the excess to the roll. At R = -0.5 that gives -uv/k about 0.5. It isn't coded; my scan without it shows false decay at R -0.65 and -0.5.
- **Wall layer, mixing length over L:** 0.31, 0.55, 0.43, 0.32, 0.18 at R = -1, -0.1, 0, +0.05, +0.07.

## THE PREDICTION THAT WOULD SURPRISE
**Remove every streamwise-constant motion from a simulation of plain homogeneous shear at each step, leaving the eddies alone. Then -uv/k falls from about 0.29 to 0.22 ± 0.015, at any shear rate S tau from 1.3 to 3, and can't exceed 0.281 however the eddies' lives are distributed.**
- The value depends on no fitted constant (0.205 to 0.228 over four constant sets). Growth nearly stops at the same S tau (lambda/S 0.09 to about 0.00 ± 0.03).
- Same operation in a wall layer: kappa falls from 0.40 to 0.26 ± 0.02 while the eddies' own energy *rises* by 40 to 50%.
- Pipe, F2c: friction at fixed R+ falls to 0.50 ± 0.04 of its value.
- The usual view treats -uv/k near 0.3 as a property of the eddies, and would expect removing some motion to lower the energy, not raise the rest.

**Second prediction.** At R = -1, -uv/k is 0.67 ± 0.10 of its plain-shear value, with b22 = +0.17 ± 0.03 and b11 = -0.21 ± 0.02.

## Layer between two walls with unequal stress (signs only, no solve, no data)
- **F1:** zero stress and zero shear at the same place, with no turbulence there. Weakest of the three here.
- **F2c:** rolls from the high-stress side carry their momentum past the point of zero shear. There the total stress still has the sign of the high-stress wall, so the zero-stress point lies *closer to the low-stress wall* than the velocity maximum. Between the two points stress and shear have opposite signs. k is finite at both.
- **F3:** same sign, larger displacement, because one roll spans both sides. uu, vv and ww are all fed at the zero-stress point.
- **Moving walls:** F2c and F3 both give higher ww than the channel at equal y/h, because the stress is higher there. I estimate F2c at about +0.2 u_tau^2 at y/h 0.1, short of condition 12's +0.8.

I know from general reading that such displacements exist. That isn't independent evidence.

## Reach and extension
- **Reached:** smooth pipe, channel, boundary-layer inner part, homogeneous shear.
- **Set up but not run:** rotating and curved flows, Couette types.
- **PARKED, wake and jets:** missing is a run with the carried length and its spreading across the layer.
- **PARKED, swirl:** missing is the eddy table for a shear with two components.
- **PARKED, rough walls:** missing is a derived L at a rough surface.
- **2-D and 3-D:** the eddy table is defined for any gradient tensor plus frame spin, so it is a tensor law already. The roll wavevector n is the direction with G^T n = 0 (not turned by the shear). In any 2-D mean flow that is the spanwise direction. In 3-D it need not exist; the fastest-growing direction is the natural replacement. PARKED: that needs a derivation.

## What would kill
- **F1:** stress or energy at a place of zero shear; growth clearly above R = +0.3.
- **F2c:** the a-priori errors in the buffer and outer layer, if they persist when tau and L are measured instead of modelled.
- **F3:** a roll spectrum far from flat in ln kz; a roll stress that follows beta.
- **All forms:** -uv/k staying near 0.3 with streamwise-constant motion removed.
- **The core:** measured eddy work on the streamwise-constant cross-flow being zero or negative in plain shear; or stronger eddies *not* appearing when only the rolls are damped.

## Known weaknesses, as facts
1. The return is computed as if rolls were much larger and slower than eddies. In the fit K x eddy path is 0.81, not small.
2. D_ss turns positive above St about 2 (R = 0), which isn't physical as a roll friction.
3. In F2c, St reaches the table's end (4) near y+ 5 to 10.
4. x and beta are set to 1 by choice.
5. Good pipe friction coexists with poor a-priori stresses, so errors in S and stress partly offset each other.
6. uu in the log layer is 3.6 against about 4.6.

## Forms tried: 13
| Form | Fate |
|---|---|
| F0, constant shift of R, kicked rolls | dropped: derived return depends on R (X4), so its mirror point was wrong |
| F0b, steady marginal rolls, no break-up | dropped: roll/streak ratio 2.7, about 0.3 needed |
| F1 | kept |
| F1c, F1 at x a = 2.6 | kept beside F1; better fit, outside the derivation's validity |
| F1d, condensation rule near R = -1/2 | kept, by hand only |
| F2, roll energy only | dropped: C jumps at S = 0 (stress error 0.06) |
| F2 wall variants: no factor, erf, erf^2, each with or without viscous life | dropped: U+ 2.6 to 4.1 too low at y+ 100 |
| F2 with integral factor, viscous life | became F2b |
| F2 with integral factor, inertial life only | dropped: U+ 1.6 too low at y+ 100 |
| F2b, three roll moments | dropped: wall factor on lift-up but not on the flux, so -uv fell too slowly at the wall |
| F2c | kept: F2b made consistent, no new constant; chi^2 50 -> 17.7 |
| F3, amplitude from the volume mean | dropped: overstates wall rolls, U+ about 4 too low |
| F3b | kept |

**Solves.** About 600 completed wall-flow solves, all through the guard, smooth channel and smooth pipe only; none was stopped. About 510 were fit evaluations. Two fit jobs were killed part-way and may add up to about 150. A-priori channel evaluations: 6.

## QUESTIONS FOR THE LIBRARIAN
1. Has the archive tested an eddy population from exact rapid distortion with random lives? Condition 13 looks like the equal-lives case.
2. Has anyone here used the eddies' normal-stress difference (vv < ww) as the source of streamwise vorticity? With what sign and size?
3. Is there a measured energy transfer from short-lived eddies to streamwise-constant motion in plain shear or a channel on file?
4. Was a simulation with streamwise-constant modes removed or damped ever looked at?
5. Was the length 1/(4<1/s>) tried before, and did it fail anywhere?
6. Did an earlier two-population form also give good pipe friction with poor a-priori stress? What was the cause?
7. Is the "+0.35" survival line backed by anything beyond the project's own screen?

## Files read
Repository: `reports/turbmom_ops/ideas/round_1/grower_packet.md`, `.../seeds/plasma.md`, `.../datapack.txt`; `tools/b1d_row_guard.py` (first 60 lines; run many times, and it reads `reports/turbmom_ops/b1d/frozen_inputs.json` itself); `data/channel_dns/README.md`, `hoyas_jimenez_Re550.prof`, `hoyas_jimenez_Re950.prof`, `hoyas_jimenez_Re2000.prof`; `data/homogeneous_shear_rogers_moin1987/README.md` (first 30 lines). I listed file names in the other open data directories without opening the files. `CLAUDE.md` was in my context. No web search; no closed flow's data seen. Superpipe numbers came only from the data pack.

## Scratch
My directory `grower.SBx2y7` is removed, with all scripts and tables; the equations and check values above are what remains. I stopped only my own fit processes, matched by name *and* working directory. A process `run3.sh` (pid 11256) and three directories in the shared folder are not mine and were not touched.
