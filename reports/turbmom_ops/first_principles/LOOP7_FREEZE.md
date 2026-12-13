# Replacing the maximum-growth rule: rate tied to the dissipation (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp11_curved_rate.py` exists.
NOT BLIND: every row of the curved-flow data has been seen (LOOP6). This is a diagnostic of one question only:
does one number, fixed on straight shear, set the scrambling rate on curved flow?

## Derivation

1. Exact: without viscosity the model's energy balance is `lambda = 2 (-uv/q^2)`, with or without frame rotation
   (the Coriolis force does no work). So "maximum growth" is the same statement as "maximum shear stress for the
   energy present". It is an extremum principle of the Malkus kind, not a consequence of the equations, and LOOP6
   showed it fails when the linear operator is itself unstable.
2. Exact: the scrambling of a mode and the passing of its energy to smaller scales are the same term of the
   equations, the sum over pairs of `(k . u(p)) u(q)`. A rate for one is a rate for the other, up to a pure number.
3. Therefore the scrambling rate should follow the rate at which energy leaves the large eddies:
   `sigma = a * 2 eps / q^2`. In the language of one-point closures this is Rotta's return to isotropy with
   `C1 = a`.
4. The number `a` is not derived here. (Theories that derive the Kolmogorov constant without adjustable
   parameters exist; none is used.) It is fixed once, on straight shear, from the LOOP5 state:
   `a = s* / (2 eps/(S q^2)) = 0.32 / (2 x 0.0886) = 1.806`. Observation, after the fact: this is close to the
   empirical values of Rotta's constant quoted in the literature (about 1.5 to 1.8, from memory, not checked).

## Test (diagnostic, not blind)

Model: LOOP6's exact curved-flow operator, uniform isotropic replacement, `d = 0`, with `s = a e` per case, where
`e = 2 eps/(S_eff q^2)` is taken from the measurements by the energy balance over the last four stations:
`e = 2 mean(|uv|/q^2) - slope of ln q^2 against |tau| (1 - Sc)` (least squares; `tau` taken as shear times time).
If `e <= 0` the case fails. Predictions and per-case criterion as LOOP6 (last two stations, 25%, sign), without
the end-of-grid condition. PASS only if at least 5 of 6 cases pass.

Limits stated in advance: one calibrated number (so this is no longer a rule without constants); the measured
shear stress enters the input `e`; the slope of `ln q^2` over four points is noisy; not blind.
