# ZPG turbulent boundary layer, planar PIV, Re_tau(δ99) 1039-3590 (Delft DU-BLF; Knoop, Hassanein & Baars 2025)

Source paper: M. W. Knoop, A. Hassanein & W. J. Baars (2025), "Development and characterisation of a turbulent
boundary layer facility at the Delft University of Technology", Aerospace Science and Technology 168, 110972,
doi:10.1016/j.ast.2025.110972. The paper is open access (CC BY). It could not be read in this session: the publisher
host refuses automated access, and the TU Delft repository file is not served. It is listed as wanted in the report.
Dataset: "Dataset underlying the publication: Development and characterisation of a turbulent boundary layer facility
at the Delft University of Technology", 4TU.ResearchData, doi:10.4121/d0af5e8b-6bde-4c02-a165-c752b5ab435a, CC BY 4.0,
version April 2025. `PIV.zip` (md5 fa1cd9e0cd70adb33c9941813b3a7743), `PTV.zip` and `readme.txt` were downloaded
2026-12-11 into the gitignored `data/sources/delft_tbl_2023/`. `HWA.zip` (5.9 GB of time series, u only) was not
downloaded.

Conversion: `make_profiles.py` (python3 -I; log `make_profiles.log`) reads `PIV/U{05,10,15,20}/EXPparam.mat` and
writes `profile_U*.csv` (y/δ99, y+, U+, u'u'+, v'v'+, u'v'+ signed, plus dimensional y and U) and `cases.csv`.
The 2C PIV gives no w'w', so there is no k. The data are not smoothed or filtered. Measurement station: x = 6.8 m.

| case | U∞ (m/s) | u_τ (m/s) | δ99 (m) | δ_file (m) | Re_τ(δ99) | Re_τ(δ_file) | Re_θ | H12 | first y+ |
|---|---|---|---|---|---|---|---|---|---|
| U05 | 4.574 | 0.1846 | 0.0840 | 0.1092 | 1039 | 1351 | 3079 | 1.367 | 9.1 |
| U10 | 9.157 | 0.3352 | 0.0871 | 0.1084 | 1940 | 2415 | 6533 | 1.362 | 14.8 |
| U15 | 13.73 | 0.4919 | see cases.csv | 0.1084 | 2782 | 3552 | | 1.338 | |
| U20 | 18.28 | 0.6408 | | 0.1084 | 3590 | 4647 | | 1.331 | |

Definitions and caveats:
- Edge: δ99 is recomputed here as the first height where the mean velocity reaches 0.99 U∞, by linear
  interpolation. The PIV profile reaches U∞ by y = 0.14 m in every case. The file's own `delta` is 1.25-1.30 δ99.
  Its definition is not given in the dataset readme; it may be a composite-profile fit thickness, which has not been
  verified. The dataset's quoted range "Re_τ 1400 to 5100" uses a δ other than δ99. On δ99 the highest case is
  Re_τ = 3590.
- Friction velocity: `Utau` as supplied. The method (Clauser fit, composite fit or direct measurement) is not stated
  in the dataset readme.
- Uncertainty: none stated in the dataset readme. The paper's values have not been read. The PIV interrogation
  window and spatial resolution are unknown here. The near-wall −uv peak (y+ 50-150 at these Re) is
  resolved by the first point, but peak values carry the spatial-filtering bias usual for PIV.
- Spread against simulations at matched Re_τ:
  - U10 (1940) against Sillero DNS (1989) and EOS LES (1937): peak −uv+ 0.961 vs 0.973 and 0.964; l/δ99 within
    3.2% at η = 0.3-0.7.
  - U05 (1039) against EOS LES (1169): l/δ99 within 1% at η = 0.3 and 0.5, and 8% higher at η = 0.7.

  See `validation/turbmom_highre_wall_targets.log`.

Consequence for scoring: this is the only open set found with measured −uv in a ZPG boundary layer above Re_τ 2500
(δ99 based). Use it as a measured check with an unknown u_τ method. Its Re_τ does not reach 4000 on δ99.
