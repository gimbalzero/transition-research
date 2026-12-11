# ZPG turbulent boundary layer LES, Re_tau 458-2479 (Eitel-Amor, Örlü & Schlatter 2014)

Source: G. Eitel-Amor, R. Örlü & P. Schlatter (2014), "Simulation and validation of a spatially evolving turbulent
boundary layer up to Re_θ = 8300", Int. J. Heat Fluid Flow 47, 57-69, doi:10.1016/j.ijheatfluidflow.2014.02.006.
Data: KTH/FAU simulation database (https://www.lstm.tf.fau.de/database/simulation-database/, entry "Turbulent boundary
layers at various Re up to Re_theta=8300, LES", "profiles: zip"). The link is a Google Drive file (id
1sE5IARaH53kDkJwKKRMjEIZJxVytBNZj) that holds a tar.gz archive dated 2014-05-30. It was downloaded 2026-12-11 into the
gitignored `data/sources/eitelamor2014_les/`. The database page says the data are free to use with a reference to the
original publications.

Conversion: `make_profiles.py` (python3 -I; log `make_profiles.log`) reads `vel_NNNNN.prof` (the file number is a
station index, not Re_θ) and writes `profile_ReTau_NNNN.csv` (y/δ99, y+, U+, dU+/dy+, u'u'+, v'v'+, w'w'+, u'v'+,
k+) and `cases.csv` (Re_θ, Re_δ*, Re_τ, H12, c_f per station). The archive also holds Reynolds-stress budgets
(`bud_*.prof`) and x-evolution files (`cf.data`, `re.data`). They are not converted here and can be added if needed.

| station | Re_θ | Re_τ |
|---|---|---|
| vel_05000 | 4428 | 1367 |
| vel_06000 | 5095 | 1561 |
| vel_07000 | 5746 | 1751 |
| vel_08000 | 6381 | 1937 |
| vel_09000 | 7001 | 2118 |
| vel_10000 | 7603 | 2299 |
| vel_11000 | 8183 | 2479 |

Lower stations (Re_τ 458-1169) are also converted.

Definitions:
- Edge: δ99 as written by the authors (Re_τ = δ99+). The integral definitions follow Schlatter & Örlü (2010).
- Friction velocity: from the LES wall shear. The LES is wall-resolved (spectral, with a relaxation-term subgrid
  model).
- Reynolds stresses: the file does not state whether a subgrid part is included. Treat the stresses as the
  resolved field.
- Uncertainty: none stated in the files. The paper validates the LES against DNS and experiments, but has not been
  read here.
- Spread against the Sillero et al. DNS at matched Re_τ (1367 vs 1307; 1937 vs 1989): peak −uv+ within 1%, l/δ99
  within 1-3% (`validation/turbmom_highre_wall_targets.log`).

Consequence for scoring: this is the only open ZPG simulation with −uv found between Re_τ 2000 and 2480.
Its numbers are LES values, so check any conclusion that rests on them against the DNS where the two overlap.
