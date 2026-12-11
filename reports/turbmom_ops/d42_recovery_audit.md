# D42 audit of the step-recovery length bound

Queue item 7 at `421ba4a`. Replay the merged D42 check and evaluate its
published, partly seen expectation for ledger [assumption 43](discriminator/assumptions.md)
using the archived 6° Driver–Seegmiller profiles. This is a fixed-data
audit of the wall-distance upper bound, with no new closure or flow solve
for the 6° geometry.

## Checks fixed before opening the 6° profiles

- Use D42's four points at `x/H = 9.1, 10` and `y/H = 0.2, 0.3`. At each
  measured height, take the adjacent one-sided slopes. Calculate the two
  values of `l/(κy) = sqrt(|u′v′|)/(κ y |dU/dy|)` with `κ = 0.41`, and sort
  them to get the reported range. Require a native sample at the requested
  height. Publish the two signed slopes, the signed stress and the range.
- Follow D42's outcome rule. If either slope is nonpositive or the upper
  ratio exceeds 6, mark the point ill-conditioned. For valid points, a
  range entirely at or above 1.2 is consistent, entirely below 1 is
  contrary, and any other range is inconclusive. Require at least two
  valid points with the same decisive outcome for an overall conclusion.
- Repeat the same reduction using the second neighbour on each side,
  holding the target value fixed. Report this wider-window sensitivity
  alongside the native outcome. Apply D42's LDV stress-sampling formula
  at each point for a separate ±2σ stress perturbation. That perturbation
  omits shear and systematic LDV uncertainty. Include the two α = 0
  points at `x/H = 10` as a matched-station reference.
