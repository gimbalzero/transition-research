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

## Results

All four native 6° points were valid and **consistent** under D42's
published decision rule. The smallest ratio across the four native
one-sided ranges was **1.740**, above the stated threshold of 1.2 and the
wall-distance bound of 1. The source is Driver & Seegmiller (1985),
Table C.6, as transcribed in the [committed LDV archive](../../data/backstep_driver1985_profiles/README.md).

| `x/H` | `y/H` | Native `l/(κy)` | Wider-window `l/(κy)` | Wider window with ±2σ stress perturbation |
|---:|---:|---:|---:|---:|
| 9.1 | 0.20 | 2.225–2.638 | 2.158–2.414 | 2.080–2.498 |
| 9.1 | 0.30 | 1.740–2.062 | 1.825–1.942 | 1.770–1.999 |
| 10.0 | 0.20 | 2.276–2.770 | 2.601–3.540 | 2.498–3.675 |
| 10.0 | 0.30 | 1.930–2.182 | 1.730–2.034 | 1.673–2.100 |

Using wider windows changes the inferred slopes and leaves the decision
unchanged at every point. The native 0° comparison at `x/H = 10` gives
**2.111–2.463** at `y/H = 0.20` and **1.905–1.984** at `y/H = 0.30`.
The two geometries have different reattachment locations. Based on the
[oil-flow reattachment table](../../data/backstep_driver1985_profiles/reattachment_table1.csv),
`x/H = 10` is **1.70 H** beyond reattachment in the 6° case and **3.74 H**
beyond it in the 0° case. The comparison supports exceeding the bound in
both geometries. It cannot isolate a roof-angle effect at a fixed distance
from reattachment.

The result extends D42's measured recovery excess to the angled roof in
the same experiment. A closure that assigns this fluid to the floor and
limits its length to `κy` falls short at these four points. The audit uses
the measured gradients and stresses. The ownership classification remains
the original 0° calculation, and systematic LDV uncertainty remains
unquantified. The stated expectation is partly seen because D42 had
already read the archived upstream and near-floor velocity summary.

Run the [audit script](../../validation/turbmom_d42_recovery_audit.py)
to reproduce the [log](../../validation/turbmom_d42_recovery_audit.log)
with signed stresses, slopes, and the outcomes for both windows.

## Verification

The full merged D42 check and the new audit both replayed with the pinned
packages. Regenerating the two LDV tables and the reattachment table from
the raw archive produced byte-identical copies. The local repository
checks passed, and pytest reported **218 passed, 1 skipped**. GitHub
Actions rejected job startup because of the repository's billing limit.
[Actions run](https://github.com/gimbalzero/transition-research/actions/runs/48790272138)
