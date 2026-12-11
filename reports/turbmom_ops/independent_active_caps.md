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

## Results

The [replayable table](../../validation/turbmom_d35_independent_active_caps.log)
contains three Hoyas–Jiménez channels, four El Khoury pipes and six
Kitsios pressure-gradient stations. All 13 active cap means change
by less than 0.07% after thinning the extraction grids. This checks
interpolation and derivative sensitivity on the published profiles.

| DNS | Re_τ or stations | Mean active cap in local outer units |
| --- | --- | ---: |
| Hoyas–Jiménez channel | 547, 934, 2004 | 0.502h, 0.490h, 0.500h |
| El Khoury pipe | 181, 361, 550, 999 | 0.469R, 0.435R, 0.412R, 0.396R |
| Kitsios mild APG | three β ≈ 1 stations | 0.356–0.357δ99 |
| Kitsios strong APG | three nominal β ≈ 39 stations | 0.082–0.097δ99 |

**The channel excess survives the independent comparison.** Around
Re_τ = 1000 the Hoyas–Jiménez active cap is 0.998 times Lee–Moser's
and 1.238 times the El Khoury pipe cap. Lee–Moser gives 1.240 against
the same pipe at almost identical Re_τ. The near-matched channel/ZPG
ratio is 1.282 around Re_τ = 1000 and 1.362 around 2000. The channel
active-cap slope is +0.0001 per e-fold in Re_τ over the three cases.

The independent pipe cap agrees with Pirozzoli near Re_τ = 1000
to about 2%. The El Khoury active-cap slope is −0.0269 per e-fold
between the two cases above Re_τ = 450, outside the original D35
absolute slope criterion of 0.02. That estimate spans Re_τ 550–999.

The mild APG cap is close to the ZPG reference. In the strong APG
cases, the active cap is much smaller in the archived δ99 convention.
For two of the strong APG stations the total-k cap is nonfinite at
one or more of the three scoring heights. The [archived pressure-gradient profiles
and budgets](../../data/apg_kitsios2017/README.md) are matched pointwise
and use the same conversion as their published mean profiles.

The [Spalart sink-flow report](https://ntrs.nasa.gov/citations/19880004901)
plots dissipation for K = 1.5 × 10⁻⁶ in figure 10 and defines its edge
at 99.5% of U_e. The repo entry supplies integral targets. No sink-flow
cap is reported from those targets.

Replay with `python tools/verify_logs.py validation/turbmom_d35_independent_active_caps.py`.

## Correction at merge (parent, 2026-12-11): the table above used F = 1

This branch was cut from `bff0328`, before the D35 factor-2 correction. Its numbers therefore use
k_a = √(ν_t ε/(C C_D)) (F = 1, log-layer length 1.70y, inconsistent with the 2.86y reference). At merge, the
reduction was re-run unchanged except for the corrected F = 2 (D35's default now). The committed log is the F = 2
run. Thinning changes stay below 0.08%.

| DNS | Re_τ or stations | Active cap, F = 2 (local outer units) |
| --- | --- | ---: |
| Hoyas–Jiménez channel | 547, 934, 2004 | 0.968h, 0.938h, 0.965h (trend +0.0003 per e-fold) |
| Lee–Moser channel (D35) | 1001, 5186 | 0.941h, 1.005h |
| El Khoury pipe | 181, 361, 550, 999 | 0.890R, 0.810R, 0.760R, 0.723R |
| Pirozzoli pipe (D35) | 180 … 6019 | 0.924 → 0.732 (Re_τ 1976) → 0.799R (6019) |
| ZPG boundary layer (D35) | 252 … 1989 | 0.817 → 0.664δ99 |
| Kitsios mild APG (β ≈ 1) | 757–801 | 0.640–0.642δ99 |
| Kitsios strong APG (β ≈ 39) | 1438–1516 | 0.138–0.164δ99 |
| Couette (D35) | 170–989 | no finite cap |

Readings (F = 2):
- The channel's active cap is about one half-height (0.94–1.0h). It is flat in Re_τ across two codes (550–2000)
  and moves only slightly at 5200.
- The channel/pipe ratio near Re_τ 1000 is 1.30 in both codes.
- The pipe and boundary-layer caps fall with Re at low Re.
- Pressure gradient strongly shortens the cap in δ99 units.
- The ordering is Couette (none) > channel ≈ 1.0h > pipe ≈ 0.72–0.80R > ZPG ≈ 0.66δ > mild APG ≈ 0.64δ ≫ strong
  APG ≈ 0.15δ.

The channel and the pipe have the same linear total-stress profile, so the stress shape alone does not set the cap.
