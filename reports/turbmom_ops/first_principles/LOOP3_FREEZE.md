# Hand-over with a pressure-derived rate, wall-free: frozen before computing (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp6_handover_kx.py` exists.
One change from `LOOP2_FREEZE.md` (which failed with ww 16% high and -uv 27% low): the replacement is no longer
equally likely for every mode.

## Derivation of the change

1. Exact (NOTES, pressure step): for one Fourier mode the pressure exchanges energy between components at rates
   proportional to `p kx u`, `p ky v`, `p kz w`, which sum to zero by continuity. Energy can leave the streamwise
   component only through `kx`. For the shear-driven pressure the fraction removed is exactly `2 kx^2/k^2` of the
   production.
2. Exact: a field made only of streamwise streaks (`u(y, z)`, `kx = 0`) has no nonlinear term at all.
3. Exact: the streaks act on any other mode as a shear whose gradient lies in the cross-stream plane,
   `grad u = x (g_y, g_z)`. Under such a gradient a wave vector changes as `dk/dt = -g kx`: only modes that vary
   along the stream are turned.

Each statement says the same thing: the scrambling of a mode vanishes at `kx = 0` and its lowest-order dependence
on direction is `kx^2/k^2`.

## N (the only modelled term)

A mode is replaced by an isotropic one of the mean replaced energy (random direction, covariance proportional to
`delta_ij - k_i k_j/k^2`) at the rate `sigma(k) = 3 s S kx^2/k^2`, with `k` the current (tilted) wave vector. The
factor 3 makes the direction-average equal to `s S`. Energy is conserved exactly: all energy removed is re-injected.
Everything else is as in LOOP2: exact Kelvin modes, no viscosity, uniform damping left out.

Renewal form. For a mode born at total shear 0 with direction `n`, survival is `exp(-3 s Lambda(beta; n))` with
`Lambda = (kx/K)[atan((beta kx - ky0)/K) + atan(ky0/K)]`, `K^2 = kx^2 + kz^2`. With `e(beta; n)` its energy and
`r_ij` its stresses (rapid distortion), averages over isotropic births:

    1      = integral_0^inf < sigma survival e > exp(-lambda beta) d beta          (fixes lambda)
    R_ij  ~  integral_0^inf < survival r_ij >  exp(-lambda beta) d beta            (normalised by its trace)

## Assumptions (not derived)

H1'. The nonlinear term acts as this replacement; the dependence on direction is the lowest-order form `kx^2/k^2`,
     and the replaced state is still isotropic.
H2.  As before: `s* = argmax lambda(s)` on the grid `s` = 0.1 to 1 in steps of 0.05, 1.25 to 3 in steps of 0.25,
     then 4, 5, 6, 8, 10, 15, 20. No number is fitted.

## Frozen predictions and criterion

Same four ratios, same measured medians (Rogers & Moin, `St >= 8`) and same 25% criterion as LOOP2. PASS only if all
four are within 25%, `s*` is not at an end of the grid, and the ratios at `s*` change by less than 1% when the number
of directions in each angle is doubled and the step in `beta` is halved. The table against `s` is printed as a
diagnostic whatever the verdict. The channel log layer is reported, not scored.

Known weakness stated in advance: modes with `kx = 0` are never replaced, so their streamwise energy grows without
limit and is bounded only by the growth factor `exp(-lambda beta)`. If that makes `uu` far too large, H1' is dead.
Prior art not checked.
