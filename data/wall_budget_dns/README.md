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
