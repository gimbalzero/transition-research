# Plane Couette dissipation from the DNS production excess

Pirozzoli, Bernardini & Orlandi (2014), *Turbulence statistics in Couette
flow at high Reynolds number*, JFM 758, 327–343.
[Article](https://doi.org/10.1017/jfm.2014.529).
[Author's manuscript and DNS profiles](https://newton.dma.uniroma1.it/couette/).

Use the four vector curves in figure 9 of the author's manuscript. They
give the measured DNS quantity y⁺(P⁺−ε⁺), with ε = 2ν〈s′ᵢⱼs′ᵢⱼ〉.
Match C1–C4 to the tabulated wall-unit mean and Reynolds-stress profiles.
Recover P⁺ = −〈u′v′〉⁺ dU⁺/dy⁺ by differentiating the matching mean,
then subtract the plotted excess divided by y⁺ to obtain ε⁺.
For comparison to the kinetic-energy budget convention, subtract
d²〈v′²〉⁺/dy⁺² to convert the strain dissipation to
ν〈∂ⱼu′ᵢ ∂ⱼu′ᵢ〉 in wall units. This identity follows from
incompressibility and wall-parallel homogeneity in plane Couette flow.

Apply the existing D32 reductions at the same y/h samples. Thin both
the source profiles and the digitized curves, recompute the derivatives,
and compare the reductions with the same 2% sensitivity criterion.
The reconstructed production and dissipation share the measured mean
profile. Figure 9 provides the budget difference directly.

`excess_*.csv` stores the vector paths in physical plot coordinates.
The paths and the ASCII profiles use different wall-normal samples.
The reduction interpolates them in wall units and checks sensitivity by
thinning each grid separately. All 40 reported B/D27 points change by
less than 0.34%. For case C4 at y/h = 0.50, Λ/h is 2.132 and B/D27 is
0.755. The unbounded term in the D33 form is 2.86y/h = 1.43 there,
so the reconstructed value admits no finite positive cap in that form.

Regenerate the CSVs with PyMuPDF installed using
`python -I data/wall_budget_dns/couette_pirozzoli/make_profiles.py path/to/paper.pdf`.
The linked author manuscript (`paper/paper.pdf`) has SHA-256
`ae34edf4defb31821030aded8fa99f996b026b224afb7bc0c818415d99059a6b`.
