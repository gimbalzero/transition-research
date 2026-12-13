# LOOPB1: the hand-over model above a solid wall (derivation and freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Not a law, not a result, not scoreboard evidence. Written,
committed and pushed before `fpB1_wall_modes.py` exists. NOT BLIND for the scored channel numbers (see "Seen").

Units below: shear `S = 1` (time `beta = S t`), lengths in units of the wall distance `y` of the point of observation.

## 1. Exact linear problem (inviscid, uniform shear `U = S y` above an impermeable wall at `y = 0`)

Linearised Euler equations, `D = d/dt + S y d/dx`:  `D u + S v = -p_x`, `D v = -p_y`, `D w = -p_z`, `div u = 0`.

E1. Eliminating the pressure: `D (lap v) = 0` (the mean profile has no curvature). `lap v` is carried by the mean flow.
E2. Wall-normal vorticity `eta = u_z - w_x`: `D eta = -S v_z`.
E3. `u` and `w` follow from `v` and `eta` per horizontal Fourier mode `exp(i(kx x + kz z))`, `K^2 = kx^2 + kz^2`:
    `u = (i kx v_y - i kz eta)/K^2`, `w = (i kz v_y + i kx eta)/K^2`.
E4. Without a wall the solution is the Kelvin mode: `k(t) = (kx, ky0 - S t kx, kz)`, `v = vhat(t) exp(i k(t).x)`,
    `vhat(t) = vhat0 k0^2/k(t)^2`, and `(u, v, w)hat(t) = M(t) uhat0` (the rapid-distortion matrix used since LOOP2).
E5. With the wall: add a field with `lap v_h = 0` that cancels `v` at `y = 0`. Because `kx`, `kz` do not change,
    `v_h = -vhat(t) exp(-K y) exp(i(kx x + kz z))`. Then `v = v_Kelvin + v_h` satisfies E1 (both parts do) and
    `v(0) = 0`. This is exact, with no approximation, and is the image (blocking) term of the pressure solution.
E6. The added `v_h` forces wall-normal vorticity through E2. With `eta_h = 0` at birth (see W2):
    `eta_h(y, t) = i kz S exp(-K y) * integral_0^t vhat(t') exp(-i kx S y (t - t')) dt'`.
    The phase factor is the mean advection at height `y`: the image field is sheared over, not tilted as a plane wave.
E7. `u_h`, `w_h` from E3 with `d v_h/dy = K vhat exp(-K y)`. Special case `kx = 0`: `u_h = vhat t exp(-K y)`,
    which is lift-up by the blocked `v` (checked by hand: `u = uhat0 e^{i ky y} - vhat t (e^{i ky y} - e^{-K y})`).
E8. One-point stresses at height `y` of one mode with random horizontal phase and isotropic polarisation:
    `r = Re(A P0 A^H)`, `A(t) = M(t) exp(i ky(t) y) + g(t) yhat^T`, `g = (u_h, v_h, w_h)` per unit `vhat0`,
    `P0 = (1 - k0 k0^T/k0^2)/2`. The mode is tied to the wall, so the phase `ky y` is not random.

Known from the literature in parts (Hunt & Graham 1978 for E5 without shear; Lee & Hunt 1989 and Mann 1994 with
shear); nothing in section 1 is claimed as new. The viscous sublayer (no-slip) is left out: `u`, `w` slip at the wall.

Consequence, exact and central: **the wall-blocked stresses of a mode depend on its size**, through `c = k0 y`
(`K y = c sqrt(nx^2 + nz^2)`). The direction-only model of LOOP2 to LOOP12 has no size. So the linear problem is
closed per mode, but **the model cannot be taken to the wall without one more statement: the size of the eddies at
height `y`.** Everything below that fixes `c` is closure.

## 2. Closure assumptions (each could be wrong)

W1. Local uniform shear: at height `y` the log profile is replaced by its tangent, `S = S(y)`; the curvature term
    `U'' v_x` of the Rayleigh equation is dropped. Not small for `c` of order one. (The slip velocity of the tangent
    profile at the wall has no effect: the impermeable wall condition is Galilean invariant along the wall.)
W2. Hand-over as in LOOP4/11/12, unchanged: a mode (free part and its image) is replaced at the rate
    `3 s S (n.R.n)/q^2`, `n = k(t)/|k(t)|`, `R` the model's own stresses **at height y** (blocked), `s = 0.45`.
    The new mode has isotropic vorticity; the wall adds its unique irrotational correction at once (E5 at `t = 0`,
    `eta_h = 0`), which is exact for an inviscid incompressible field. Energy at height `y` removed = energy at
    height `y` re-injected.
W3. One size per height: all modes seen at `y` have `k0 = c/y` (sharp version of "eddies scale with wall distance").
    A real population has a spread of sizes and each plane-wave mode extends over all heights; neither is carried.
W4. The rate belongs to the eddies (LOOP11): `s` keeps its straight-shear value 0.45 at every height. Hence the
    replacement rate scales as `sigma = s S(y) = s u_tau/(kappa y)`: inversely with wall distance, no new number.
    (The size-dependent rate of LOOP13, `sigma(k) = eps^(1/3) k^(2/3)/I`, gives the same `1/y` scaling for
    `k = c/y`, as dimensional analysis requires. Equating the two constants is W5.)
W5. Size from the rate (LOOP9/11/13, borrowed, parameter-free): the energy-containing size is the one whose
    Lagrangian-renormalised rate equals `s S`: `eps^(1/3) k0^(2/3)/I = s S`.
W6. Energy and dissipation (LOOP13 step 4, crude): Kolmogorov spectrum from `k0` upward and nothing below it,
    `q^2 = 3 K_o eps^(2/3) k0^(-2/3)`. With W5 this gives `eps/(q^2 S) = s I/(3 K_o)`.
W7. Equilibrium layer: the state at height `y` is steady. In the model the net linear gain of energy at `y` is
    `lambda q^2 S/2` (growth rate `lambda` of the renewal problem, which includes the pressure transport of the
    image term); steadiness means it equals `eps`, removed by uniform damping, which leaves the ratios unchanged.

Borrowed constants (none fitted here): `s = 0.45` (LOOP4, maximum growth in straight shear), `I = 1.187` (LOOP9;
the value matching Kaneda's published response curve; my own reduction gave 1.679, a factor of 2 in the kernel
never traced), `K_o = 1.72` (LOOP13).

## 3. What is computed

For a given `c`: renewal problem of LOOP4 with the blocked stresses E8 in place of the free ones. Births isotropic
in direction over the full sphere. Growth rate `lambda(c)` from `sum_modes w * integral h surv e exp(-lambda beta)
= sum_modes w e(0)`, `e = trace r` at height `y`; stresses `R(c)` from the age-weighted integral; fixed point in
`R/q^2` as in LOOP4.

- `c*` solves `lambda(c*)/2 = s I/(3 K_o) = 0.1035` (W5-W7).
- Predicted log-layer ratios: `uu, vv, ww, -uv` over `q^2` at `c*`.
- Karman constant. Log layer: `-uv = u_tau^2`, `S = u_tau/(kappa y)`. From W5 with `eps = (lambda/2) q^2 S` and
  `q^2 = u_tau^2/a`, `a = -uv/q^2`:   `kappa = (s I)^(3/2) (2a/lambda)^(1/2) / c*`,   `(s I)^(3/2) = 0.390`.

## 4. Self-checks (all must hold, frozen)

C1. Exactness: for 20 random modes and heights, finite-difference residuals of E1 (as `D v` structure), E2 and
    continuity of the coded fields are below 1e-5 of the field size; `v(0) = 0` to 1e-12.
C2. Hunt-Graham limit: at `c = 1e-3` the birth state has `uu = ww = 1/2`, `vv = 0` (of `q^2`) within 1e-3.
C3. Far from the wall: at `c = 20` the solution is the LOOP4 state (0.511, 0.182, 0.306, 0.127) and
    `lambda = 0.2531` within 2%.
C4. Convergence: at `c*`, multiplying the directions and the steps by 1.5 changes each ratio and `c*` by less than 2%.

## 5. Frozen criterion

Measured: Lee & Moser channel, `Re_tau = 5200`, medians over `3 sqrt(Re_tau) < y+ < 0.15 Re_tau` (the window of fp7).
- **Ratios (scored):** each of the four ratios at `c*` within 20% of the measured median. PASS only if all four hold,
  C1-C4 hold, and a root `c*` exists in `0.05 <= c <= 20`.
- **Karman constant (scored separately):** `0.30 <= kappa <= 0.50` (measured 0.38 to 0.42).
- No root: FAIL, "no equilibrium size". Anything else: FAIL.
- Reported, not scored: the whole table against `c`; `a` against `lambda/2` at `c*` (the model's own pressure
  transport; if they differ by more than 20%, W3/W7 contradict themselves and that is named as broken whatever the
  ratios); the uniform-rate form (`s = 0.32`); the same ratios for other committed wall DNS (pipe, Couette, boundary
  layer), which I have not opened.

## 6. Seen, and forks declared

- Seen before this freeze: the channel-5200 log-layer medians `uu, vv, ww, -uv` over `q^2` = 0.604, 0.151, 0.245,
  0.111 (printed by fp7 and in NOTES.md), and the wall-free LOOP4 state. Textbook memory: `kappa` about 0.39-0.41;
  `-uv/q^2` about 0.13-0.15 in boundary layers; `P` close to `eps` in the log layer.
- Computed on paper before the freeze: `s I/(3 K_o) = 0.1035` (coupling `s`), 0.0736 with the uniform-form
  `s = 0.32`. I therefore knew that the coupling form puts the required `eps/(q^2 S)` within 7% of the measured
  `-uv/q^2`. The coupling form is scored because it is the form that passed LOOP10 and LOOP12, not for this reason,
  but the reader should discount accordingly.
- Fork in W6, declared: a discrete cascade (energy jumping by the LOOP13 factor `r`, `ln r = I/K_o`) gives
  `eps/(q^2 S) = s (1 - r^(-2/3))/2 = 0.083` instead of 0.1035. The continuous form is frozen because it is the direct
  use of the borrowed spectrum; the discrete value is reported as a sensitivity (`c*` and `kappa` under it).
- Same chain in straight homogeneous shear gives `P/eps = 3 K_o a/(s I) = 1.23`; measured 1.47 to 1.8 (seen). The
  chain therefore over-states the dissipation for a given energy by 16 to 32% there. Known weakness.

## 7. Rivals stated in advance

- A pass on `-uv/q^2` could come from W6 alone (it nearly fixes `lambda/2`), not from the wall physics. The wall
  physics is tested by the three normal-stress ratios and by `kappa`.
- A `kappa` inside the band could be luck: W6 carries an order-one shape choice (the declared fork moves it).
- The measured rise of `uu/q^2` and fall of `-uv/q^2` from homogeneous shear to the channel may be due to large
  inactive motions from above (a spread of sizes, absent by W3), not to blocking of local eddies.
- Expected weak point, stated before running: blocking moves energy from `v` to `u` and `w`, while the measured `ww/q^2`
  is lower in the channel (0.245) than in homogeneous shear (0.28). The model may get `ww` wrong in sign of change.
