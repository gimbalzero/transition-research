# Independent reproduction of the written D7 duct model

Queue item 5, reserved from `9f02be0` on `codex/turbmom-d7-independent`.
This is a reproducibility check of the wall branch and cap in
[assumptions #2 and #2b](discriminator/assumptions.md). The input
is the written D4/D6/D7 and R94 description and the existing DNS
data reader. The original D4 validation implementation is excluded
from the interpretation and code review for this task.

## Equations fixed before solving

Use wall units, prescribed friction Reynolds number ℓ⁺, and
a(y) = (1 − y/ℓ)^m for the local area relative to the wall. Here
m = 0 in a channel and m = 1 in a pipe. Fully developed momentum
balance gives τ = 1 − y/ℓ and S = τ/(1 + ν_t). Hence the
stress-width integral ∫aτ dy yields ℓ/2 and ℓ/3 respectively.
For the documented σ_k = 1 closure, solve the steady energy balance

    (1/a) d[a(1 + ν_t) dk/dy]/dy + ν_t S² − ε = 0.

Use the written D7 length L₀ = [(1.43 y)^−2 + W^−2]^−½,
ν_t = 0.1374 √k L and ε = 0.8371 k^(3/2)/(2L). The factor of
two enters both the sink and the log-equilibrium k value
√[2/(0.1374 × 0.8371)], which follows by equating production
and dissipation for τ = 1 and ν_t ≫ 1.

- **Primary, R94 to-wall:** L = L₀ [1 − exp(−y√τ/25.2)].
  Set k(0) = 0 and zero energy flux at the centre.
- **Secondary, historical patch reading:** for y⁺ ≤ 60 use
  l = 0.401 y [1 − exp(−y/25.2)] and solve the momentum equation
  with ν_t = l² S. Start the energy solve at y⁺ = 60 with
  k = √[2/(0.1374 × 0.8371)] τ and use L = L₀ beyond the patch.
  Take zero energy flux at the centre.

Use a cell-centred conservative finite-volume discretization on
cosine-spaced faces and linearize the positive sink in each
iteration. Use a known positive equilibrium profile as the initial
iterate. Integrate the predicted shear to obtain bulk velocity
through U_b = ∫ S(y)(1 − y/ℓ)^(m+1) dy. This removes a separate
integration of the velocity profile and respects the pipe area
weight.

Use the same DNS bulk targets as R94 and run each case on 800 and
1600 outer cells. Check that errors on the two grids agree by
0.02 percentage points or better. On the fine grid compare with
the per-case a = 1 R94 D7 reference (primary), and with historical
D7's per-case exponent-2 values where published (secondary).
Agreement within 0.3 percentage points reproduces the corresponding
written reading. Report every row and identify any difference over
that margin. There is no numerical refitting.

Seen before implementing: the written equations, the stationary
DNS manifest and bulk integration in `turbmom.data`, and the
published [D7](../../validation/turbmom_d7_same_width.log) and
[R94](../../validation/turbmom_r94_ducts.log) reference logs. The
reference values are comparison targets for reproduction.
