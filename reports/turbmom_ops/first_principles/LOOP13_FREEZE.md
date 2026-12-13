# LOOP13: carry eddy size in the model (derivation and freeze)

Owner sandbox, 2026-12-13. Screen-grade. Written and pushed before any code for it exists. Not blind: every target
number below has been seen in earlier loops.

## What is missing
Every model so far tracks only the direction of each mode's wave vector. It has no eddy size, so it has no length
scale and no dissipation: the dissipation rate was either left out (LOOP2, 4, 11, 12) or taken from measurement
(LOOP5, 7). A rule for pipes, jets and wakes needs both. This step asks whether the same ingredients, with size
carried, produce the dissipation of straight homogeneous shear with **no fitted number**.

## Derivation
Exact (from the linearised equations, shear `S`, time in units of `1/S`):
1. A mode's wave vector is tilted by the shear, `k(t) = k0 - t k0x y`. Its **magnitude changes**: this is an exact,
   linear transfer of energy between sizes, in both directions (modes tilted against the shear first grow larger in
   size while they extract energy, then shrink).
2. Its velocity amplitude follows the rapid-distortion equation, which depends on the direction of `k` only.

Borrowed, parameter-free (Kaneda's Lagrangian renormalised approximation, read in LOOP9):
3. The response of a mode of wavenumber `k` decays as `g(xi)`, `xi = t eps^(1/3) k^(2/3)`. Mean lifetime
   `I / (eps^(1/3) k^(2/3))`, `I = integral of g`. Replacement rate: `sigma(k) = eps^(1/3) k^(2/3) / I`.
4. The inertial-range spectrum is `E(k) = K_o eps^(2/3) k^(-5/3)`, `K_o = 1.72`.

Closure assumptions (each could be wrong):
- A1. Replacement is a sudden event (as in LOOP2 onward), now at the size-dependent rate of step 3.
- A2. The replacing mode has an isotropically random direction and a wavenumber `r` times larger; energy is conserved
  in the event. Energy leaves only by passing to ever smaller sizes.
- A3. `r` is fixed by requiring that, far from the energy-containing sizes, A1 and A2 reproduce step 4. Energy per unit
  `ln k` moves up at speed `sigma ln r`, so the flux is `eps = k E(k) sigma(k) ln r`, giving `K_o = I / ln r`, that is
  `ln r = I / K_o`.
- A4. `eps` in step 3 is the flux leaving through the smallest sizes (high Reynolds number).

So the model has **no free number**: `I` and `K_o` come from the borrowed theory.

Consequence to be computed. In straight shear the state is self-similar: energy and `eps` grow as `exp(lam t)` and all
sizes grow as `exp(lam t / 2)`. In the scaled wavenumber `kappa = k eps^(1/2) S^(-3/2)` the replacement rate is
`kappa^(2/3) / I` and the problem is linear and stationary. A cohort born isotropic at `kappa_0` evolves by 1 and 2,
its scaled wavenumber drifting up by `exp(lam t / 2)`, and dies at rate `kappa^(2/3)/I`; its energy is reborn at
`r kappa`. Stationarity of the birth rates, `b = M(lam) b`, fixes `lam` (largest eigenvalue of `M` equal to one).
Normalising the outgoing flux to `eps` then fixes `q^2 S / eps`. The model therefore predicts the growth rate, the four
stress fractions and the ratio of production to dissipation `P/eps`.

Exact identity used as a check: `lam = 2 (-uv/q^2) - 2 eps/(S q^2)`.

## Frozen numbers
- Scored: `I = 1.187` (the value that matches the published response curve, LOOP9), `K_o = 1.72`, `ln r = 0.690`.
- Reported, not scored: `I = 1.679` (my own reduction of the response equation, a factor of two from the figure and
  untraced); the coupling form (rate multiplied by `3 n.R.n/q^2`).
- Numerics: 16 x 32 directions; logarithmic wavenumber bins of width `ln r / 4` from `kappa = 1e-3` to `1e3`; time
  step 0.02 to `t = 200`; energy above the top bin counted as dissipated, with the analytic inertial tail
  `1.5 K_o kappa_max^(-2/3)` added to the energy as isotropic.

## Criterion (all must hold for PASS)
- Self-checks: the identity above holds within 2%; the compensated spectrum `kappa^(2/3) x (energy per ln kappa)`
  averaged over `50 < kappa < 300` equals `K_o` within 5%; halving the bin width, and doubling the directions with
  half the time step, each change `P/eps` by less than 2%; energy arriving below the bottom bin is under 0.1%.
- `P/eps` between 1.3 and 1.9 (measured: 1.47 +/- 0.14 Tavoularis and Karnik; 1.8 and 1.76 from the Rogers-Moin runs).
- Each of `uu/q^2`, `vv/q^2`, `ww/q^2`, `-uv/q^2` within 20% of the Rogers-Moin medians (0.552, 0.160, 0.280, 0.156).

If no growth rate satisfies the stationarity condition, that is a FAIL. Anything else is FAIL. The outcome goes in
`NOTES.md` with the assumption that broke.
