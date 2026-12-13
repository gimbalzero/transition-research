# Gaussian (Boeing speed) bump, DNS at Re_L = 2 million (Uzun & Malik): full mean field and all Reynolds stresses over the separation bubble (no budgets)

**Source.**
- A. Uzun & M. R. Malik, "High-fidelity simulation of turbulent flow past Gaussian bump", AIAA J. 60(4), 2130-2149
  (2022), doi:10.2514/1.J060760.
- A. Uzun & M. R. Malik, "Simulation of a turbulent flow subjected to favorable and adverse pressure gradients",
  Theor. Comput. Fluid Dyn. 35(3), 293-329 (2021), doi:10.1007/s00162-020-00558-4.
- A. Uzun & M. R. Malik, "Direct numerical simulation of flow past a Gaussian bump at a high Reynolds number", Theor.
  Comput. Fluid Dyn. 39, art. 30 (2025), doi:10.1007/s00162-025-00749-x (the Re_L 4M case).

None of the papers is read here or redistributed (the TMR page lists all three for the three Reynolds numbers; which
paper documents the 2M case is not stated on the page). Data provided by A. Uzun, posted on the NASA TMR page "DNS:
Boeing Gaussian Bump at Three Reynolds Numbers", https://tmbwg.github.io/turbmodels/Other_DNS_Data/gaussianbump_nasadns.html
(mirror; last updated 05/05/2026). **Licence/terms: the page states none** (NASA-hosted, openly distributed).

**Provenance** (downloaded 2026-12-13 UTC, unauthenticated HTTPS GET):

| File | From | sha256 |
|---|---|---|
| `speedbump-rel-2m-statistics-dat.zip` (not committed; 313,259,281 bytes) | https://www.nasa.gov/wp-content/uploads/2025/11/speedbump-rel-2m-statistics-dat.zip | ec9a3fa3fffdf0eb1bd91f2b8d58e274273df5d4c2aa086141ac13b56aa237dd |
| `SpeedBump-ReL-2M-Statistics.dat` (member, 953,138,397 bytes) | | a71104f3dee3937f665604f0588112bf0340ee73ac2367fbe8677c2727e94b68 |
| `SpeedBump-ReL-2M-Cf.dat`, `SpeedBump-ReL-2M-Cp.dat` (committed, unmodified) | TMR page, `Gaussianbump_nasadns/` | |
| `README_source.txt` (committed, = source `README.txt`) | same | |

Kept in gitignored `data/sources/speedbump_uzun/`; `make_subset.py` regenerates the subset.

**Flow.** Compressible DNS of a two-dimensional "slice" of the Boeing Gaussian bump (the 3-D experiment is on TMR as
"Smooth Body Separation Experiment"). Re_L = U_∞L/ν = 2 × 10⁶, L the width of the experimental model. Lengths over L,
velocity over U_∞; density varies by 0.97-1.006 in the subset (low Mach number; the Mach number is not stated on the
page and not checked). Favourable gradient up the bump (crest at x/L = 0), then adverse gradient and a separation
bubble on the lee side: source C_f < 0 for x/L = 0.102-0.423 (0.32L long), reversed flow at most 0.018L tall
(x/L = 0.29).

**What is committed.**

| File | Content |
|---|---|
| `bump2M_subset.npz` | 10 float32 arrays of shape (991, 340): x/L ∈ [−0.200, 0.700], every 8th source streamwise point, wall-normal points j = 0..339 (wall to 0.09-0.18L above it; k there is below 1e-3 of max k). 10.0 MB |
| `make_subset.py` + `.log` | generator (source and output sha256) |
| `read_bump.py` | `load()`, `wall("Cf" or "Cp")` |
| `check_bump.py` + `.log` | loader check |

**Arrays** (first index x, second the wall-normal grid index; grid lines are vertical, checked): `x`, `y` (over L,
physical); `rho` (ρ/ρ_∞), `U`, `V` (over U_∞; Cartesian components), `p` (p/p_∞), `uu`, `vv`, `ww`, `uv` (over U_∞²;
⟨u′v′⟩ with its sign; Reynolds or Favre averaging is not stated).

**Grid spacing in the region of interest** (`check_bump.log`): committed Δx = 0.0005-0.0013L (source ×1/8); 255
columns inside the 0.32L bubble. First point 7.5e-6-9.3e-6L off the wall. Wall-normal: all source points up to j = 339.

**Checks.** The wall-parallel velocity at the first point gives C_f within 0.2% of the source C_f (median ratio
0.998, taking μ_w = μ_∞). Mass conservation by finite differences on the subset: rms residual 1e-4 of rms
∂(ρU)/∂y, so the subset can be differentiated.

**What is NOT in it.** No budgets and no dissipation (none are on the TMR page; an ERCOFTAC KB wiki entry, DNS 1-10,
holds Uzun & Malik budgets at nine stations up to x/L ≈ 0.1, i.e. upstream of the bubble, under an "ERCOFTAC KB
Licence" that reserves text and data mining; not downloaded). No velocity derivatives at source. Not committed: x/L
outside [−0.2, 0.7], the outer flow above j = 339, the Re_L 1M (bubble x/L 0.195-0.268) and 4M cases (zips 209 MB and
814 MB on the same page).

**Register rows for `reports/turbmom_ops/papers.md`:**

| Key | Citation | DOI / URL | Used for | PDF |
|---|---|---|---|---|
| UzunMalik2022 | Uzun, A. & Malik, M. R. (2022). High-fidelity simulation of turbulent flow past Gaussian bump. AIAA J. 60(4), 2130-2149 | 10.2514/1.J060760 ; https://tmbwg.github.io/turbmodels/Other_DNS_Data/gaussianbump_nasadns.html | data/gaussian_bump_uzun_malik_dns; separated_data_survey | wanted (NTRS copy not checked) |
| UzunMalik2021 | Uzun, A. & Malik, M. R. (2021). Simulation of a turbulent flow subjected to favorable and adverse pressure gradients. Theor. Comput. Fluid Dyn. 35, 293-329 | 10.1007/s00162-020-00558-4 | data/gaussian_bump_uzun_malik_dns | wanted |
| UzunMalik2025 | Uzun, A. & Malik, M. R. (2025). Direct numerical simulation of flow past a Gaussian bump at a high Reynolds number. Theor. Comput. Fluid Dyn. 39, 30 | 10.1007/s00162-025-00749-x | data/gaussian_bump_uzun_malik_dns (4M case, not committed) | wanted |

**Consequence for use.** A smooth-body pressure-induced separation DNS at high Reynolds number with all four stresses
and the mean pressure on a fine full field: it can support a stress-divergence (momentum) or cell-torque check across
the bubble. It cannot support any check needing ε.
