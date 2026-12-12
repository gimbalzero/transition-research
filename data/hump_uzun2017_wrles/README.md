# NASA wall-mounted hump, wall-resolved LES (Uzun & Malik 2017): mean field and Reynolds stresses, Re_θ 5000 case

**Source.**
- A. Uzun & M. R. Malik, "Wall-resolved large-eddy simulation of flow separation over NASA wall-mounted hump", AIAA
  paper 2017-0538, doi:10.2514/6.2017-0538 (open copy NTRS 20170000736).
- A. Uzun & M. R. Malik, "Large-eddy simulation of flow over a wall-mounted hump with separation and reattachment",
  AIAA J. 56(2), 715-730 (2018), doi:10.2514/1.J056397.

Neither paper is read here or redistributed. The data were provided by A. Uzun and are posted on the NASA Turbulence
Modeling Resource (TMR), "LES: Compressible 2-D NASA Wall-Mounted Hump",
https://tmbwg.github.io/turbmodels/Other_LES_Data/nasa_hump_uzun_2017.html (mirror; "Last Updated: 01/13/2026").
They are NASA-hosted US-government data. The page states no licence or terms, the same situation as
`data/hump_greenblatt2006`.

**Case.**
- Compressible LES at M = 0.1, Re_c = 936,000, the no-flow-control hump.
- Incoming Re_θ = 5000, span 0.2c, the "original" top-wall contour (which mimics the end-plate blockage), Vreman
  SGS model.
- Overset grid: a near-wall "Fine Grid" with 4971 × 45 points and an outer "Coarse Grid" with 2486 × 113.
- Of the three variants on the page, this is the one with extracted profiles and Cp/Cf files. The two wide-span
  (Re_θ 6500) variants are not committed.

**Provenance** (downloaded 2026-12-12 UTC, unauthenticated HTTPS GET):

| File | From | Bytes | sha256 |
|---|---|---|---|
| `LESextracted_profiles_Retheta5000.dat` | TMR page link `NASA_hump_uzun_2017/LESextracted_profiles_Retheta5000.dat` | 380,531 | 787fb0112bee3c73d7c832af6f40c79d18e94340f0625bc9b0250b36294e13f7 |
| `WallHump-Cp-Retheta5000.dat` | same directory | 243,622 | 4c42fcdf757c34feb9a536da90498a01db49e544f2de922dcf55822f93a9e201 |
| `WallHump-Cf-Retheta5000.dat` | same directory | 243,622 | 7a1acb40de9bfa9fc4fa2363ffc53aa36007185d6004e932406aa17bebaf212f |
| `README_source.tecplot` | `NASA_hump_uzun_2017/README.tecplot` (renamed) | 838 | 1db2c418eb99e7b2421b24ca85f3457985c7215f50dc1cb9a3710d761ec2beac |
| full field (not committed) | https://www.nasa.gov/wp-content/uploads/2025/11/wallhump-retheta5000-dat.zip | 26,382,636 (zip) | zip fcca93db2f04f30e424a56b81a40c0e8d29c1d37d96970bf084eb7be87704e1c; member `WallHump-Retheta5000.dat` (82,605,143 B) 99b4fc9e9951cc2caf86a91aa1150d9b5796e620d94ae73dfffe97ae060a03d8 |

The full field is too large to commit. It is kept in `data/sources/hump_uzun2017/`, which is gitignored. To
regenerate `columns_retheta5000.csv`, download the zip, extract it there and run
`python -I data/hump_uzun2017_wrles/make_columns.py`.

**Files here.**

| File | Content |
|---|---|
| `LESextracted_profiles_Retheta5000.dat` | the authors' extracted profiles at x/c −2.0, 0.65, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3. Columns: x/c, y/c, ρ/ρ∞, U/U∞, V/U∞, p/p∞, uu, vv, ww, uv (over U∞²), k = (uu+vv+ww)/(2U∞²) |
| `WallHump-{Cp,Cf}-Retheta5000.dat` | surface Cp and Cf against x/c |
| `columns_retheta5000.csv` (+ `make_columns.py`, `.log`) | wall-normal columns from the full mean field at the grid x nearest x/c 0.60, 0.61, …, 1.40 (81 columns, 12,717 rows). Columns: x_target, x_c, y_wall_c, y_c, rho, U, V, p, uu, vv, ww, uv |
| `read_uzun.py` | reader: `columns()`, `extracted()`, `surface(q)` |
| `check_uzun.py` / `.log` | checks (below) |

How the columns are built. Grid lines are vertical (x constant along j) in both zones, and the coarse i-points
coincide with every other fine i-point. A column is the fine-grid column (from the wall to about 0.005c above it)
plus the coarse-grid column above it. y is the tunnel coordinate; d = y − y_wall is the distance to the wall below.
uv is u'v' (negative in the separated shear layer).

**Checks** (`check_uzun.log`):
- k = ½ trace on the extracted profiles, to 4e-9.
- The extracted columns against the authors' extracted profiles:
  - |ΔU| ≤ 0.024 and |Δuv| ≤ 4.7e-4 (5% of the local peak) at x/c 0.65-0.9, where the profile is sampled at the
    nearest grid x (up to 0.0007c away), not interpolated;
  - |ΔU| ≤ 0.002 and |Δuv| ≤ 8e-5 at x/c 1.0-1.3.
- ∫ρU dy is constant to 0.02% over the 81 columns.
- The c_f sign changes are at x/c 0.6591 and 1.0941. The values quoted in `data/hump_greenblatt2006/README.md` for
  the narrow-span run are 0.659 and 1.095.
- Peak −uv/U∞² is 0.0202 (x/c 0.70), 0.0246 (0.80), 0.0228 (0.90), 0.0219 (1.00) and 0.0201 (1.10), recorded as data.
  The comparison with the PIV (`data/hump_greenblatt2006_2dpiv`) is not made here.

**Uses.** An independent hump stress field with no PIV error. It is LES, and its SGS stress is not included. It is
a check on the PIV uv absolute level (D53, assumption A-D1) and on the young separated layer (x/c 0.66-0.8). Any use
in D53 needs the choice declared before running.

**Consequence for scoring.** None directly. The hump row's experimental targets stay as in `data/hump_greenblatt2006`.
