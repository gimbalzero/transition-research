# Hand-over as N with the exact operator, wall-free case: frozen before computing (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp5_handover_shear.py` exists.

## Why the wall-free case first

The three-rate loop failed (NOTES.md). The stability line's S9 already ran the wall-bounded operator with eddy
damping and isotropic forcing (DEAD, screen-grade, audit of its script still owed), and that class has a published
failure (uu too large, vv and ww too small). So the hand-over is tested first where the operator is exact, has no
wall and needs no grid in y: uniform shear `S`, where every Fourier mode follows Kelvin's solution
(wave vector `k(t)` with `dky/dt = -S kx`; amplitude `du_i/dt = -S v delta_i1 + 2 S (k_i kx/k^2) v`, which is
production plus the exact shear-driven pressure). Viscosity is neglected.

## N (the only modelled term)

At rate `sigma = s S` a mode is replaced by an isotropic one of the mean energy: random direction of `k`, amplitude
covariance `(q^2/8pi)(delta_ij - k_i k_j/k^2)`. This conserves energy exactly, keeps the field divergence-free, has
no preference between `y` and `z`, and is a legitimate random process (so the covariance stays positive). Any
uniform damping (the cascade) changes only the growth rate, not the ratios, and is left out.

The model is linear, so its long-time state grows as `exp(lambda S t)` with fixed ratios, and by renewal:

    1          = s * integral_0^inf G(beta)    exp(-(s + lambda) beta) d beta
    R_ij / q^2 = s * integral_0^inf G_ij(beta) exp(-(s + lambda) beta) d beta

where `G_ij(beta)` is the classical rapid-distortion response of isotropic turbulence after total shear `beta`
(`G` its trace). Self-check frozen in advance: `-G_12 -> (2/15) beta` and `G -> 1 + (2/15) beta^2` as `beta -> 0`.

## Assumptions (not derived)

H1. The nonlinear term acts as the isotropising replacement above, at one rate for all modes.
H2. The rate is the one that maximises the growth rate: `s* = argmax lambda(s)`. No number is fitted.

## Frozen predictions and criterion

At `s*`: `uu/q^2`, `vv/q^2`, `ww/q^2`, `-uv/q^2` (`q^2 = uu + vv + ww`).

Measured: the committed homogeneous-shear DNS (Rogers & Moin 1987, AGARD HOM23, runs C128U, C128W, C128X), median
over all rows with `St >= 8`. The channel log layer (Re_tau 5200, same window as LOOP_FREEZE.md) is reported, not scored.

PASS only if all four ratios are within 25% of the measured medians, the two self-check limits hold to 1%, and the
ratios change by less than 1% when the number of directions and the step in `beta` are both refined by 2.
The table of ratios against `s` is printed whatever the verdict, labelled as a diagnostic: if no `s` at all gives
the measured ratios, H1 is dead whatever H2 says; if some other `s` does, only H2 is dead.

Prior art not checked. This is close to known spectral and particle models (rapid distortion plus a return-to-isotropy
term; Kassinos & Reynolds; Cambon), so a pass would need a prior-art report before any claim of novelty.
