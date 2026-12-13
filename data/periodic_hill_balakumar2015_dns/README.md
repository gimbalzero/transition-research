# Periodic hill, DNS at Re_h 2800, M 0.2 (Balakumar 2015): full mean field with k, −u′v′, P_k and ε; all stresses and full stress budgets at six stations

**Source.**
- P. Balakumar, "DNS/LES simulations of separated flows at high Reynolds numbers", AIAA paper 2015-2783 (2015),
  doi:10.2514/6.2015-2783.
- P. Balakumar, R. Rubinstein & C. L. Rumsey, "DNS, enstrophy balance, and the dissipation equation in a separated
  turbulent channel flow", AIAA paper 2013-2723 (2013) (earlier related work, WENO scheme at M 0.5; cited by the
  source README).

Neither paper is read here or redistributed. The data were provided by P. Balakumar (NASA Langley) and are posted on
the NASA Turbulence Modeling Resource page "DNS: Periodic Hill",
https://tmbwg.github.io/turbmodels/Other_DNS_Data/2dhill_periodic_compress.html (mirror). **Licence/terms: the page
states none**; NASA-hosted US-government data, openly distributed (no login).

**Provenance** (downloaded 2026-12-13 UTC, unauthenticated HTTPS GET):

| File | From | sha256 |
|---|---|---|
| `dns-avg-dat.zip` (not committed; 22,454,178 bytes) | https://www.nasa.gov/wp-content/uploads/2025/11/dns-avg-dat.zip | d9aa73672551d3d785e91e4611272d24f9756f7bf6c9899b3384baaddf7b842c |
| `dns-avg.dat` (zip member, 73,795,373 bytes) | | 60dc5b97b26ad3549bf57deb78129f281980b401d598c3b72f0f5625b3f78ac9 |
| `profiles.dat` (committed, unmodified) | TMR page, `2Dhill_periodic_compress/` | 346c7c1c3a3961c3b7550e035b55201fe6356c9dced253004d3379fbe6ddc88a |
| `balance.dat` (committed, unmodified) | same | 5efa666648ff00f081c2bcd2a9f56a1f0ea715faa2cc5b18a41689ae0f0a725e |
| `CF.dat`, `CP.dat` (committed, unmodified) | same | 470379c1…, e21d6302… |
| `README_source.txt` (committed, = source `README.txt`) | same | |

The zip is kept in gitignored `data/sources/balakumar_hill/`; `make_field.py` regenerates `hill_field.npz`. The
instantaneous-velocity file on the page is not used.

**Flow** (TMR page and source README). Compressible DNS (compact high-order scheme) of the ERCOFTAC/UFR 3-30
periodic-hill geometry: hill crests 9h apart, channel height 3.035h, span 4.5h, periodic in x. Re_h = U_b h/ν = 2800
with U_b the bulk velocity at the crest of the first hill; M = 0.2. Separation near x = 0.233h, reattachment near
5.50h. Grid 801 × 351 × 513 (x, normal, span) per the page; the source README says 513 × 257 × 289, which does not
match the files (the field has 801 × 351 points in x-y): the page value is taken. Note Re_h 2800 is half the lowest
Reynolds number of the other committed hills (Krank and Xiao at 5600, Temmerman LES at 10595).

**What is committed.**

| File | Content |
|---|---|
| `hill_field.npz` | 9 float32 arrays of shape (800, 351): the full mean field at every source grid point, x ∈ [0, 8.989] (x = 9 duplicates x = 0 and is dropped). 7.3 MB |
| `make_field.py` + `.log` | generator: stitches the 16 source zones (rule in the script header) |
| `profiles.dat` | source profiles at x = 0, 1.001, 2.003, 4.005, 4.995, 7.999: columns J, Y, UAVG, VAVG, UUAVG, VVAVG, WWAVG, UVAVG (U, V, ⟨u′u′⟩, ⟨v′v′⟩, ⟨w′w′⟩, ⟨u′v′⟩), 351 points, the same grid line as the field |
| `balance.dat` | source budgets at the same stations for τ_11, τ_22, τ_33, τ_12 and K.E: columns J, Y, Advec, Prod, PreStr, Diffu, Dissip, Comp, Force, Total (source: "Comp = contribution from compressibility term, Force = contribution from body force term, Total = sum of all balance terms") |
| `CF.dat`, `CP.dat` | wall skin friction and pressure coefficients, zones Lower and Upper, 800 points each |
| `read_balakumar.py` | `field()`, `profiles()`, `balance()`, `wall(name)` |
| `check_balakumar.py` + `.log` | loader check (below) |

**Arrays in `hill_field.npz`** (units h, U_b, U_b², U_b³/h; first index x, second the wall-normal grid index from the
lower wall to the upper wall): `x`, `y`; `U`, `V`; `rho` (mean density, 0.991-1.033); `P_k` (source PROD,
production); `eps` (source DISSIP, dissipation, positive); `k` (source KE); `minus_uv` (source SHEAR, "negative of
turbulent shear stress (−u′v′)"). Grid lines are vertical (x constant along each line, checked); the source column
PRO/DISS (= P_k/ε) is not kept.

**What ε is, and what is NOT in the field.**
- The source defines DISSIP only as "dissipation". Checks: the field ε equals the Dissip term of the K.E zone of
  `balance.dat` at all six stations (ratio 1.0000); the K.E zone is exactly half the sum of the three normal-stress
  zones (to 1e-16); and the K.E balance closes (rms Total / rms Dissip 0.005-0.029). So ε is the dissipation of a
  closed k budget in the units of P_k. Its formula (for this compressible code, e.g. whether it is the pseudo or the
  true dissipation, and how density enters) is not stated at source and is not checked here.
- The field has **no ⟨u′u′⟩, ⟨v′v′⟩ or ⟨w′w′⟩** and no mean pressure: only k and −u′v′. All four stresses (and the
  stress budgets) are available only at the six stations. A full anisotropy tensor is therefore available at six
  stations only; in the field, only the shear-stress-to-k ratio is.
- Field −u′v′ and the profile ⟨u′v′⟩ agree to 2.5e-5-2.3e-4 (max over a station; scale 0.03), and field k against
  ½(uu + vv + ww) from the profiles to 0.2-0.4%: presumably Favre against Reynolds averaging or rounding (not
  stated).

**Grid spacing in the region of interest** (`check_balakumar.log`): uniform Δx = 0.01125h; 468 columns inside the
bubble (lower-wall C_f < 0 for x = 0.236-5.501). Wall-normal: first point 1.1e-3-1.6e-3h off the wall; 0.011-0.017h
at mid-channel. The recirculation is up to 0.64h tall (x = 1.76). Differentiability: P_k recomputed from the profile
stresses and finite-difference gradients of the field U, V at each station matches the field P_k to 0.1% (median
ratio 0.999-1.000).

**Other checks.** Field U equals the profile U to 6e-8 at every station. The τ_12 budget closes to 0.1-0.8% of rms
Prod. Re_t = k²/(νε) at more than 0.05h from the wall: median 547 (5-95%: 59-1184).

**Register rows for `reports/turbmom_ops/papers.md`:**

| Key | Citation | DOI / URL | Used for | PDF |
|---|---|---|---|---|
| Balakumar2015 | Balakumar, P. (2015). DNS/LES simulations of separated flows at high Reynolds numbers. AIAA paper 2015-2783 | 10.2514/6.2015-2783 ; https://tmbwg.github.io/turbmodels/Other_DNS_Data/2dhill_periodic_compress.html | data/periodic_hill_balakumar2015_dns; separated_data_survey | wanted (open NTRS copy not checked) |
| Balakumar2013 | Balakumar, P., Rubinstein, R. & Rumsey, C. L. (2013). DNS, enstrophy balance, and the dissipation equation in a separated turbulent channel flow. AIAA paper 2013-2723 | doi? | data/periodic_hill_balakumar2015_dns (source README) | wanted |

**Consequence for use.** The first committed hill with a full-field ε on a grid of 0.011h columns (against 0.2h for
the Xiao columns that stopped Result 108): it can support a cell-integrated torque or stress-divergence check over
the large hill recirculation, using −u′v′ and k from the field (the normal-stress difference that enters the torque
is not in the field: see the survey). A matched-local-state anisotropy check is possible at the six stations only.
