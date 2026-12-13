# Uniform hand-over with viscosity, wall-free: frozen before computing (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp8_handover_viscous.py` exists.
Run while LOOP4 is still computing; independent of it. One change from `LOOP2_FREEZE.md`: viscosity is included.

## Why

LOOP2 (uniform random replacement, exact inviscid operator, no fitted number) missed only the shear stress, 27% low
against a 25% criterion. It was inviscid; the DNS it is compared with is at low Reynolds number, with dissipation
about half of production. This motive comes from having seen LOOP2's numbers, so the test is not blind to them.

## Model

As LOOP2, plus the exact viscous factor on every Kelvin mode: its energy is multiplied by
`exp(-2 d (beta - ky0 kx beta^2 + kx^2 beta^3/3))` for a unit initial wave vector, with `d = nu k0^2 / S`. Tilted
(old) modes have large `k` and are damped fastest. Replaced energy is re-injected isotropically at `|k| = k0`.

The model's own dissipation follows from the same factor: `eps/(S q^2) = 2 d <k^2 e>/q^2` in the growing state.

## Assumptions (not derived)

H1.  Uniform isotropic replacement (as LOOP2).
H2.  `s* = argmax lambda(s)` at each `d`, on the grid `s` = 0.1 to 1 in steps of 0.02 and 1.25 to 6 in steps of 0.25.
H3.  All energy is born at one wavenumber `k0` (no spectrum).
Input, not a model constant: `d` is the Reynolds number of the flow. It is set by requiring the model's
`eps/(S q^2)` to equal the measured median (Rogers & Moin, rows with `St >= 8`), by root-finding on `d` in
`[1e-5, 0.3]`. One measured number goes in; four ratios come out.

## Frozen predictions and criterion

Same four ratios, same medians, same 25% criterion as LOOP2. PASS only if a root in `d` exists, `s*` is interior,
all four ratios are within 25%, and they change by less than 1% when the number of directions in each angle is
doubled and the step in `beta` is halved (at the same `d` and `s*`). Also printed, not scored: the model's net
growth rate against the measured growth rate of `q^2`, and the table of ratios against `d`.
A pass here would be a pass of a model with one measured input on one flow at low Reynolds number: it would say the
form is worth carrying to the wall, nothing more. Prior art not checked.
