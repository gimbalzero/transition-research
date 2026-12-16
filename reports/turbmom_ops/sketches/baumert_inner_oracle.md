# Assumption test (oracle): is the π-only closure's outer layer adequate once the inner layer is right?

DIAGNOSTIC, SCREEN-GRADE. Coordinator session, 2026-12-16, run on the owner's go. This note is committed before the
run. An oracle names one ledger assumption and is never evidence for a law: the inner profile below is taken from a
published simulation (measured, by the owner's ruling of 2026-12-16), so nothing here is a candidate rule. Its only use
is to decide whether building our own near-wall solver for this closure is worth the cost.

## Assumption tested

A1: with the inner layer (y⁺ ≤ 100) right, the π-only two-field closure of `baumert_closure.md` (α = 1/2,
β = β* = 1/π², σ = σ* = 1, viscous extension with coefficient 1) gives the drag of pressure-driven wall flows. Backlog
fact 58 found the closure's slope right (κ = 1/√(2π)) and its intercept wrong (B 2.6); A1 is that the intercept is the
only thing wrong on the wall rows.

## Construction (no number enters)

For each parallel wall row of ladder step 2 (channel 5, pipe 6, open channel 6, plane Couette 6), on the ladder's two
wall-normal grids (n 600 with first y⁺ 0.05; n 1200 with 0.025):

1. Solve the closure as in `validation/turbmom_sketch_baumert.py` (same constants override, same solver
   `komega.solve`), giving U_c(y⁺).
2. Oracle inner function U_o(y⁺): plane Couette DNS at Re_τ 500 (Lee & Moser 2018, the 100π box,
   `data/couette_dns_lee_moser2018/`), the constant-stress flow that our own near-wall solver would compute.
3. Composite profile: U = U_o(y⁺) for y⁺ ≤ 100; U = U_c(y⁺) − U_c(100) + U_o(100) above. The closure's eddy viscosity
   above y⁺ 100 does not depend on the velocity offset, so this is the closure's own outer solution with the inner
   layer replaced.
4. Drag error from `rans1d.compare` against the row's DNS, as the ladder does. Bands: −3% to +3%.

A row has a value only when the two grids agree within 2%.

## Decision rule (frozen here)

Over the 17 pressure-driven rows (channel, pipe, open channel), against the textbook damped mixing length's committed
ladder values on the same rows (9 of 17 inside the band, median |error| 2.1%):

- **WORTH BUILDING** the near-wall solver for this closure if the composite passes strictly more than 9 of 17 AND its
  median |drag error| over the 17 is at most 2.1%.
- **NOT WORTH IT** otherwise: A1 is broken, and the closure is also wrong away from the wall.

Printed alongside, not part of the decision:
- the plane Couette rows; these are not independent, since the oracle is a Couette DNS at the same Re_τ as row
  couette509;
- a second oracle, channel DNS at Re_τ 5200 (Lee & Moser 2015, as committed in `data/`), to show how much the choice
  of inner function moves the answer.

Couette-Poiseuille rows are not tested (different solver path).

No constant is adjusted and the construction is not changed after the run.
