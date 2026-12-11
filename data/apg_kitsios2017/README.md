# Kitsios et al. (2017) self-similar APG turbulent boundary layer DNS: profile stations

Source: V. Kitsios, A. Sekimoto, C. Atkinson, J. A. Sillero, G. Borrell, A. G. Gungor, J. Jimenez & J. Soria,
"Statistics and TKE budgets of beta = 0, 1, 39 turbulent boundary layer DNS", Monash University figshare dataset,
doi 10.26180/5d1f2b59e66ea (article 8790785), licence CC BY 4.0. Downloaded 2026-12-10 (files mildAPG_Beta1.dat,
strongAPG_Beta39.dat; ASCII, columns x y U V uu vv ww uv uw vw over the "domain of interest"; kinematic viscosity
0.000285714, density 1).
Reference: Kitsios et al. (2017) Direct numerical simulation of a self-similar adverse pressure gradient turbulent
boundary layer at the verge of separation. J. Fluid Mech. 829, 392-419.

Conversion: `make_profiles.py` (run with `python3 -I` on the gitignored source files in data/sources/kitsios2017/)
takes three stations per case (25%, 50%, 75% of the x range) and writes y, U, uu, vv, ww, uv in source units.
`stations.dat` lists x, u_tau (from the wall gradient at the first off-wall point), delta99 (U = 0.99 max U), delta*,
theta, Re_theta and beta = -(delta*/u_tau^2) U_e dU_e/dx (central differences over +-5 stations).
Check against the paper: beta 1.05-1.08 (mild case, nominal 1) and 38-48 (strong case, nominal mean 39 over
Re_theta 10000-12300); Re_theta 10600-11280 for the strong case (paper's self-similar range 10000-12300).

## Matched dissipation budgets

The `.eps` files contain original y and signed pseudo-dissipation of
k from column 7 of `mildAPG_Beta1_KEbudgets.dat` and
`strongAPG_Beta39_KEbudgets.dat`. The archive gives these terms in
source units. Take minus the stored term for positive ε and apply
ε⁺ = νε/u_τ⁴ using the matching station friction velocity.
`make_budgets.py` matches x to the precision in `stations.dat` and
checks every wall-normal coordinate against the committed stress
profile. The D35 comparison retains the source profile reduction's
δ99 convention and differentiates the mean velocity on its own grid.

The raw downloads are [mild APG](https://ndownloader.figshare.com/files/21860688)
and [strong APG](https://ndownloader.figshare.com/files/21860691).
Both match the [archive record](https://doi.org/10.26180/5d1f2b59e66ea)
MD5 checksums `bbffdc1c9dc45c48fc39fe311b4f29d2` and
`5c7fc465b287cd652f2bf3367ad2837c`, respectively. Save the originals in
`data/sources/kitsios2017/` and run
`python -I data/apg_kitsios2017/make_budgets.py data/sources/kitsios2017`.
