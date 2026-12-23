# Zero-pressure-gradient turbulent boundary layer, DNS profiles

Files `vel_XXXX_dns.prof`: mean velocity and Reynolds-stress profiles at Re_θ ≈ 670 to 3970 (XXXX = Re_θ), as
distributed by the KTH group. Each file header lists its integral quantities (Re_θ, Re_δ*, Re_τ, H12, c_f).

Source (as cited in the file headers):
- Schlatter, P. & Örlü, R. (2010). Assessment of direct numerical simulation data of turbulent boundary layers.
  J. Fluid Mech. 659. Register key `Schlatter2010` in `reports/turbmom_ops/papers.md`.
- Schlatter, P. et al. (2009). Bulletin APS 54(19), p. 59. Register key `Schlatter2009`.

Data archive: https://www.mech.kth.se/~pschlatt/DATA/ . No conversion is applied; the files are read by
`src/turbmom/data.py` (`_bl`) in wall units as published. Used by the scorecard ZPG rows.
