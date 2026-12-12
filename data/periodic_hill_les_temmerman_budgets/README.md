# Periodic hill LES (Temmerman, Leschziner et al.), Re_h 10595: mean field and Reynolds-stress budgets at stations

**Source.** NASA Turbulence Modeling Resource, "2-D Periodic Hill" LES, provided by "L. Temmerman, Y. Bentaleb, and
M. Leschziner", https://tmbwg.github.io/turbmodels/Other_LES_Data/2dhill_periodic.html. Fetched 2026-12-12.
| Archive | URL | zip sha256 | `.dat` sha256 |
|---|---|---|---|
| `hill_LES_budgets_all.dat.zip` | https://www.nasa.gov/wp-content/uploads/2025/11/hill-les-budgets-all-dat.zip | 5d07a6b05b9d70c9ab0739e08d57206fdbb6e9754a74bbf409833a1fd81a71b4 | ee6abcc3cf90080e2bc7f52fbfb56c15fe5f0159473d278e5ecaafb0b5a3b2dd |
| `hill_LES_avgresults.dat.zip` | https://www.nasa.gov/wp-content/uploads/2025/11/hill-les-avgresults-dat.zip | ec4efac34d1759ab35b9c6bef8e9a30b1604239fd1026989b8acd12fbbd625e2 | d97d6f09f077c99b48b94a7c77d8aa40867e24b4912c9c82d7f4636014463935 |

The archives are kept in gitignored `data/sources/hill_les_budgets_tmr/` and `data/sources/hill_les_avg_tmr/`.

**Citations (from the TMR page).**
- L. Temmerman, M. A. Leschziner, C. P. Mellen & J. Fröhlich, Int. J. Heat Fluid Flow 24, 157-180 (2003).
- J. Fröhlich, C. P. Mellen, W. Rodi, L. Temmerman & M. A. Leschziner, J. Fluid Mech. 526, 19-66 (2005).
- Y. J. Jang, M. A. Leschziner, K. Abe & L. Temmerman, Flow Turbul. Combust. 69, 161-203 (2002).

A subset of this LES is ERCOFTAC Classic Collection case 81.

**Flow (quoted).** "Reynolds number (based on Ub and h) = 10595", where "Ub is the bulk velocity at the crest of the
first hill"; "Lx = 9h", "Ly = 3.035h"; "on a grid normalized to hill height h=1"; separation "near x=0.2h and
reattachment is near 4.6-4.7h". The mean and budget grids are identical: 196 × 128, cell-centred (checked).

**Term definitions (quoted from README_budgets_hill.txt).** The formulae are those of the curved-step set, except
dissipation "-2*nu*<dui/dxk*duj/dxi>" and convection "-<uk>d<uiuj>/Dxk": "Dissipation (eps_ij) and convection (C_ij)
terms given in the files are negative of traditional definitions". The balance is "0 = +production +turb_transport
+pres_strain +pres_diffusion +visc_diffusion +dissipation +convection" (both GAIN-signed here).
- `sgsterm` is "SGS (viscous diffusion) term".
- Dissipation "was NOT computed, it was determined from the other terms to make the balance sum to zero"; the
  resolved value is quoted as about 50-70% of the balance (JFM 526). The residual is therefore zero by construction.
- The data were "originally provided in single precision".

**Files.**
| File | Contents |
|---|---|
| `columns.csv` | Columns at fixed x/h 1-8 (every 1) and at the I23 stations s = 0.25, 0.5, 0.64, 0.96, with x_sep 0.2745 and x_reat 4.6037 (the longest run of U < 0 on the first grid line above the wall). The i-lines are not vertical, so each j-line is interpolated linearly to the target x. Columns: x_target, j, y, then the mean fields as in the source (p, u/Ub, v/Ub, w/Ub, nu_t/nu, uu..vw/Ub², k/Ub²), then the k, uv and vv budgets (production, turb_transport, pres_strain, pres_diffusion, visc_diffusion, dissipation, convection, sgsterm). Other components are omitted. |
| `make_columns.py` + `make_columns.log` | Generator and its log (with sha256s). |
| `tecblock.py` | Tecplot BLOCK reader. |
