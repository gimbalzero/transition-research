# True dissipation budgets for wall-bounded DNS

Reservation for Codex queue item 3 on `codex/turbmom-true-wall-budgets`,
using main at `db29a3a`. Scope: source data, documented reduction, and a
data-only validation table and log for pipe, ZPG boundary layer, Couette
and open channel where matched published budgets exist.

## Reduction fixed before examining outcomes

Use the published dissipation of turbulent kinetic energy in the same
velocity and length units as the mean and Reynolds stresses. If only the
diagonal Reynolds stress budgets are supplied, take half their dissipation
trace and normalize the sign explicitly. Require matching run, station,
wall, and normalization. Derive no dissipation from model balance.

At y/delta = 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8 and 0.9, report
Lambda = 0.8371 k^(3/2)/epsilon, L_nu = |uv|/(0.1374 |dU/dy| sqrt(k)),
P/epsilon = -uv (dU/dy)/epsilon and B = L_nu/Lambda. Compare B with
0.5 (2.86 y/Lambda)^(1/3) (D27) and report the measured/formula ratio.
Compare Lambda to D7 and D23 where W is a defined finite wall-region
stress width. Keep any missing source or undefined normalization explicit.
Repeat interpolation on thinned source grids and disclose unresolved points.

## Sources and alignment

- [Schlatter & Örlü, JFM 659 (2010), KTH profile and budget archive](https://www.mech.kth.se/~pschlatt/DATA/).
  `zpg/bud_*_dns_k.prof` are the ten matching k-budget profiles.
  Use column 5 with reversed sign for positive dissipation and column 4 for
  reported production. The first two columns match the existing
  `data/bl_dns/vel_*_dns.prof` grids in y/δ99 and y+. Use the original budget
  sign and column conventions together with the mean file's supplied shear.
- [Sillero, Jiménez & Moser, Phys. Fluids 25, 105102 (2013), Madrid DNS archive](https://torroja.dmt.upm.es/turbdata/blayers/high_re/).
  `zpg_sillero/` holds the original mean profiles and three diagonal Reynolds
  stress budgets at nominal Re_θ = 4000 and 6500. Column 7 of each budget
  is the negative dissipation contribution. Minus half their sum is the
  positive k dissipation. Component grids are identical. The mean and
  budget files use slightly different streamwise averaging windows at
  the same nominal station, with matching Re_τ within 0.1%. Interpolate each
  on its own y/δ99 grid and preserve that averaging-window limitation.

Source tables are preserved with line endings and trailing whitespace normalized.
Both archives give wall units. Define the planar boundary-layer width
as in D8, W = ∫(ν U_y − uv) dy / τ_wall over the published profile.
In the reduction, the production from the measured shear component and
the published budget production are printed separately. The 0.05 point
is included as an extra diagnostic. Thinning every second source sample
checks interpolation sensitivity. It cannot establish DNS grid convergence.

## Result

The pointwise D27 form gives a **systematic outer-region overprediction**
on the independent ZPG profiles. Across the three cases with Re_τ ≥ 1200,
the measured-to-predicted B ratio is **0.992–1.021** at y/δ99 = 0.30,
**0.868–0.906** at 0.50 and **0.783–0.809** at 0.80. Across all twelve
profiles and all sampled heights the ratio spans 0.203–1.365, with the
wider spread at low Reynolds number. All 120 comparisons move by ≤2%
when the source grids are thinned. The maximum change in B/D27 is 1.16%.

For Sillero Re_θ 6500 at y/δ99 = 0.5, the measured Λ/δ99 is **0.515**,
compared with **0.943** from D7 and **0.575** from D23. At 0.9 it is
**0.380**, compared with **1.128** and **0.610**. D23 is closer in the
outer layer and still overstates the edge length. The secondary D31
diagnostic prints |uv|²/(sqrt(k) W ε) at the same wall stations. These
wall-region values provide a comparison for the free-layer observation,
with W defined from the wall stress.

## Remaining source gaps

- [Pirozzoli pipe DNS](https://newton.dma.uniroma1.it/pipe/) publishes the
  matching mean and Reynolds stresses for the existing pipe profiles.
  The index and those profile files expose no pointwise k dissipation.
  The El Khoury et al. article was identified ([DOI](https://doi.org/10.1007/s10494-013-9482-8));
  no paired archive was recovered from the available KTH paths.
- [Pirozzoli Couette DNS](https://newton.dma.uniroma1.it/couette/) publishes
  mean/stress profiles without budgets. The UT Austin DNS host returned
  HTTP 503; the original Darmstadt Couette data landing path returned 404.
- [Pirozzoli open-channel DNS](https://newton.dma.uniroma1.it/open_channel/)
  publishes profiles and global flow properties, including the peak
  dissipation and its location. The peak does not supply a wall-normal
  dissipation profile.

The tested ZPG portion is complete. Pipe, Couette and open-channel
pointwise tests are blocked on paired budget data.

Replay with `python tools/verify_logs.py --jobs 2 validation/turbmom_wall_budget_dns.py`.
