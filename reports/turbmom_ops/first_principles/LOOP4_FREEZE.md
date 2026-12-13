# Hand-over with a rate set by the surrounding eddies, wall-free: frozen before computing (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp7_handover_selfconsistent.py`
exists. One change from `LOOP2_FREEZE.md`: the replacement rate of a mode depends on the other eddies.

## Derivation of the rate

Exact: in the Navier-Stokes equations the nonlinear term acting on a Fourier mode `k` is a sum over pairs
`p + q = k` of `-i (k . u(p)) u(q)`, projected perpendicular to `k`. The other eddies enter only through their
velocity component along `k`. The mean-square of that coupling, per unit `k^2`, is `n . R . n` with `n = k/|k|`
and `R` the Reynolds-stress tensor.

Consequences, all without a constant:
- a streak (`kx = 0`, `n` in the cross-stream plane) is scrambled at a rate set by `vv`, `ww` of the surrounding
  eddies, never by `uu`;
- a mode that varies along the stream is scrambled by `uu`, that is by the streaks;
- LOOP3's three exact statements are contained in this one.

## N (the only modelled term)

A mode with current direction `n` is replaced by an isotropic one at the rate

    sigma(n) = 3 s S (n . R . n)/q^2 ,      q^2 = trace R ,

with `R` the model's own stresses (the factor 3 makes the rate `s S` when `R` is isotropic). Replaced energy is
re-injected isotropically, so energy is conserved exactly. Everything else is as in LOOP2 (exact Kelvin modes, no
viscosity, uniform damping left out). The model is now nonlinear in the covariance; in the growing state `R/q^2` is
constant, so it is solved as a fixed point: guess `R/q^2`, solve the renewal equations of LOOP3 with this rate,
update, repeat (under-relaxation 0.5, tolerance 1e-6 on every ratio, at most 300 iterations, starting from the
isotropic state at the first `s` and from the previous solution afterwards).

## Assumptions (not derived)

H1''. The nonlinear term acts as replacement by an isotropic mode, at a rate proportional to the mean-square
      coupling above. The true rate is `|k|` times a velocity; replacing that by `S` times a function of ratios
      assumes the turbulence time scale follows `1/S`.
H2.   `s* = argmax lambda(s)` on the grid `s` = 0.1 to 1 in steps of 0.05 and 1.25 to 4 in steps of 0.25.
Known weaknesses stated in advance: (i) the coupling `k . u(p)` includes pure sweeping by large eddies, which moves
a mode without scrambling it, so the rate is over-counted in the direction of the most energetic component;
(ii) the fixed point may not be unique or may not converge; a non-converged `s` is reported and excluded.

## Frozen predictions and criterion

Same four ratios, same measured medians (Rogers & Moin, `St >= 8`), same 25% criterion. PASS only if all four are
within 25%, `s*` is not at an end of the grid, the fixed point at `s*` converged, and the ratios at `s*` change by
less than 1% when the number of directions in each angle and the number of steps in `beta` are both multiplied by
1.5. The table against `s` is printed as a diagnostic whatever the verdict. Channel log layer reported, not scored.
Prior art not checked (the direct-interaction family of closures uses the same coupling).
