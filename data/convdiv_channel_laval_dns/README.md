# Converging-diverging channel, DNS at Re 12600 (Laval & Marquillie): full mean field, all Reynolds stresses, uv and k budgets with a defined dissipation

**Source.**
- M. Marquillie, U. Ehrenstein & J.-P. Laval, "Instability of streaks in wall turbulence with adverse pressure
  gradient", J. Fluid Mech. 681, 205-240 (2011), doi:10.1017/jfm.2011.193.
- J.-P. Laval & M. Marquillie, "Direct numerical simulations of converging-diverging channel flow", in *Progress in
  Wall Turbulence: Understanding and Modelling* (M. Stanislas, J. Jiménez, I. Marusic, eds.), ERCOFTAC Series 14,
  Springer, 203-210 (2011) (the TMR page gives the workshop date 2009; DOI not verified here).
- M. Marquillie, J.-P. Laval & R. Dolganov, "Direct numerical simulation of a separated channel flow with a smooth
  profile", J. Turbul. 9, N1 (2008), doi:10.1080/14685240701767332 (numerical method).

None of the papers is read here or redistributed. The data were provided by J.-P. Laval (LML, Lille) and are posted on
the NASA Turbulence Modeling Resource (TMR) page "DNS: 2-D Converging-Diverging Channel, Re=12600",
https://tmbwg.github.io/turbmodels/Other_DNS_Data/conv-div-channel12600.html (mirror of turbmodels.larc.nasa.gov,
which did not answer on the download date). The page says the files are a subset of the LML database, case DB3b
(link no longer available). **Licence/terms: the page states none**; the data are NASA-hosted and distributed openly,
as for the other TMR sets in `data/` (e.g. `data/separation_bubble_coleman2018`). The TMR page asks that the
publications above be cited.

**Provenance** (downloaded 2026-12-13 UTC, unauthenticated HTTPS GET, no login):

| File | From | Bytes | sha256 |
|---|---|---|---|
| `conv-div-mean-dat.zip` (not committed) | https://www.nasa.gov/wp-content/uploads/2025/11/conv-div-mean-dat.zip | 69,854,340 | 3f1b2180e9a6bbcdbcd23000eddda13998f6ec87838c8771add58f9d647d802a |
| `conv-div-budgets-dat.zip` (not committed) | https://www.nasa.gov/wp-content/uploads/2025/11/conv-div-budgets-dat.zip | 240,746,518 | 8b0294f0fe3432b57c804b26d12a00fd8d3fe96e7cfdce9cfe418ec5d4bafe9a |
| `conv-div-mean.dat` (zip member) | | 291,064,413 | 2d9ffef79242896d71f0518fc363991836268ab09c9f63956f0fd73431e52185 |
| `conv-div-budgets.dat` (zip member) | | 647,938,488 | d15900431422c8dc84ce404f03c64cb7413edb224588c14ec9f798de4cdc2f46 |
| `statistics_streamwise.dat` (committed, unmodified) | TMR page, `Conv-div-channel/` | 275,050 | |
| `surface_points.dat` (committed, unmodified) | same | 76,131 | |

The zips are kept in gitignored `data/sources/convdiv_laval/` (with `README_data_conv_div.pdf`, the LML variable
definitions, not committed). `make_subset.py` regenerates the committed subset from them.

**Flow.** Incompressible DNS of a plane channel with a smooth bump on the lower wall; the upper wall is flat.
- Lengths over h, the inlet channel half-height (full height 2h). Velocity over the inlet centreline velocity
  U_0 (statistics file: U_0 = max U(x=0) = 1.00717 in file units). Re = U_0 h/ν = 12600, ν = 1/12600; Re_τ ≈ 600 at
  the inlet (TMR page). Inflow: fully developed channel flow.
- Domain 0 ≤ x ≤ 4π (12.566); crest height 0.667h at x = 5.216.
- A thin separation bubble on the lower wall on the lee side: C_f0 < 0 for 5.763 ≤ x ≤ 6.600 (length 0.84h); the
  reversed-flow region is at most 0.019h tall (at x = 6.24, 28 grid points). The upper wall does not separate (strong
  adverse gradient, no reversal).
- Strongly non-equilibrium: favourable gradient up the bump, then strong adverse gradient, separation, reattachment
  and recovery.

**What is committed.**

| File | Content |
|---|---|
| `convdiv_lower.npz` | 31 float32 arrays of shape (768, 193): every 3rd streamwise grid column of the source (j = 0, 3, …, 2301) and grid lines i = 0..192 (lower wall to the middle grid line). 16.1 MB. |
| `make_subset.py` + `.log` | generator, with the source and output sha256 |
| `read_convdiv.py` | `load()` → dict of arrays; `stations()` → the wall table |
| `check_convdiv.py` + `.log` | loader check (below) |
| `statistics_streamwise.dat` | source wall table: x, y0 (lower-wall height), U_τ0, U_τ1, C_p0, C_p1, C_f0, C_f1 at all 2304 x (C_f = (dU/dy)/Re / (½U_0²), C_p = (P − P(0,1))/(½U_0²)) |
| `surface_points.dat` | source lower-wall shape (x, y) |

**Arrays in `convdiv_lower.npz`** (file units: h, U_0, U_0²; first index streamwise column, second wall-normal):
- `x`, `y`: physical coordinates. Grid lines are vertical (x is constant along each column, checked); y runs from the
  lower wall y_w(x) (index 0) up to the middle grid line (0.667h-1.0h above the wall).
- `U`, `V`: mean velocity. `dUdx`, `dUdy`, `dVdx`, `dVdy`: mean-velocity gradients as computed by the DNS code
  (source columns `dx_mean_u` etc.).
- `uu`, `vv`, `ww`, `uv`: Reynolds stresses ⟨u′u′⟩, ⟨v′v′⟩, ⟨w′w′⟩, ⟨u′v′⟩ (note: ⟨u′v′⟩, not −⟨u′v′⟩). ⟨u′w′⟩ and
  ⟨v′w′⟩ are below 1e-5 in the source and are not committed; W and all z-derivatives are zero in the source.
- Budgets, stored in the convention **0 = P + T + PS + PD + DV − EPS − C** (physical units, ν included):
  - `uv_P, uv_T, uv_PS, uv_PD, uv_DV, uv_EPS, uv_C`: the full ⟨u′v′⟩ budget;
  - `k_P, k_T, k_PS, k_PD, k_DV, k_EPS, k_C`: the k = ½⟨u′_iu′_i⟩ budget, formed as half the sum of the uu, vv and ww
    budgets (k_PS should vanish: it is kept as a check);
  - `uu_EPS, vv_EPS, ww_EPS`: normal-stress dissipation; `uu_PS, vv_PS`: pressure strain (ww_PS = −uu_PS − vv_PS).
  - Definitions (source README and the LML definitions PDF): P_ij = −⟨u′_iu′_k⟩∂U_j/∂x_k − ⟨u′_ju′_k⟩∂U_i/∂x_k;
    T_ij = −∂⟨u′_iu′_ju′_k⟩/∂x_k; PS_ij = ⟨(p′/ρ)(∂u′_i/∂x_j + ∂u′_j/∂x_i)⟩;
    PD_ij = −(1/ρ)(∂⟨u′_jp′⟩/∂x_i + ∂⟨u′_ip′⟩/∂x_j); DV_ij = ν∇²⟨u′_iu′_j⟩;
    **EPS_ij = 2ν⟨∂u′_i/∂x_k ∂u′_j/∂x_k⟩** (so k_EPS = ε = ν⟨∂u′_i/∂x_k ∂u′_i/∂x_k⟩, the true dissipation rate);
    C_ij = U_k ∂⟨u′_iu′_j⟩/∂x_k.
  - **Factor-of-two trap at source:** the source file's `dissipation_XX` is ⟨∂u′_i/∂x_k ∂u′_j/∂x_k⟩ without ν, i.e.
    half of ε_ij/ν (source README note). `make_subset.py` multiplies by 2ν. Viscous diffusion is multiplied by ν.

**Grid spacing in the region of interest** (`check_convdiv.log`):
- Committed column spacing Δx = 0.0094-0.0245h (source: 0.0031-0.0082h; the source is clustered over the bump). In the
  wall-reversed region the committed spacing is 0.0094-0.0097h: 89 columns across the 0.84h bubble.
- Wall-normal: all source points kept (Chebyshev-type clustering); first point 2.2e-5h-3.4e-5h off the wall.
- Differentiability: second-order finite differences on the committed subset reproduce the DNS gradients to 0.2%
  (dU/dy, dU/dx, dV/dy) and 0.4% (dV/dx) rms (x-derivatives taken along the grid line with the chain rule).

**Checks** (`check_convdiv.log`):
- Continuity: rms(∂U/∂x + ∂V/∂y) = 1.5e-3 of mean |∂U/∂y|.
- k budget closes to 3.5% of rms ε; uv budget to 1.9% of rms P_uv (wall points excluded); trace of PS_ij is 2e-3 of
  rms P_k.
- ε ≥ 0 everywhere (min 5e-5). Re_t = k²/(νε) at more than 0.05h from the wall: median 300 (5-95%: 186-823).
- The wall-gradient separation range matches the source C_f table to the column spacing (5.769-6.600 against
  5.763-6.600).

**What is NOT in it.**
- The upper half of the channel (flat upper wall, adverse gradient without separation) is not committed, nor the
  uu, vv and ww budgets apart from their dissipation and pressure-strain parts, nor ⟨u′w′⟩, ⟨v′w′⟩, nor the mean
  pressure field (not in the TMR files; the wall C_p is in the table). Regenerate from the source zips if needed.
- Triple moments, pressure-velocity correlations and the bump-aligned (s, n) components of the LML database are not
  on the TMR page.
- No sampling-error estimate is given at source. The bubble is thin (0.019h): a separated-region check here samples a
  near-wall bubble, not a free shear layer over a large recirculation.
- Only one Reynolds number is DNS. An LES of the same geometry at Re 20580 (Schiavo et al. 2015) is on TMR as CGNS
  and is not committed.

**Register rows for `reports/turbmom_ops/papers.md`** (for the coordinator to add; this session does not edit it):

| Key | Citation | DOI / URL | Used for | PDF |
|---|---|---|---|---|
| Marquillie2011 | Marquillie, M., Ehrenstein, U. & Laval, J.-P. (2011). Instability of streaks in wall turbulence with adverse pressure gradient. J. Fluid Mech. 681, 205-240 | 10.1017/jfm.2011.193 | data/convdiv_channel_laval_dns; separated_data_survey | wanted |
| LavalMarquillie2011 | Laval, J.-P. & Marquillie, M. (2011). Direct numerical simulations of converging-diverging channel flow. Progress in Wall Turbulence, ERCOFTAC Series, Springer, 203-210 | doi? | data/convdiv_channel_laval_dns | wanted |
| Marquillie2008 | Marquillie, M., Laval, J.-P. & Dolganov, R. (2008). Direct numerical simulation of a separated channel flow with a smooth profile. J. Turbul. 9, N1 | 10.1080/14685240701767332 | data/convdiv_channel_laval_dns (method) | wanted |
| TMRconvdiv | NASA TMR, "DNS: 2-D Converging-Diverging Channel, Re=12600" (data provided by J.-P. Laval) | https://tmbwg.github.io/turbmodels/Other_DNS_Data/conv-div-channel12600.html | data/convdiv_channel_laval_dns | n/a (data) |

**Consequence for use.** The first committed separated-flow DNS here with a full 2-D field, every Reynolds stress, DNS
velocity gradients and a defined ε (and P_k, so P/ε) at every point, on a grid that can be differentiated without loss.
It can support a cell-integrated torque or stress-divergence check on cells far smaller than the bubble, and a
matched-local-state anisotropy check across attached, strongly decelerated and reversed near-wall regions. Its bubble
is thin and near-wall; it does not replace a large-recirculation case.
