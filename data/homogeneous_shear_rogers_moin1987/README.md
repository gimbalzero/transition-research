# Homogeneous turbulent shear flow DNS (Rogers & Moin 1987; AGARD database case HOM23)

Rogers, M. M. & Moin, P. (1987), The structure of the vorticity field in homogeneous turbulent flows, J. Fluid Mech.
176, 33-66, doi:10.1017/S0022112087000569. Same simulations as Rogers, Moin & Reynolds (1986), Stanford report TF-25,
https://web.stanford.edu/group/tfsa/TF_reports/TF-025_Rogers.pdf (open). Files are the AGARD AR-345 database (Jimenez
et al. 1998, A selection of test cases for the validation of large-eddy simulations of turbulent flows, AGARD-AR-345),
chapter 3, case HOM23: https://torroja.dmt.upm.es/turbdata/agard/chapter3/HOM23/ (downloaded 2026-12-13, unchanged).

- `hom23{u,w,x}U.dat`: runs C128U, C128W, C128X. Columns St, <u1u1>, <u2u2>, <u3u3>, <u1u2>, epsilon, with the shear
  S and viscosity in the header (units of the simulation; only ratios are used).
- `hom23{u,w,x}L.dat`: integral length scales, same runs.

Runs (from the database index): S 28.284 / 56.568 / 14.142, nu 0.010 / 0.020 / 0.005, maximum St 16 / 28 / 14.
Used by: wildcard a35 (`reports/turbmom_ops/lines/wildcard/sketches/a35_constants.py`), the active-part constants.
The binary C128*.bin files (spectra) are not downloaded.

Register rows (for the coordinator):
| RogersMoin1987 | Rogers, M. M. & Moin, P. (1987). The structure of the vorticity field in homogeneous turbulent flows. J. Fluid Mech. 176, 33-66 | 10.1017/S0022112087000569 | data (wildcard a35 constants) | wanted |
| RogersMoinReynolds1986 | Rogers, M. M., Moin, P. & Reynolds, W. C. (1986). The structure and modeling of the hydrodynamic and passive scalar fields in homogeneous turbulent shear flow. Stanford TF-25 | https://web.stanford.edu/group/tfsa/TF_reports/TF-025_Rogers.pdf | data source (wildcard a35) | open URL (12.7 MB) |
| AGARD-AR-345 | Jimenez, J. et al. (1998). A selection of test cases for the validation of large-eddy simulations of turbulent flows. AGARD-AR-345 | https://torroja.dmt.upm.es/turbdata/agard/ | data (HOM23) | open |
