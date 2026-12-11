# Mid-layer DNS energy-budget trends

Queue item 3c, reserved on `codex/turbmom-midlayer-budgets` from main
`af1c3ae`. This is a data reduction with no model or fitted closure.

## Protocol fixed before reduction

Use every committed full k budget from Schlatter–Örlü and Sillero
for zero-pressure-gradient boundary layers and from Lee–Moser and
Hoyas–Jiménez for plane channels. Sample each case at y/ℓ = 0.30,
0.40, 0.50, 0.60 and 0.70, with ℓ = δ99 for the boundary layer and
ℓ = h for the channel. Interpolate each quantity linearly on its
source grid, with no extrapolation. Convert the budget rates to
ℓ/u_τ³ units by multiplying their wall-unit values by Re_τ from
the budget grid. Use the mean-grid Re_τ to label the case and fit
trends. Compare the source wall scalings before pairing profiles.

Report k/u_τ², positive dissipation εℓ/u_τ³, production Pℓ/u_τ³ and
the sum of turbulent and pressure transport, scaled by ℓ/u_τ³. Import is positive.
Pressure–strain redistribution, viscous diffusion and mean advection
are separate terms. Take half the sum of diagonal stress-budget terms
when the archive does not provide the k budget directly. The pipe and
Couette reconstructions in item 3b lack separate transport terms.

At each height fit one ordinary least-squares slope against ln(Re_τ)
for each quantity and each family, giving equal weight to each case
with Re_τ > 450. For the dissipation length also decompose the slope
of ln(Λ/ℓ) into 1.5 times the slope of ln(k/u_τ²) and minus the slope
of ln(εℓ/u_τ³). The larger signed contribution identifies the term
responsible for the trend in this sample. Compare the signs and slopes
of the net import with the length trends as a descriptive check.

Repeat with every second row of each source grid. Flag case values
and fitted slopes that move by more than 2% of the native-grid value.
This measures interpolation sensitivity on the published grids.

## Results

The [validation log](../../validation/turbmom_midlayer_budget_trends.log)
contains the five stations for all 17 cases. The table gives the fitted
changes per e-fold in Re_τ at y/ℓ = 0.50, using five plane-channel cases
and ten ZPG stations above Re_τ = 450.

| Quantity | Plane channel | ZPG boundary layer |
| --- | ---: | ---: |
| k/u_τ² | +0.1260 | +0.2294 |
| εℓ/u_τ³ | +0.0411 | +0.8763 |
| Pℓ/u_τ³ | −0.0384 | +0.6524 |
| Turbulent plus pressure transport ℓ/u_τ³ | +0.0597 | +0.1153* |
| Energy contribution to ln(Λ/ℓ) | +0.1018 | +0.1527 |
| Dissipation contribution to ln(Λ/ℓ) | −0.0130 | −0.1609 |
| Net ln(Λ/ℓ) | +0.0888 | −0.0082 |

The asterisk marks a slope that moves by more than 2% when the source
grids are thinned. Both length trends at y/ℓ = 0.50 pass the thinning
check. The positive channel length trend also passes at the other four
heights. The boundary-layer cancellation is closest at y/δ99 = 0.40–0.60.

In the channel, k accounts for the fitted length increase and the small
rise in outer-scaled dissipation offsets part of it. The boundary layer
also gains k, with a larger rise in outer-scaled dissipation that nearly
cancels its contribution to the length at mid-height.

At y/ℓ = 0.50 all five channels import energy through turbulent and
pressure transport, with an outer-scaled term of +0.115 to +0.294.
All ten fitted ZPG stations export it there, with a term of −0.470 to
−0.254. Both families can import at y/ℓ = 0.70. Mid-height import
increases in the channel fit as local production falls. The transport
slope in the boundary layer is sensitive to grid thinning. These
comparisons identify where the balance differs between the families.
The slopes describe this sample, which includes repeated stations from
one developing boundary layer and more than one DNS archive per family.

Regenerate and replay using
`python tools/verify_logs.py validation/turbmom_midlayer_budget_trends.py`.
Source citations and the original column conventions are available in
the [wall-budget README](../../data/wall_budget_dns/README.md) and the
[Hoyas–Jiménez data headers](../../data/channel_dns/hoyas_jimenez_Re550.bal.kbal).
