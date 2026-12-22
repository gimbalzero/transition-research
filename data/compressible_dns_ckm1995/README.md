# Supersonic isothermal-wall channel DNS of Coleman, Kim & Moser (1995)

G. N. Coleman, J. Kim and R. D. Moser (1995), *A numerical study of turbulent supersonic isothermal-wall channel flow*,
J. Fluid Mech. 305, 159-183, https://doi.org/10.1017/S0022112095004587 (paper not read). Files provided by G. Coleman on
the NASA Turbulence Modeling Resource, "DNS: Supersonic Isothermal-Wall Channel Flow", downloaded 2026-12-22 from the
official mirror https://tmbwg.github.io/turbmodels/Other_DNS_Data/supersonic-channel.html (files `M=1x5.dist`,
`M=3.dist`, renamed, otherwise unchanged).

Mean profiles across the whole channel (y from -1 to 1); block "Group I" holds y, rho, p, T, u, v, w, mu. Case A: M 1.5,
Case B: M 3. Each header prints `utau` and `Re-tau`; with the wall density and unit wall viscosity they give
rho_b u_b h/mu_w = 3001 and 4882 in the files' units. Viscosity follows T^0.7
(from the files' mu and T).

Used by `validation/turbmom_b1d_source_routes.py` (B1D source-uncertainty page). Not a row source.
