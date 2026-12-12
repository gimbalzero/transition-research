# Turbulent separation bubble on a flat plate, DNS (Coleman, Rumsey & Spalart 2018): Cases A-C surface data, Case C columns

**Source.** G. N. Coleman, C. L. Rumsey & P. R. Spalart, "Numerical study of turbulent separation bubbles with
varying pressure gradient and Reynolds number", J. Fluid Mech. 847, 28-70 (2018), doi:10.1017/jfm.2018.257. The
paper is not read here and not redistributed. The data were provided by G. Coleman and are posted on the NASA TMR
page "DNS: 2-D Turbulent Separation Bubbles",
https://tmbwg.github.io/turbmodels/Other_DNS_Data/separation_bubble_2d.html (mirror). The page states no licence;
the data are NASA-hosted.

**Flow.**
- Incompressible DNS of a flat-plate turbulent boundary layer. Separation and reattachment are forced by suction and
  blowing (transpiration) on the top boundary. There is no wall curvature.
- Units: U_∞ and the domain height Y.
- Cases A and B: Re = U_∞Y/ν = 40000. Case C: Re = 80000. These follow from θ/Re_θ, which is constant along x to
  0.00%.
- The source README says the top-wall V_max is 0.3962 for A and 0.1324 for B and C.
- Inflow Re_θ: 601 (A), 576 (B), 1106 (C).

**Provenance** (downloaded 2026-12-12 UTC, unauthenticated HTTPS GET):

| File | sha256 |
|---|---|
| `Qofx_CaseA_xavg.dat` | 16126b48585e0d09c0dcaa6e6c05928cd4fecedf14bf681f8e75de7bbf5f4369 |
| `Qofx_CaseB_xavg.dat` | 37f7bdbb05e4b0715b358d2cc143b61ae05f04fb2a6d5a4742fccf2544fd0e57 |
| `Qofx_CaseC_xavg.dat` | b98c977763aeff16d460e8986b69aebc141568fe3c84ec1b0ec6305402db8db0 |
| `README_source_cases_A_C.txt` (the TMR `README_Cases_A_thru_C.v9`) | 6e3e5d5d878d4939bc3598085a6185c461953beea82251ec9b8907f0b60a1f3b |
| Case A field, not committed: https://www.nasa.gov/wp-content/uploads/2025/11/qofxy-casea-xavg-dat.zip (28,055,788 B) | zip 07ff427e0f7649c679e516d853478c2eb9be423058a257e2195bf7c80f4d5631 (fetched 2026-12-12 after the sixth-case freeze 58e295b) |
| Case B field, not committed: https://www.nasa.gov/wp-content/uploads/2025/11/qofxy-caseb-xavg-dat.zip (34,683,546 B) | zip 327396b18d15ba37f3f3885e6935b139900c5235e47a204604e5decee03684af (same) |
| Case C field, not committed: https://www.nasa.gov/wp-content/uploads/2025/11/qofxy-casec-xavg-dat.zip (81,660,056 B) | zip 9215d1d3cd32e9cf84f8e0d6d7060190e02882560342b39ef6ba791831200a5d; member `Qofxy_CaseC_xavg.dat` (263 MB) 1287f9bdb9cd9e688bc9534ee4135995e98a549c7911bc91c8da0bee74afeb41 |

The field is kept in gitignored `data/sources/separation_bubble_coleman2018/`. `make_columns.py` regenerates the
columns from it.

**Files.**

| File | Content |
|---|---|
| `Qofx_Case{A,B,C}_xavg.dat` | surface data, locally x-averaged: x, C_p, Ũ_e (vorticity-based edge velocity), δ₉₉.₅, δ*, θ, Re_θ, γ_r, C_f |
| `columns_case{A,B,C}.csv` (+ `make_columns.py`, `.log`) | vertical columns (A and B: 171 points; C: 205), same schema for all cases (Ψ and P nan for A, which lacks them); Case C at the grid x nearest x/Y −4.00, −3.95, …, 2.00 (121 columns × 205 points). Columns: x, y, U, V, Ψ, Ω_z, P/ρ, vorticity variance, u′u′, v′v′, w′w′, −u′v′ |
| `read_crs.py` | reader: `surface(case)`, `columns(case)` (gives uv = u′v′), `nu(case)` |
| `check_crs.py` / `.log` | checks (below) |

**Checks** (`check_crs.log`):
- ν = θ/Re_θ is constant (Re 40000 for A and B, 80000 for C).
- C_f sign changes:
  - A: −0.849 and 0.423.
  - B: −1.198 and 0.217.
  - C: −1.439, then a brief re-attachment at −1.202/−1.189, then 0.399.
- Case C inflow acceleration K = (ν/Ũ_e²) dŨ_e/dx: max 1.7e-7 anywhere upstream of separation, and ≤ −1.7e-7
  (decelerating) over the last 5 inflow δ₉₉.₅ before separation. **There is no upstream acceleration.**
- Case C separated layer: 191-204 points within ±δ_ω of the stress peak; A 147-154; B 169-171.
- Cases A and B inflow: max K upstream 6.9e-8 (A) and 4.6e-8 (B); negative over the last 5 δ₉₉.₅ before separation.
- `make_columns.py` reproduces `columns_caseC.csv` byte-identically (sha256 checked when A and B were added).

**Uses.** A pressure-induced separation from a ZPG turbulent boundary layer on a flat plate, with no convex shoulder
and no upstream acceleration. It is the discriminating fifth flow of the wildcard H1/H2 test, whose reading was
frozen before these data were seen (`reports/turbmom_ops/lines/wildcard/STATE.md`, ccd41f4).

**Consequence for scoring.** None.
