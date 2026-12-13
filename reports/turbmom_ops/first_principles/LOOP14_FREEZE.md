# LOOP14: what sets eddy size at a wall (derivation and freeze)

Owner sandbox, 2026-12-13. Screen-grade. Written and pushed before any code for it exists. Not blind: the Karman
constant and the log-layer stress ratios are known numbers.

## The question, made exact
In the logarithmic layer, three exact or leading-order statements hold: the shear stress is `u_tau^2`; the mean shear
is `S = u_tau/(kappa y)` (this defines `kappa`); production equals dissipation, `eps = u_tau^2 S`. Eliminating
`u_tau`:

    kappa^2 = eps / (S^3 y^2),   that is   kappa = 1/Y,   Y = y S^(3/2) / eps^(1/2).

`(eps/S^3)^(1/2)` is the size of the eddies that the shear can still organise (the size at which the scrambling rate
equals the shear rate, up to a number). So **the Karman constant is the ratio of that size to the wall distance**, and
"what sets eddy size at a wall" is the question "what fixes `Y`". Nothing here is a model yet.

## Why a wall fixes Y
Away from walls (LOOP13) the size-carrying model has no steady state: with production equal to dissipation imposed
(`lam = 0`) the birth-rate condition `b = M b` has largest eigenvalue above one, because the largest eddies keep
gaining energy. A wall removes exactly those eddies: an eddy with wall-parallel wavenumber `K` cannot have wall-normal
velocity at heights `y < 1/K`. So at a given `Y` the largest eddies stop producing, and there is one `Y` at which the
largest eigenvalue is exactly one. That `Y` is the model's `1/kappa`.

## Model
LOOP13 unchanged (exact tilting of the wave vector, rapid-distortion amplitudes, replacement rate
`eps^(1/3) k^(2/3)/I`, rebirth isotropic at `r k`, `I = 1.187`, `K_o = 1.72`, `ln r = I/K_o`; no fitted number), with
`lam = 0`, plus the wall:

Exact (inviscid mode above an impermeable wall, Hunt and Graham 1978, rederived and checked by line B): the wall adds
an irrotational image field, so that at height `y` the wall-normal velocity of a mode is
`v (exp(i theta) - exp(-K y))`, `theta = k_y y`, `K = (k_x^2 + k_z^2)^(1/2)`.

Closure assumptions (each could be wrong):
- W1 (local homogeneity). The turbulence at height `y` is treated as homogeneous shear at the local `S(y)`, each mode
  seen through its blocked field at that height. This is wrong for eddies much larger than `y`; those are the ones the
  blocking removes.
- W2 (blocked forcing). The shear acts on the part of the blocked wall-normal velocity in phase with the mode:
  the linear operator of the mode is multiplied by `F = 1 - exp(-K y) cos(theta)`; the tilting of the wave vector is
  unchanged. The shear stress seen at `y` is then `F` times the mode's own, so that production and the energy gained
  by the modes agree exactly. The out-of-phase image contribution to the shear stress is dropped (its size is
  printed).
- W3. Normal stresses seen at `y` use the exact blocked field:
  `vv (1 - 2 cos(theta) e^(-K y) + e^(-2 K y))`; `uu + (k_x/K)^2 vv e^(-2 K y) + 2 (k_x/K) e^(-K y) sin(theta) uv`;
  the same for `ww` with `k_z` and `wv`.
- LOOP13's assumptions A1 to A4 (known to give too little shear stress in free shear: LOOP13 failed).

In scaled variables `K y = kappa_par Y` and `theta = kappa_y Y`, so `Y` is the only unknown and the condition
"largest eigenvalue of `M(lam = 0; Y)` equals one" is one equation for it.

## Frozen numerics
16 x 32 directions, bins of width `ln r/4` from `1e-3` to `1e3` in scaled wavenumber, step 0.02 to `t = 200`;
root in `ln Y` bracketed on `Y` = 0.5, 1, 2, 4, 8, 16.

## Criterion (all must hold for PASS)
- Self-checks: with the wall removed (`Y` = 1e6) and `lam = 0.0384` the largest eigenvalue is within 2% of one
  (LOOP13 recovered); at the root, production over dissipation is one within 2%; half bin width, and half step with
  23 x 45 directions, each change `kappa` by less than 2%.
- `kappa = 1/Y` between 0.35 and 0.45 (measured 0.38 to 0.42).
- `-uv/vv` at the root within 15% of 0.735 (log-layer inner windows measured by line B, 0.733 to 0.752).

Reported, not scored: the three normal-stress fractions (the measured `uu` and `ww` contain motions the model
excludes), `q^2/u_tau^2`, the size of the dropped term, the scrambling rate at the energy peak.

No root, or anything else: FAIL. The outcome goes in `NOTES.md` with the assumption that broke.
