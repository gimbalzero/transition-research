# D16 audit: spatial and temporal stress-to-energy comparisons

D16's pointwise comparison combines a temporal plane jet with temporal and
spatial plane wakes. D15's plane jet is the spatial Gutmark–Wygnanski experiment.
This replay checks how the jet–wake comparison changes when spatial and
temporal observations are kept separate.

## Method

Read Reynolds shear stress `|u'v'|` and turbulent kinetic energy `k` at the
same transverse location, the stress maximum in each jet profile. For the
wakes, use the documented stress amplitude and sample the digitized normal
stresses at its reported location, approximately `y/b = 0.45` with `b` the
full wake width. Use the existing Result 66 and 79 loaders for the SHL31
spatial plane jet, the two temporal jets, and the plane wake normal stresses.
Use the committed Hussein–Capp–George LDA profiles for the round jet.

The wake reading bounds use the source README's ±0.002 on shear stress and
±0.003 on each normal stress, summed conservatively. They omit uncertainty
in the location of the peak and experiment-to-experiment variation. Comparing
1,601 and 3,201 interpolation points changed these ratios and reading bounds
by at most 0.04%. That check measures interpolation, while the digitization
limits still govern the comparison. This is a post hoc data audit.

## Results

| Flow | Peak stress divided by peak energy | Stress divided by energy at the stress peak |
|---|---:|---:|
| Gutmark–Wygnanski spatial plane jet | 0.277 | 0.277 |
| Hussein–Capp–George spatial round jet | 0.241 | 0.263 |
| van Reeuwijk–Holzner temporal plane jet | 0.309 | 0.319 |
| Cimarelli et al. temporal plane jet | 0.290 | 0.301 |
| Moser–Rogers–Ewing temporal plane wake, unforced | | 0.360 [0.318, 0.408] |
| Moser–Rogers–Ewing temporal plane wake, weakly forced | | 0.307 [0.288, 0.326] |
| Weygandt–Mehta spatial plane wake | | 0.361 [0.331, 0.392] |

The temporal plane jets overlap the weakly forced temporal wake's reading
range. In the spatial plane pair, stress per unit energy is about 23% lower
in the jet, and using the same transverse location leaves that difference
intact. Squaring the ratio gives 0.59, the multiplier that stress alone
would give in the pointwise identity if the other factors were held fixed.

One spatial jet and one wake leave stress per unit energy in play as a
contributor alongside the dissipation length. Quantifying their separate
contributions to a whole-layer transport coefficient requires consistently
averaged shear stress, production, energy, and dissipation. The pointwise
ratios here cannot supply that decomposition.

Replay with `tools/verify_logs.py --jobs 2 validation/turbmom_d16_alignment_audit.py`.
Sources and conventions are recorded in the repository's SHL31 AGARD,
round-jet LDA, temporal jet, and Moser–Rogers–Ewing data files.
