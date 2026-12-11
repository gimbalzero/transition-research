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
