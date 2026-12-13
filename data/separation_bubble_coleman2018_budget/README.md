# Turbulent separation bubble DNS, Case C (Coleman, Rumsey & Spalart 2018): dense full field with the TKE budget

**Source.** G. N. Coleman, C. L. Rumsey & P. R. Spalart, "Numerical study of turbulent separation bubbles with
varying pressure gradient and Reynolds number", J. Fluid Mech. 847, 28-70 (2018), doi:10.1017/jfm.2018.257 (not read
here, not redistributed). Data provided by G. Coleman, posted on the NASA Turbulence Modeling Resource page "DNS: 2-D
Turbulent Separation Bubbles", https://tmbwg.github.io/turbmodels/Other_DNS_Data/separation_bubble_2d.html (mirror).
**Licence/terms: the page states none**; the data are NASA-hosted and openly distributed. The source README asks that
queries go to the data provider; the paper is the citation.

This is the same DNS as `data/separation_bubble_coleman2018` (surface files for Cases A-C and Case C columns every
0.05 Y). That directory's README describes the flow (incompressible, flat plate, separation forced by suction and
blowing on the top boundary; Case C at Re = U_∞Y/ν = 80000, ν = 1/80000, inflow Re_θ 1106) and is not repeated here.
**New here:** the TKE budget, which no committed file had, and the mean field at 0.0102 Y instead of 0.05 Y.

**Provenance** (downloaded 2026-12-13 UTC, unauthenticated HTTPS GET, no login):

| File | From | Bytes | sha256 |
|---|---|---|---|
| `qofxy-casec-xavg-dat.zip` (not committed) | https://www.nasa.gov/wp-content/uploads/2025/11/qofxy-casec-xavg-dat.zip | 81,660,056 | 9215d1d3cd32e9cf84f8e0d6d7060190e02882560342b39ef6ba791831200a5d |
| `btkeofxy-casec-tmr-dat.zip` (not committed) | https://www.nasa.gov/wp-content/uploads/2025/11/btkeofxy-casec-tmr-dat.zip | 60,939,172 | 42c010a39d2919c80c08487738a2a085acf96c752a61b3d1c4e64ffa009b08f8 |
| `Qofxy_CaseC_xavg.dat` (member) | | 263,021,356 | 1287f9bdb9cd9e688bc9534ee4135995e98a549c7911bc91c8da0bee74afeb41 |
| `btkeofxy_CaseC_TMR.dat` (member) | | 198,589,312 | 39dad1d444b2dfc75de7775452584ccca3b8a42649d5779dca594b5c66e80521 |

Kept in gitignored `data/sources/coleman_casec/`; `make_subset.py` regenerates the committed file.

**What is committed.**

| File | Content |
|---|---|
| `caseC_field.npz` | 19 float32 arrays of shape (985, 205): x in [−6.00, 3.99] Y, every 3rd source x point, all 205 y points (wall to the top boundary). 12.4 MB |
| `make_subset.py` + `.log` | generator (source and output sha256) |
| `read_caseC.py` | `load()` → dict of arrays; `NU` = 1/80000 |
| `check_caseC.py` + `.log` | loader check (below) |

**Arrays** (units U_∞, Y; first index x, second y; the grid is Cartesian, x constant along a column and y the same for
every column):
- `x`, `y`; `U`, `V`; `Psi` (mean streamfunction); `Omega_z` (mean spanwise vorticity); `P` (mean kinematic pressure
  p/ρ); `omega2` = ⟨ω′_jω′_j⟩; `uu`, `vv`, `ww`; **`uv` = ⟨u′v′⟩** (the source column is −⟨u′v′⟩; the sign is flipped
  here).
- TKE budget (source symbols "as in figures 6 and 12 of CRS"): `k`; `DkDt` (mean advection Dk/Dt); `P_k`
  (production); **`eps` = +ε** (the source column is −eps_k); `T_k` (turbulent transport); `D_k` (viscous
  diffusion); `Pi_k` (pressure transport). At source Dk/Dt = P_k − ε + T_k + D_k + Π_k exactly (rms difference 6e-11):
  Dk/Dt is formed as the sum, so the sum is not a closure check. The independent check is below.
- All statistics are "locally averaged in x" at source (a Tecplot macro by the provider; details not stated).

**What ε is.** The tabulated ε equals ν⟨ω′_jω′_j⟩ to 0.04% (median ratio 0.99963; 1-99% 0.984-1.074), wall points
included. So the DNS's ε is numerically the homogeneous dissipation ν⟨ω′ω′⟩. It differs from the pseudo-dissipation
ν⟨∂u′_i/∂x_j ∂u′_i/∂x_j⟩ by ν∂²⟨u′_iu′_j⟩/∂x_i∂x_j, which matters only near the wall. Consequence for earlier work:
the "ε from ν⟨ω′ω′⟩" used for Coleman in carried fact 26 is the ε the DNS itself tabulates; this file does not give an
independent ε.

**Grid spacing in the region of interest** (`check_caseC.log`): Δx = 0.0102 Y everywhere in the subset (source
0.0034 Y). Wall-reversed region (U at the first point < 0): x = −1.439 to 0.399, 177 columns. The reversed-flow region
is at most 0.027 Y tall (x = −0.36). Wall-normal: all source points; first point 2.2e-5 Y; Δy = 0.0026 Y at y = 0.1.

**Checks** (`check_caseC.log`):
- Every committed `columns_caseC.csv` column whose x falls on this subset matches U, ⟨u′u′⟩ and −⟨u′v′⟩ to 5e-9.
- k equals ½(uu + vv + ww) to 0.2% of max k.
- Independent closure: U·∇k by finite differences on the subset against the source Dk/Dt (the sum of the source
  terms): rms difference 0.6% of rms ε (11% of rms Dk/Dt, a small term).
- P_k recomputed from the stresses and finite-difference gradients on the subset matches the source P_k to 0.3% rms.
  Ω_z from finite differences matches to 0.2%; continuity rms 4e-5 of rms ∂U/∂y. The subset can be differentiated.
- Re_t = k²/(νε) at y > 0.02 Y: median 1463 (5-95%: 229-2776).

**What is NOT in it.** The budgets of the individual stresses (only the TKE budget is published); pressure-strain
(it is zero in the k equation); x < −6 and x > 4 (regenerate from the source if needed); Cases A, B, D, E budgets
(none published; D and E have mean fields on the TMR page, not committed). No sampling-error estimate at source.

**Register rows for `reports/turbmom_ops/papers.md`:** Coleman, Rumsey & Spalart 2018 is registered (key
`Coleman2018`); add `data/separation_bubble_coleman2018_budget` to its "Used for" column. No new paper.

**Consequence for use.** A pressure-induced DNS bubble (wall reversal over 1.84 Y, at most 0.027 Y tall) with a defined ε and the full k budget on a grid 5 times denser in x than the committed columns: it can support a
cell-integrated torque or stress-divergence check (P is in the file) and a matched-local-state anisotropy check where
k, ε, P_k and all four stresses are needed at the same point.
