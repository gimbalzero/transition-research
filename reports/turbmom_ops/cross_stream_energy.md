# Cross-stream energy in smooth-wall DNS

Queue item 4, based on `6d30953`. Assumption test related to
[ledger #3](discriminator/assumptions.md) and D28's wall-normal energy
share. The [DESIGN report](discriminator/queue4_design.md) records the
rival explanations and prior evidence.

## Protocol before reduction

Sample y/ℓ = 0.1, 0.3 and 0.5. Use the channel half-height, pipe
radius, open-channel depth, Couette half-gap or δ99 for ℓ. Convert
all components to wall-unit variances, interpolate the components
linearly, then form k⁺ = (u²⁺ + v²⁺ + w²⁺)/2, all three shares and
v²/w². In pipe flow v is radial and w is azimuthal. Interpolate on
the native grid and both every-other-row grids. Flag station ratios
that change by more than 2%. These checks do not measure DNS sampling
or mesh error.

The five comparison groups use smooth, straight, nonrotating
channels, pipes, open channels, pure plane Couette and ZPG boundary
layers. Include every committed mean-profile Reynolds number from
their dedicated archives, including independently computed cases
from multiple archives. Keep the six Kitsios APG stations as
additional boundary-layer rows with distinct forcing. Respect the
pre-existing warning about the Bobke b2n LES variance field.

1. Compare the Couette v²/w² with each of the other families at
   shared log-Reynolds-number knots within each pair of archive
   ranges. Report the range of ln(Q_Couette/Q_other) including both
   thinned grids. Also show the corresponding absolute wall-unit
   wall-normal and spanwise variance differences. A robust
   nonzero contrast challenges equality on those cases, with
   archive-to-archive spread and any stated sampling uncertainty
   considered separately from thinning.
2. Compare secant slopes of v²/k over the common Reτ interval of
   Hoyas–Jiménez, Pirozzoli current pipe, Pirozzoli open channel,
   Pirozzoli Couette and Schlatter–Örlü. Use alternative series
   wherever they bracket both endpoints. Report full-span and adjacent
   secants per source as context. Require the slope to be negative
   in each family and compatible across families for the proposed
   common decline. Report grid envelopes and distinguish matched
   contrasts from archive sensitivity. Compute the corresponding
   log changes of v²⁺ and k⁺ to distinguish component growth from
   dilution of the normalized share.

These are descriptive tests on the available DNS. No closure, model
constant, or blind prediction is scored.

## Results

The [validation log](../../validation/turbmom_cross_stream_energy.log)
reports 159 stations across 53 profiles. The largest relative change
across the two thinned grids was 0.83%.

**The equal Couette cross-stream ratio fails in the sampled comparisons.**
Across 13 overlapping archive pairs, the matched contrast in
ln[(v²/w²)Couette/(v²/w²)comparator] was negative at every sampled height
and on all three grids. Couette still had higher wall-scaled v² at
mid-layer in every matched comparison. The rise in spanwise variance
was larger, so the ratio and the absolute wall-normal component move
in opposite directions.

| y/ℓ | Log ratio contrast | Couette minus comparator v²⁺ | Couette minus comparator w²⁺ |
| ---: | ---: | ---: | ---: |
| 0.1 | −0.327 to −0.059 | −0.073 to +0.172 | +0.538 to +0.922 |
| 0.3 | −0.301 to −0.112 | −0.012 to +0.475 | +0.441 to +1.038 |
| 0.5 | −0.231 to −0.017 | +0.229 to +0.684 | +0.508 to +1.103 |

**The common decline of v²/k also fails.** Over the matched Reτ
window 496–989, every primary family rises at y/ℓ = 0.1. At y/ℓ = 0.3
all five decrease, with unequal rates. At y/ℓ = 0.5 the ZPG boundary
layer is nearly flat while the four internal-flow series decrease.
The table gives the midpoint of the native and thinned grid envelope,
rounded to three decimals. The full intervals are in the log.

| Primary DNS archive | y/ℓ = 0.1 | y/ℓ = 0.3 | y/ℓ = 0.5 |
| --- | ---: | ---: | ---: |
| Hoyas–Jiménez channel | +0.086 | −0.005 | −0.009 |
| Pirozzoli pipe 2024 | +0.069 | −0.023 | −0.023 |
| Pirozzoli open channel | +0.078 | −0.018 | −0.027 |
| Pirozzoli Couette | +0.044 | −0.022 | −0.018 |
| Schlatter–Örlü ZPG boundary layer | +0.078 | −0.007 | +0.001 |

Slopes are changes in v²/k per e-fold of Reτ. At mid-layer the
wall-normal variance rises in the matched archives even where its
share falls, because total energy rises faster. The wider archive
windows also have slopes of both signs. For example, the two
Hoyas–Oberlack Couette cases give a rising mid-layer share over
Reτ ≈ 1,033–1,975. The lower-Re Pirozzoli cases give a fall in the
common window. Archive and Reynolds-number effects remain confounded
between these series. The boundary-layer rows include multiple
stations from the same streamwise DNS. The small near-zero differences
remain sensitive to source scatter beyond the grid-thinning check.

This comparison addresses energy partition at fixed outer height.
D28's proposed relationship at fixed y/Λ is a separate hypothesis.
Data sources and columns are documented in the
[channel tables](../../data/channel_dns),
[pipe archive](../../data/pipe_dns/README_source.txt),
[open-channel archive](../../data/open_channel_dns/README.txt),
[Couette archive](../../data/couette_dns/README_source.txt) and
[boundary-layer budget inventory](../../data/wall_budget_dns/README.md).

Replay with `python tools/verify_logs.py validation/turbmom_cross_stream_energy.py`.
