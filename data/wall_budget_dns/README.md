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
- [Lee & Moser, JFM 774 (2015)](https://doi.org/10.1017/jfm.2015.268),
  nominal Re_τ = 1000 and 5200 plane channels. `channel_lee_moser/` holds
  the mean, velocity fluctuation and k-budget tables. Use columns 4 of the
  mean, 9 and 6 of the fluctuations, and 8 and 3 of the budget for
  dU⁺/dy⁺, k⁺, uv⁺, positive ε⁺ and production, respectively. All three
  profile grids match exactly. Here the outer length is the half-depth h.
  The Texas archive returned HTTP 503. The six raw files from the
  [pinned Bachant mirror](https://github.com/petebachant/boundary-layer-turbulence-modeling/tree/3d8e583d585a543c5ba3537756c132ea8dd4cde0/data/lee-moser-channel)
  matched the [independent published checksums](https://github.com/ritikmangotra22/pressure-strain-ml-baselines/blob/5b2752d5ccbc7e714eee9b79531ddd4a33513196/data/raw/lee_moser_2015/SHA256SUMS.txt)
  byte for byte before whitespace normalization. The archived [original
  Re_τ = 5200 k budget](https://web.archive.org/web/20190419184311id_/http://turbulence.ices.utexas.edu:80/channel2015/data/LM_Channel_5200_RSTE_k_prof.dat)
  matched the same checksum.
- [Pirozzoli et al., JFM 758 (2014)](couette_pirozzoli/README.md),
  four Couette cases. Recover dissipation from the digitized DNS
  production excess and matching mean and stress profiles.
- [Pirozzoli et al., JFM 926 (2021)](pipe_pirozzoli2021/README.md),
  six pipe cases. Recover dissipation from the digitized DNS
  production-to-loss ratio, including the radial viscous diffusion
  computed from the matching kinetic energy profiles.

Source tables are preserved with line endings and trailing whitespace normalized.
The archives give wall units. Define the stress width as in D8,
W = ∫(ν U_y − uv) dy / τ_wall over the published profile.
For pipe flow the integrand carries the radial area weight 1 − y/R.
In the reduction, the production from the measured shear component and
the published budget production are printed separately where available.
The Couette and pipe reconstructions share one production estimate
from the differentiated mean velocity and the published Reynolds stress.
The 0.05 point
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

## Channel extension

The same reduction and D33 inversion give the following pointwise caps.
The Hoyas–Jiménez rows are the original D33 comparisons.

| Channel DNS | Re_τ | L_c/h at y/h = 0.40 | 0.50 | 0.60 |
| --- | ---: | ---: | ---: | ---: |
| Hoyas–Jiménez | 550 | 0.636 | 0.661 | 0.656 |
| Hoyas–Jiménez | 950 | 0.682 | 0.696 | 0.690 |
| Lee–Moser | 1001 | 0.726 | 0.737 | 0.726 |
| Hoyas–Jiménez | 2000 | 0.804 | 0.798 | 0.777 |
| Lee–Moser | 5186 | 0.856 | 0.850 | 0.829 |

The cap rises again from Re_τ ≈ 2000 to ≈ 5200 at these stations.
The shift is about 6.5% at y/h = 0.50. All 20 new B/D27 comparisons
change by at most 0.02% when thinned, and the finite pointwise caps
change by at most 0.15%. At Re_τ ≈ 5200 and y/h = 0.10, Λ exceeds
2.86y, so the assumed D33 form has no finite positive cap there. The
result supports a mid-channel trend through the sampled Reynolds numbers.
The comparison uses two DNS archives and finite-Re profiles.

The [Klebanoff ZPG profile](../zpg_klebanoff1955/README.md) tabulates
the published turbulent occupancy fit and records the source thickness
convention.

## Couette and pipe extensions

At the highest-Re Couette case, Λ/h is 2.132 at y/h = 0.50,
above the D33 maximum 2.86y/h = 1.43 at that station. In the three
highest-Re pipe cases, B/D27 is 0.788–0.821 at y/R = 0.50.
The pointwise pipe and Couette dissipation values are reconstructions
from published DNS curves and mean profiles. Both curves and profile
grids were thinned. All 40 Couette points and 58 of 60 pipe points
pass the 2% B/D27 check. The two exceptions occur near the wall of the
lowest-Re pipe case and are flagged in the log.

The El Khoury pipe study and the Hoyas–Oberlack Couette study have
potential comparison profiles. The available links did not yield their
matched pointwise budgets. The [Pirozzoli open-channel archive](https://newton.dma.uniroma1.it/open_channel/)
supplies the peak dissipation and its location. A full open-channel
comparison still needs wall-normal dissipation data.

Replay with `python tools/verify_logs.py --jobs 2 validation/turbmom_wall_budget_dns.py validation/turbmom_d33_outer_cap_from_true_eps.py`.
