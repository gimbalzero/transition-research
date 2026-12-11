# Measured spreading rates for free shear flows

Queue item 6, compiled from the archive at `937b090`. The ranges below are
the spread among the archived cases. Measurement uncertainty and numerical
error require their own estimates. The operating condition and thickness
definition determine which entries are appropriate for scoring. When a
calculation represents one experiment or DNS, use that case's target. For a
local rule with no input for upstream conditions, use the matching regime's
range and still show errors against its individual cases.

## Definitions

- **Jets.** Use the half-width `b` at half the centreline velocity excess
  above ambient. In still air, `S = db/dx`. In co-flow, `S_total =
  [(U_coflow + u_s)/u_s] db/dx` and `S_coflow = (U_coflow/u_s) db/dx`, where
  `u_s` is the centreline excess. The temporal DNS rate is `S_t = (1/u_s) db/dt`.
- **Wakes.** Use the half-deficit width `b` and centreline deficit `u_s`.
  The spatial rate is `S = (U_inf/u_s) db/dx`. The temporal counterpart is
  `(1/u_s) db/dt`. A rate defined using the full width must be halved before
  entering this comparison.
- **Mixing layers.** Let `ΔU = U1 − U2` and `U_c = (U1 + U2)/2`. The spatial
  momentum-thickness rate is `r_m = (U_c/ΔU) dθ/dx`. Its temporal counterpart
  is `(1/ΔU) dθ/dt`. Here `θ = ∫U*(1 − U*) dy` with `U* = (U − U2)/ΔU`.
  Replace `θ` with `δ_ω = ΔU/max|dU/dy|` for `r_ω`, or the 10–90% width
  for `S_10–90`. The Mehta `r_m` entries below
  use Result 83's profile-weighted convection speed.

## Archive ranges and scoring references

| Flow and conditions | Rate and observed spread | Source and reason for the spread | Target for a matching calculation |
|---|---|---|---|
| Plane wake, spatial small deficit | `S` **0.0718–0.1026** over 10 unforced cases. Four cylinders **0.0805–0.0828**, screens **0.0766–0.0904**, strip **0.0718**, flat plate **0.0868**, airfoil **0.1026**. Three flap-forced cases **0.1029–0.1447**. | [Wygnanski, Champagne & Marasli (1986), table 2](../../data/plane_wake_wygnanski1986/table2.csv). Their deficit shape collapses across bodies, while large coherent structures retain the effects of the generator and flap forcing. | **0.072–0.103** for an unspecified unforced spatial generator. Use its own rate when the generator or flap forcing is specified. |
| Plane wake, tripped flat plate | `S` **0.079–0.085** over three far-wake station pairs. Moser et al. quote **0.090** from the 1993 flat-plate experiment. | [Weygandt & Mehta (1989), figs. 3–4](../../data/plane_wake_weygandt_mehta1989/README.txt) and the [1993 comparison in Moser et al.](../../data/plane_wake_moser1998/README.md). The 1989 dataset used upstream trips and finite-deficit stations. | **0.085** for the 1989 mature far-wake station pairs. Compare like stations when scoring a march. |
| Plane wake, temporal DNS | `S_t` **0.060** unforced, **0.105** weakly forced, **0.290** strongly forced. The full plane-wake archive spans **0.060–0.290**. | [Moser, Rogers & Ewing (1998)](../../data/plane_wake_moser1998/README.md). Their full-width `β` is **0.12**, **0.21**, and **0.58**. Two turbulent initial boundary layers seed the unforced case. Added two-dimensional perturbations strengthen spanwise coherence. The strong case is only approximately self-similar. | Existing mixed DNS/experiment benchmark **0.060–0.105** covers the unforced and weakly forced DNS and the unforced spatial experiments. Score the strong-forcing case against **0.290** when that forcing is represented. |
| Round wake, high local Reynolds number | `S` **0.267–0.679**. Gourlay et al. temporal DNS **0.267**, Johansson disk experiment **0.679**. | [Johansson, George & Gourlay (2003)](../../data/round_wake_johansson2003/README.md). In the verified `x^(1/3)` regime at local Reynolds number above 500, the half-deficit width is `1.375 δ*` and `S = 1.375 a/(3b_fit)`, where `a` and `b_fit` are the width and deficit similarity coefficients. A Gaussian initial profile with noise and a disk-generated wake have similar mean shapes and a 2.5-fold spread in growth. | **0.27–0.68** for an unspecified case in this regime. For a specific initial condition, score its own rate. Older wakes outside this regime and the [square and fractal plate near wakes](../../data/integral_scales_free_shear/README.md) have different development. The archive has no verified comparable slope for the Liu & Sarkar LES. |
| Plane jet, spatial still air | `S` **0.100** directly tabulated. Historical reference **0.100–0.110**. | [Gutmark & Wygnanski (1976), AGARD SHL31 header](../../data/free_shear_agard/SHL31_planejet.dat), a hot-wire dataset. [Result 18](../turbmom_results/R18.md) traces the wider band to Pope's chapter 5 via lecture notes. The archive does not give a case-level measurement for **0.110** or a source-specific reason for that endpoint. It contains [Cafiero & Vassilicos (2019) stress readings](../../data/free_shear_r85/README.md) without a comparable archived constant width slope. | **0.100** for SHL31, or **0.100–0.110** for continuity with the existing benchmark. Treat the upper end as a secondary reference. |
| Plane jet, spatial co-flow | `db/dx` **0.0153–0.0243**, `S_total` **0.078–0.096**, `S_coflow` **0.062–0.080** over fit windows with representative `u_s/U_coflow` **0.210–0.394**. | [Bradbury & Riley (1967), reproduced by Gaskin & Wood (2001)](../../data/plane_jet_coflow/README.md). Width and centreline excess were digitised separately. Both the co-flow multiplier and the fit window matter, and the figure-reading bounds overlap across cases. The original experiments appear to include confinement and varying ambient turbulence. | Use the matched co-flow window and the declared velocity multiplier. The archived overlap gives limited evidence for a trend across velocity ratios. |
| Plane jet, temporal DNS | Cimarelli et al. **0.0732** from width growth and **0.0711** from momentum balance. Van Reeuwijk & Holzner **0.0715–0.0741** from momentum balance. The latter's raw-width readings give **0.0937 or 0.1873** under the two flux conventions. | [Van Reeuwijk & Holzner (2014) and Cimarelli et al. (2021)](../../data/plane_jet_temporal/README.md), with the conversions in the [R79 log](../../validation/turbmom_r79_temporal_jet.log). The alternate flux readings differ by a factor of two. The flow develops in time, and the Reynolds numbers also differ between the DNS cases. | **0.071–0.074** as a temporal diagnostic with the cited normalisation. Cimarelli's width-based check anchors the direct-growth comparison. Keep the unresolved readings visible. |
| Round jet, spatial still air | Archive **0.086–0.102**. Hussein et al. **0.094** by LDA/flying hot wire, **0.102** by stationary hot wire. Wygnanski & Fiedler **0.086**. Westerweel et al. **0.0965**. | [Hussein, Capp & George (1994), §3 and table 3](../../data/round_jet_hcg1994/README.md). Stationary hot-wire profiles broaden through cross-flow errors, and the older low rate came from a confined facility. Hussein et al. recovered **0.97** of the input momentum by LDA/flying hot wire versus **1.07** by stationary hot wire. [Westerweel et al. (2009), §4.1](../../data/intermittency_free_shear/interface_stats.csv) report the mean-velocity half-width from a lower-Reynolds-number water jet measured with PIV alongside LIF. | **0.094** for the HCG reference, with **0.0965** a check at different conditions. The legacy **0.086–0.102** range includes method and confinement effects. No comparable round-jet DNS slope was located in the committed source data. |
| Mixing layer, temporal DNS | Published `r_m` **0.014** unforced, **≈0.014** weakly forced, **0.017** strongly forced. Using the reported `δ_ω/θ = 4.8` gives `r_ω` **0.067**, **≈0.067**, **0.082**. | [Rogers & Moser (1994)](../../data/mixing_layer_rogers_moser1994/README.md). Initial turbulent boundary layers and added two-dimensional disturbances set the level of spanwise-coherent rollers. The strong case lacks full self-similarity. In the [AGARD time traces](../../data/free_shear_r85/rogers_moser1994_shl05), comparable short windows give unforced/weak-forcing `r_m` **0.0133–0.0139** but `r_ω` **0.0307–0.1006**. The vorticity slope is sensitive to the fit window and forcing. | **0.014** for the unforced DNS. Report a slope against time or a matched window for the forced runs. Lusher et al.'s [roll-up time series](../../data/free_shear_r85/README.md) supplies a transient check in its native units and does not set a self-similar band. |
| Mixing layer, spatial experiments | `r_m` **0.014–0.022** in the review range quoted by Rogers & Moser. Bell & Mehta **0.016** as quoted there. Oster & Wygnanski **0.0158–0.0169** from two fit windows. Mehta's self-similar cases **0.0178–0.0181**. | [Rogers & Moser's literature comparison](../../data/mixing_layer_rogers_moser1994/README.md), [Bell & Mehta (1990), AGARD SHL01](../../data/free_shear_agard/README_source.txt), [Oster & Wygnanski (1982), AGARD SHL03 c16](../../data/free_shear_r85/oster1982_shl03/c16.dat), and [Mehta (1991), AGARD SHL02](../../data/mixing_layer_mehta1991/README.md). The Bell & Mehta native thickness slopes are **0.02316** untripped and **0.01852** tripped, showing a change with initial boundary-layer state. Oster & Wygnanski are unforced at `U2/U1 = 0.6`. At Mehta's higher ratios **0.8** and **0.9**, the splitter-plate wake persists and [Result 83](../turbmom_results/R83.md) gives **0.0212** and **0.0256**. | **0.014–0.022** for the broad momentum-thickness benchmark, with **0.018** as the Mehta **0.5–0.7** reference. Use a splitter-plate-matched comparison at **0.8–0.9**. The Delville data archived here contain stress and profile checks with insufficient documented thickness development for an additional slope. |

## Mixing-layer width check

The [legacy scorecard](../../src/turbmom/scorecard.py) uses **0.060–0.110**
for `S_10–90`. The Rogers–Moser README's vorticity-width rates are `r_ω`.
The conversion needs the measured profile shape. For
`U* = (1 + erf(y/δ))/2`, the 10–90% width is `1.81239 δ` and the vorticity
width is `1.77245 δ`. Using Mehta's published dashed fits with that profile
gives `S_10–90` **0.0865**, **0.0851**, **0.0864** at `U2/U1` **0.5**, **0.6**,
**0.7**. The higher-ratio cases give **0.1008** and **0.1260** with the same
conversion, as approximate diagnostics for splitter-plate influence. The
**0.1260** above the legacy band is a reason to use an inlet-matched test
for that case. It does not change the historical gate.

The [replay script](../../validation/turbmom_free_shear_bands.py) and
[output](../../validation/turbmom_free_shear_bands.log) check the archived
width conversions and fit windows. All published scorecard bounds remain
as recorded for comparisons with earlier results.
