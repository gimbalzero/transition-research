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
turbulent plus pressure transport (T + Π)ℓ/u_τ³. Import is positive.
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
