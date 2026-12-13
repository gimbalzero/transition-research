# Loop conjecture: definitions frozen before any number is computed (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Written and committed before `fp4_loop_numbers.py`
exists. Nothing below may be changed after the numbers are seen; a later variant is a new file.

## Model (as stated to the owner)

Local shear `S`. Streak energy `uu`, wall-normal energy `vv`, stress `uv`. Hand-over rate `sigma` out of the streak,
fraction `alpha` of it to `vv`, drain rate `gamma` on `vv`:

    0 = -2 S uv - 2 sigma uu
    0 =  2 alpha sigma uu - 2 gamma vv
    0 = -S vv - (sigma + gamma) uv

A steady state needs `gamma (sigma + gamma) = alpha S^2`, and then `-uv/uu = sigma/S`, `vv/uu = alpha sigma/gamma`.

## Assumptions (not derived)

A1. `alpha = 1/2` (the nonlinear hand-over does not prefer `y` over `z`).
A2. The hand-over rate equals the inviscid growth rate of the streak's own instability.
A3. The motion that receives the energy has the wave vector of that instability, `(kx*, 0, k)`, with no initial
    wall-normal tilt.
A4. Only the largest eddy at each height carries the loop.

## The three numbers

c.  Streak `U(z) = u cos(k z)`, unbounded, inviscid, perturbations in the `(x, z)` plane, Floquet exponent `mu` in
    `[0, 1/2]`. `c = max over kx and mu of (growth rate)/(k u)`. `a* = kx*/k` is the maximising streamwise wavenumber.
    Computed by Fourier-Galerkin on Rayleigh's equation; converged when two truncations agree to 1e-4.
g.  Kelvin's exact solution in uniform shear: `k^2(t) v(t)` is constant with `ky(t) = -S kx t`. Define
    `1/(2 gamma) = integral_0^inf |v(t)|^2/|v(0)|^2 dt`, which gives `gamma = g S`,
    `g = (2/pi) a*/sqrt(a*^2 + 1)` in closed form. No computation beyond `a*`.
b.  NOT DEFINED. The three-rate model has no wall in it, so "the largest eddy the wall admits, k = b/y" cannot be
    derived from it. Therefore kappa itself is not predicted. What is predicted is the product
    `kappa b = (sigma/S)^(3/2) / c`.

## Frozen predictions and criteria

With `sigma/S = alpha/g - g`:

P1. `-uv/uu = alpha/g - g`.
P2. `vv/uu = alpha (alpha/g - g)/g`.
P3. (reported, not scored) `kappa b`; with kappa = 0.39 this implies an eddy width `lambda_z / y = 2 pi / b`.

Measured values: median over the log layer of the committed channel DNS at Re_tau 5200 (Lee & Moser 2015),
`3 sqrt(Re_tau) < y+ < 0.15 Re_tau`.

PASS only if P1 and P2 are both within 25% of the measured medians. A realisability failure
(`uv^2 > uu vv`, or `sigma <= 0`) is a FAIL. Any FAIL kills this three-rate version of the loop; it does not by
itself kill the two-point form `L R + R L^H = -N`.
