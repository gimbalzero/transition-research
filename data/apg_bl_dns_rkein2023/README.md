# APG turbulent boundary layer DNS, β ≈ 1.7-3.3, Re_θ 2200-7800, Re_tau 740-1257 (Rkein & Laval 2023)

Source: H. Rkein & J.-P. Laval (2023), "Direct numerical simulation of adverse pressure gradient turbulent boundary
layer up to Re_θ ≈ 8000", Int. J. Heat Fluid Flow 103, 109195, doi:10.1016/j.ijheatfluidflow.2023.109195; open
author version https://hal.science/hal-04166459v1/document (read for the β definition only). Thesis (open):
H. Rkein (2021), "Direct numerical simulation of wall turbulence subjected to an adverse pressure gradient", PhD
thesis, Université de Lille, https://pepite-depot.univ-lille.fr/LIBRE/EDENGSYS/2021/2021LILUN031.pdf (read for the
definitions below). Dataset: J.-P. Laval (2024), "Data and statistics of a direct numerical simulation of adverse
pressure gradient turbulent boundary layer", Recherche Data Gouv, doi:10.57745/FMZ9HP, CC BY 4.0, version 1
(released 2024-10-17). `Profiles_ASCII.zip`, `TBL-APG-1D-STATISTICS-T2880-T4852.nc`, `documentation.pdf` and
`extract_profiles.py` were downloaded 2026-12-11 into the gitignored `data/sources/laval_apg_dns/`. The extract script
was read, not run. Required acknowledgement for raw-data use (dataset documentation): "The numerical simulation was
performed by J.P. Laval and H. Rkein with the HPC resources of GENCI at IDRIS under the allocation 021741".

Flow: Incompact3d DNS (sixth-order compact schemes). The APG is imposed by a wall-normal suction velocity at the top
boundary with zero spanwise vorticity there (the Kitsios et al. 2017 approach). Inflow comes from a precursor ZPG
DNS. ν = 1/2000 in code units (authors' script). Domain 0 ≤ x ≤ 800.

Conversion: `make_profiles.py` (python3 -I; log `make_profiles.log`) reads the authors' ASCII export and writes:
- `profile_ReTheta_NNNN.csv`: y/δ99, y+, U+, V+, u'u'+, v'v'+, w'w'+, u'v'+ (signed, negative), k+. These are the
  authors' profiles, x-averaged over ±50 grid points (±6.25 code units; about ±0.2 δ99 downstream).
- `cases.csv`: X, u_τ, U_e, δ99, δ1, θ, H12, β and Re_τ for each profile, taken from the evolution file at the
  profile's X. The profile header rounds u_τ to 4 digits.
- `evolution.csv`: the β history, every 8th station (Δx = 1).

| Re_θ | x | β | Re_τ | peak −uv+ |
|---|---|---|---|---|
| 2506 | 18 | 2.13 | 740 | 1.20 |
| 4012 | 124 | 3.15 | 791 | 1.98 |
| 5503 | 310 | 3.19 | 900 | 2.82 |
| 6500 | 464 | 2.87 | 1026 | 3.13 |
| 7012 | 519 | 2.75 | 1071 | 3.31 |
| 7513 | 633 | 2.29 | 1174 | 3.08 |
| 7826 | 698 | 1.75 | 1257 | 3.28 |

(all 13 profiles in cases.csv)

Definitions and caveats:
- Edge velocity: U_e = U_Ω(y_Ω), where U_Ω(y) = −∫0^y ⟨Ω_z⟩ dy and y_Ω is the height where ⟨Ω_z⟩ falls to 0.2% of
  its wall value. This follows Lighthill, Spalart & Watmuff (1993) and Kitsios et al. (2017); see the thesis,
  eqs. 3.11-3.12. The netCDF attribute names Spalart (1993).
- δ99 is the height where U = 0.99 U_e (thesis §3.4). δ1 and θ use the vorticity-based definitions (thesis
  eqs. 3.13-3.14).
- β: the file's "Rotta-Clauser pressure gradient", as supplied. Rkein & Laval (2023) define it as
  β = −(δ1/u_τ²) U_e dU_e/dx, which equals (δ1/τ_w) dP_e/dx. The authors' script differentiates a spline of U_e(x).
- Friction velocity: from the DNS wall shear.
- Check: Re_τ = δ99 u_τ/ν reproduces the dataset documentation's table at x = 400 (971) and x = 630 (1165). At
  x = 750 the documentation gives 1321; there β has already fallen to 0.82. The netCDF variable `delta_+`
  (35000-46000) is not Re_τ and is not used.
- β history:
  - β rises from 1.7 at the inlet to about 3.2-3.3 at x = 200-300, then falls to 2.5 at x = 600 and 1.7 at
    x = 700, as U_e levels off.
  - The layer is therefore out of equilibrium: decelerated, then relaxing. It is not a constant-β case.
  - Beyond x ≈ 750 the evolution file is outlet-affected (β 4 at x = 775, 23 at x = 800, Re_θ falling). No profile
    is taken there.
  - The first profile (x = 18) is within about 2 δ99 of the inflow.
  - Re_θ(x) is not monotonic at the 1-4% level (statistical noise in the vorticity-based θ). The Re_θ 7686 and 7826
    profiles are only 5 code units apart.
- Uncertainty: none stated in the dataset. Statistics are averaged over T U_e/δ_max ≈ 70 (documentation). No
  independent source exists at matched Re_τ and β.

Consequence for scoring: this set extends the committed APG profiles with −uv (Bobke et al. 2017: Re_τ ≤ 973,
Re_θ ≤ 4300) to Re_τ 1257 and Re_θ 7800 at β 1.7-3.3. The Reynolds gain over Bobke is modest (×1.3 in Re_τ). The
strongly decelerated Kitsios et al. (2017) β = 39 case (Re_τ about 1500, `data/apg_kitsios2017`) remains the
highest-Re_τ APG set committed. No open APG set with −uv at Re_τ ≥ 2000 was found (see the data session report).
