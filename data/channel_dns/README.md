# Plane turbulent channel flow, DNS profiles and budgets

- `hoyas_jimenez_Re{180,550,950,2000}.prof`: mean and fluctuation profiles; `.bal.uv` and `.bal.kbal`: budgets of
  −u'v' and k. Source: Hoyas, S. & Jiménez, J. (2008), Reynolds number effects on the Reynolds-stress budgets in
  turbulent channels, Phys. Fluids 20, 101511 (statistics), and Hoyas & Jiménez (2006), Phys. Fluids 18, 011702
  (data). Register keys `Hoyas2008`, `Hoyas2006`. The Re 180 file header also cites del Álamo & Jiménez (2003),
  Phys. Fluids 15, L41, for its data.
- `lozano_jimenez_Re4200.prof`: Lozano-Durán, A. & Jiménez, J. (2014), Effect of the computational domain on
  direct simulations of turbulent channels up to Re_τ = 4200, Phys. Fluids 26, 011702. Register key
  `Lozano-Duran2014`.

Archive: UPM torroja (torroja.dmt.upm.es). Normalisation as in the file headers (u_τ, ν/u_τ). No conversion is
applied; the files are read by `src/turbmom/data.py`. Used by the scorecard channel rows and the wall-budget work.

- `hoyas_jimenez_Re{550,950,2000}.bal.{uu,vv,ww}`: component budgets of the normal stresses, same source and
  citation as the `uv` and `k` budgets (https://torroja.dmt.upm.es/channels/data/statistics/, downloaded 2026-12-13,
  unchanged). Used by `reports/turbmom_ops/first_principles/fp22_pressure_split.py` (owner sandbox).
- `hoyas_jimenez_Re180.bal.{uu,vv,ww,kbal}`: the same at Re_tau 186, downloaded 2026-12-22 from the same archive
  (`Re180/balances/`), unchanged. Used by `validation/turbmom_v2_requirements_channel.py`.
