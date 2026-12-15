# NASA TMR reference results for S-A and Wilcox k-ω 2006 (baseline verification)

Downloaded 2026-12-15 from the NASA Turbulence Modeling Resource (https://tmbwg.github.io/turbmodels/), unmodified
(US Government work). Used by `validation/turbmom_baseline_verification.py` and
`reports/turbmom_ops/baseline_verification.md` (items V9-V12).

| File | Source page | Content |
|---|---|---|
| `sa-cf_cfl3d.dat` | flatplate_val_sa.html (FlatPlate_validation/) | CFL3D 545x385, SA, C_f vs Re_theta, M 0.2, Re 5e6/unit, ν̃_∞ = 3ν |
| `w06-cf_cfl3d.dat` | flatplate_val_w06.html | CFL3D 545x385, Wilcox2006-klim-m, C_f vs Re_theta, Tu 0.039%, ν_t∞ = 0.009ν (first rows: laminar/transition region) |
| `sa_cf_convergence_x097.dat` | flatplate_sa.html (FlatPlate/SA/cf_convergence.dat) | C_f at x = 0.97 vs grid, CFL3D and FUN3D (code spread) |
| `w06_cf_convergence_x097.dat` | flatplate_w06.html (FlatPlate/W06/cf_convergence_w06.dat) | same, Wilcox2006-klim-m |
| `sa_u_cfl3d.dat`, `sa_plus_cfl3d.dat`, `sa_utau_vs_x_cfl3d.dat` | channelflow_val_sa.html (ChannelFlow/Validation/) | 2DFDC channel, Re 80e6 on height, M 0.2, CFL3D 161x513: u(y) profile, y+ (log10 column), u_tau(x) |
| `w06_*` | channelflow_val_w06.html | same, Wilcox2006-klim |

Conversions (done in the script, not here): Re_tau = 0.5 median(y+/y) (channel height 1); U+ = u / u_tau(x = 500).
