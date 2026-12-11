# Independent DNS check of the D35 active-energy cap

Queue item 3d, reserved from main `bff0328` on `codex/turbmom-independent-active-cap`.

## Reduction fixed before sampling

Call the existing D35 cap reduction with its original constants and the
arithmetic mean at y/ℓ = 0.4, 0.5 and 0.6. ℓ is the channel half-height,
pipe radius or boundary-layer δ99. Use measured Reynolds shear, mean shear
and measured DNS dissipation on their own wall-normal grids. For the
Hoyas–Jiménez channels read the mean velocity gradient from the spanwise
vorticity column (−Ω_z = dU/dy in a fully developed channel) and ε from
the signed k-budget contribution. Where a source tabulates no gradient,
differentiate its matching mean velocity profile before interpolation.
Use aligned mean stresses, wall scales and dissipation from the same run
and station or averaging interval. A pipe reconstructed from the earlier
Pirozzoli balance is a reference for this task. An independent case must
carry a usable published ε profile or the measured diagonal dissipation
terms from which ε is defined.

Repeat the reduction using every second row of each source grid, including
a fresh derivative on the thinned grid where needed. Require that both
grids cover the three sample stations, and flag finite caps that change
by over 2%. Missing or unmatched dissipation leaves the case unevaluable.
A negative inverse-squared cap is kept as the original D35 no-finite-cap
result. Compare the second channel code with the existing Lee–Moser
channel caps and the established near-Re-matched ZPG comparison. Compare
any verified pressure-gradient rows with the ZPG reference using the
source's thickness convention and report any limits on that alignment.
