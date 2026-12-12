# Curved (rounded) backward-facing step, LES at Re_H 13700 (Bentaleb, Lardeau & Leschziner 2012): mean field and stresses

**Source.**
- Y. Bentaleb, S. Lardeau & M. A. Leschziner, "Large-eddy simulation of turbulent boundary layer separation from a
  rounded step", J. Turbul. 13(4), 1-28 (2012), doi:10.1080/14685248.2011.637923.
- S. Lardeau & M. A. Leschziner, J. Fluid Mech. 683, 172-211 (2011), doi:10.1017/jfm.2011.258.

Neither paper is read here or redistributed. The data were provided by S. Lardeau and are posted on the NASA
Turbulence Modeling Resource page "LES: 2-D Curved Backward-Facing Step",
https://tmbwg.github.io/turbmodels/Other_LES_Data/curvedstep.html (mirror; last updated 01/13/2026). The page states
no licence or terms; the data are NASA-hosted.

**Case.**
- Incompressible LES. Re_H = U_in H/ν = 13700, with U_in the centre-channel inlet velocity.
- Upstream duct height 8.52 H.
- Inflow at x/H = −7.34: Re_θ 1190, δ₉₉ = 0.8 H (wall file: Re_θ 1192, Re_τ 617).
- 23.6 M cells, span 3.17 H. The ramp starts at x/H = 0. The geometry (`curvedbackstep-geometry.dat`) is the
  corrected 2015 definition.

**Provenance** (downloaded 2026-12-12 UTC, unauthenticated HTTPS GET):

| File | From | sha256 |
|---|---|---|
| `curvedbackstep_wallquantities.dat` | TMR page, `Curvedstep/` | 091adae696b8413e47a3cf49c2756cf09b4e5e3de241afed026456cede5120db |
| `curvedbackstep-geometry.dat` | same | 3822d5b0a93faa65d4b9235a52a70b986ecb016db6033398b082020af444b0c7 |
| `README_source_vel_stress.txt` | `README_p_vel_and_turb_curvedbackstep.txt` (renamed) | b8b984b3350db15459863b14dd539eae2f1642bb920ce5ed45bdc69fce45f04c |
| `README_source_grid.txt` | `README_gridpoints_curvedbackstep.txt` (renamed) | a2969beb997cb5db6b090a995433c62c2158d02a89c7b5faed25be85fa160552 |
| full field, not committed | https://www.nasa.gov/wp-content/uploads/2025/11/curvedbackstep-vel-stress-dat.zip (5,307,426 B) | zip 0356637cef9f6841d4daa09f1052901bf8f57d4ee436728a0401f20dae927228 |
| grid, not committed | https://www.nasa.gov/wp-content/uploads/2025/11/curvedbackstep-grid-n-dat.zip | zip 43e3dfef3c66d738843055cca4f73433042dff8a562850e1d7ed1d07f1358225 |

The full field is kept in gitignored `data/sources/curvedstep_bentaleb2012/`. `make_columns.py` regenerates
`columns.csv` from it.

**Files.**

| File | Content |
|---|---|
| `columns.csv` (+ `make_columns.py`, `.log`) | vertical cell-centre columns at the x nearest x/H −3.0, −2.9, …, 8.0 (111 columns × 160 cells). Columns: x_target, x, y, p, U, V, W, uu, vv, ww, uv, uw, vw, k (over H, U_in, U_in²). The grid's i-lines are vertical (x constant along j) |
| `curvedbackstep_wallquantities.dat` | lower wall: x, y_wall, C_p, τ_w, δ*, θ, δ₉₉ |
| `read_cbfs.py` | reader: `columns()` (adds d = y − y_wall), `wall()` |
| `check_cbfs.py` / `.log` | checks (below) |

On the ramp, the columns are vertical, not wall-normal. A thin-layer y-derivative there is an approximation.

**Checks** (`check_cbfs.log`):
- k = ½ trace to 5e-10.
- ∫U dy is constant to 0.03% over the 111 columns.
- τ_w changes sign at x/H **0.812** (separation) and **4.348** (reattachment).
- **Inflow acceleration** K = (ν/U_e²)dU_e/dx, with U_e = √(1 − C_p): the maximum over the last 5 H before separation
  is **6.9e-6, at x/H 0.01 (the ramp shoulder)**. It is 1.3e-6 over the upstream flat plate.
- Separated-layer resolution: 29 / 69 / 89 cells within ±δ_ω of the stress peak at x/H 1 / 2 / 3.

**Uses.** A smooth, pressure-induced separation from a thick turbulent boundary layer, with a strong local
acceleration at the convex ramp shoulder. It is the held-back fourth flow of the wildcard H1/H2 test; the reading
was frozen before these data were seen (`reports/turbmom_ops/lines/wildcard/STATE.md`, cbbe050).

**Consequence for scoring.** None.
