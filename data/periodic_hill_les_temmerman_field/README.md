# Periodic hill LES at Re_h 10595 (Temmerman, Leschziner et al.): the full 196 × 128 field, all six stresses and all stress budgets (dissipation is a residual)

**Source.** The same LES and the same two NASA TMR files as `data/periodic_hill_les_temmerman_budgets`, which committed
only columns at fixed x; that README has the citations (Temmerman et al. 2003, IJHFF 24; Fröhlich et al. 2005, JFM
526; Jang et al. 2002, FTC 69), the flow description and the term definitions, and is not repeated here. TMR page:
https://tmbwg.github.io/turbmodels/Other_LES_Data/2dhill_periodic.html. **Licence/terms: the page states none**
(NASA-hosted, openly distributed). A subset is ERCOFTAC Classic Collection case 081 (the Classic Collection wiki is
CC BY-NC-SA 4.0; this copy is from TMR, not ERCOFTAC).

**Provenance** (downloaded 2026-12-13 UTC, unauthenticated HTTPS GET): `hill-les-avgresults-dat.zip` (zip sha256
ec4efac34d1759ab35b9c6bef8e9a30b1604239fd1026989b8acd12fbbd625e2) and `hill-les-budgets-all-dat.zip` (zip sha256
5d07a6b05b9d70c9ab0739e08d57206fdbb6e9754a74bbf409833a1fd81a71b4) from https://www.nasa.gov/wp-content/uploads/2025/11/,
the same bytes as fetched on 2026-12-12 for the columns directory. Member sha256 in `make_field.log`. Kept in
gitignored `data/sources/hill_les_tmr/`.

**What is committed.**

| File | Content |
|---|---|
| `hill_les_field.npz` | 70 float32 arrays of shape (128, 196) [j wall-normal from the lower wall, i streamwise]: every variable of both source files at every cell centre, values unmodified (the source is single precision). 6.4 MB |
| `make_field.py` + `.log` | generator; the log lists the source-name → array-name mapping |
| `read_hill_les.py` | `load()` |
| `check_hill_les.py` + `.log` | loader check |

**Arrays.** Mean file: `x`, `y` (cell centres, h), `p`, `u`, `v`, `w` (over U_b), `nu_t_over_nu` (SGS viscosity),
`uu`, `vv`, `ww`, `uv`, `uw`, `vw`, `k` (resolved, over U_b²). Budgets for k, uu, uv, uw, vv, vw, ww:
`budget_<term>_<comp>` with term ∈ production, turb_transport, pres_strain, pres_diffusion, visc_diffusion,
dissipation, convection, sgsterm. **Sign convention at source:** dissipation and convection are stored as the
negatives of the usual definitions, so 0 = P + T + Π + D_p + D_ν + dissipation + convection.

**Dissipation is NOT an independent quantity.** Source: "Dissipation (eps_ij) was NOT computed, it was determined
from the other terms to make the balance sum to zero"; the source quotes Fröhlich et al. (2005) that an explicit
evaluation gave about 50-70% of that value. Checked: the seven non-SGS terms sum to zero to 2e-7 of rms P (ww: 2e-4),
so the residual excludes `sgsterm`; adding `sgsterm` leaves 3-9% of rms P. The residual ε has the wrong sign at some
points (k: up to 1.4e-3 against a range of 0.17). Any use of ε from this set uses a residual that absorbs the SGS,
numerical and sampling errors of every other term. Re_t and P/ε formed from it are not independent of the budget.

**Grid spacing in the region of interest** (`check_hill_les.log`): curvilinear, i-lines not vertical (x varies by up to
0.53h along a line). Streamwise spacing 0.032-0.069h along the wall line, 95 cells in the main bubble (U < 0 on the
first line for x = 0.24-4.74; at most 0.53h tall, x = 1.79). Wall-normal: first cell centre 0.0025-0.0034h; 0.012-0.018h
at mid-channel. Differentiability: P_k from the resolved stresses and curvilinear finite differences matches the source
production_k to 1.4% rms; continuity rms 0.2% of rms ∂U/∂y.

**Other checks.** k equals ½(uu + vv + ww) to 3e-7. Linear interpolation of this field along j-lines reproduces the
committed `periodic_hill_les_temmerman_budgets/columns.csv` at x/h 1, 2, 4 and 6 to 5e-7.

**What is NOT in it.** An independent dissipation (see above); SGS stresses (only ν_t and the SGS term in the
budgets); sampling-error estimates. It is LES (resolved stresses only), at a resolution the source itself calls
about 10 Kolmogorov lengths.

**Register rows for `reports/turbmom_ops/papers.md`:** no new paper; add `data/periodic_hill_les_temmerman_field`
to the "Used for" column of the rows for Temmerman et al. 2003, Fröhlich et al. 2005 and Jang et al. 2002 (they are
registered for `data/periodic_hill_les_temmerman_budgets`; if not, see that README for the citations).

**Consequence for use.** All six resolved stresses on a full hill field at 0.03-0.07h spacing (3-6 times finer than
the Xiao columns that stopped Result 108): it can support a cell-integrated torque or stress-divergence check over the
large recirculation (the normal-stress difference is in the field, unlike `periodic_hill_balakumar2015_dns`). It
cannot support any check that needs an independent ε (a matched-local-state check keyed on k/ε or Re_t).
