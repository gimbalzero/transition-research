# Curved backward-facing step LES (Bentaleb, Lardeau & Leschziner 2012): Reynolds-stress budgets at stations

**Source.** NASA Turbulence Modeling Resource, "2-D Curved Backward-Facing Step" LES, provided by S. Lardeau,
https://tmbwg.github.io/turbmodels/Other_LES_Data/curvedstep.html. Archive `curvedbackstep_budgets_all.dat.zip` from
https://www.nasa.gov/wp-content/uploads/2025/11/curvedbackstep-budgets-all-dat.zip, fetched 2026-12-12.
- zip sha256 e82e014ce651fc6b8850244bd3a6294bbba8acb808019f17eddd598003f2b4da
- `.dat` sha256 7ed830e80004fb56479f898554082aa7b3c0d545b6e835ab0283b26d64ccb6f0

The archive is kept in gitignored `data/sources/curvedstep_budgets_tmr/`.

**Citations.**
- Y. Bentaleb, S. Lardeau & M. A. Leschziner, "Large-eddy simulation of turbulent boundary layer separation from a
  rounded step", J. Turbulence 13(4), 1-28 (2012).
- S. Lardeau & M. A. Leschziner, J. Fluid Mech. 683, 172-211 (2011).

The same LES as `data/curvedstep_bentaleb2012_les` (mean field and stresses).

**Flow (quoted from the TMR page).** "Reynolds number (based on Uin and H) = 13700, where Uin is the center-channel
inlet velocity"; "on a grid normalized to backstep height H=1"; grid 768 × 160 in x-y (cell-centred).

**Term definitions (quoted from README_budgets_curvedbackstep.txt):**
- production "-<ui*uk>duj/dxk-<uj*uk>dui/dxk"
- turb_transport "-d<ui*uj*uk>/dxk"
- pres_strain "<p/rho*(dui/dxj+duj/dxi)>"
- pres_diffusion "-1/rho*(d<uj*p>/dxi+d<ui*p>/dxj)"
- visc_diffusion "nu*d^2<ui*uj>/(dxk*dxk)"
- dissipation "2*nu*<dui/dxk*duj/dxi>"
- convection "<uk>d<uiuj>/Dxk"

The balance is "0 = +production +turb_transport +pres_strain +pres_diffusion +visc_diffusion -dissipation
-convection". Dissipation and convection are therefore LOSS-signed here, the opposite of the hill set.

**Caveat.** "Computed dissipation ... NOT given here; instead, [it was] determined from the other terms to make the
balance sum to zero". The resolved dissipation is quoted as "of order 50-70% of the balance". So dissipation is a
remainder, the budget residual is zero by construction, and SGS contributions are not given.

**Files.**
| File | Contents |
|---|---|
| `columns_budgets.csv` | Vertical i-lines (x constant along j; checked) nearest x/H 1, 2, 3, 4, 5 and the I23 stations s = (x − x_sep)/(x_reat − x_sep) = 0.25, 0.5, 0.64, 0.96, with x_sep 0.8304 and x_reat 4.3482 from τ_w < 0 in `curvedstep_bentaleb2012_les`. Columns: x_target, i, x/H, y/H, then the k, uv and vv budgets (production, turb_transport, pres_strain, pres_diffusion, visc_diffusion, dissipation, convection). uu and ww are omitted to keep the file small; regenerate from the archive if needed. Units are as in the source (H, U_in). |
| `make_columns.py` | Generator; its output is in `make_columns.log` (sha256 of source and output). |
| `tecblock.py` | Tecplot BLOCK reader. |

Run with `python -I data/curvedstep_budgets_lardeau_les/make_columns.py` from the repository root.
